"""Run a batch of shots on Kaggle (T4, Wan2GP headless, the setup proven 2026-11-04) and download only the outputs.
  python run_kaggle.py shots.json keyframes_root batch_name [--ids SHOT-01,SHOT-02] [--push] [--fetch]
  python run_kaggle.py ... --target colab [--profile N]   -> colab_batches/<batch>/run.py + run.ipynb (upload to Colab, Run all)
Without --push it only builds kaggle_batches/<batch>/ (script + kernel-metadata.json) so it can be read first.
Images (start, end, refs; paths relative to keyframes_root) are embedded losslessly as PNG (long side capped at 1376, LANCZOS).
Flow downloads are JPEG, so .jpg and .jpeg sources are accepted and re-encoded losslessly to PNG (no loss beyond the JPEG itself).
One worker, one T4; models live on /kaggle/tmp and re-download each session (about 7 min, 49 GB)."""
import argparse
import base64
import io
import json
import re
import subprocess
import time
from pathlib import Path

from PIL import Image

import style_bible
from h3_director import check_unique_ids, settings_for

HERE = Path(__file__).resolve().parent
WAN2GP_COMMIT = "f4cfc1259215577be9a2ee280c41efbedfb4459a"
MAX_EMBED_MB = 30   # ponytail: raised 2026-11-16 by owner order so one Colab session covers all rows; upload parts are 3 MB each
MODES = ("batch", "sequential", "per-shot")   # 2026-11-27 owner: chosen per run (BUILD_SPEC_RENDER_MODES.md)
DEFAULT_MODE = "batch"   # batch: one WanGP queue for all shots; sequential: resident worker fed from /inbox; per-shot: the old loop
IDLE_MINUTES = 15        # sequential: the worker exits after this long with an empty inbox and no running shot
MAX_SESSION_HOURS = 6    # sequential: wall-clock cap for the worker, so a forgotten Colab session ends by itself
KAGGLE_USER = "satviksangamkar54321"
# where the script runs: (working dir, model cache). Colab's /content is wiped each session, so models re-download there too.
# ponytail: no Google Drive cache yet; add one ("/content/drive/MyDrive/...") if per-session downloads cost too many units
TARGETS = {"kaggle": ("/kaggle/working", "/kaggle/tmp"), "colab": ("/content", "/content/cache")}
RUNNER = r'''
import base64, json, os, shutil, subprocess, time
from pathlib import Path
OUT = Path("__BASE__/out"); OUT.mkdir(parents=True, exist_ok=True)
TMP = Path("__CACHE__"); TMP.mkdir(parents=True, exist_ok=True)
APP = Path("__BASE__/Wan2GP"); T0 = time.time()
LOG = open(OUT / "timeline.txt", "a", buffering=1)
def note(m):
    line = f"[{time.time() - T0:8.1f}s] {m}"; print(line, flush=True); LOG.write(line + "\n")
def sh(cmd, log="shell.log"):
    note("$ " + cmd); t = time.time()
    with open(OUT / log, "a") as f: rc = subprocess.run(cmd, shell=True, stdout=f, stderr=subprocess.STDOUT).returncode
    note(f"  exit {rc} in {time.time() - t:.1f}s"); return rc
subprocess.Popen(f"nvidia-smi --query-gpu=timestamp,index,memory.used,memory.total,utilization.gpu --format=csv -l 5 > {OUT}/gpu.csv", shell=True)
def _memlog():   # 2026-11-19: N1 VM vanished with no cause; RAM lines in timeline.txt reach the PC on every poll
    import threading
    def loop():
        while True:
            m = dict(l.split(":", 1) for l in open("/proc/meminfo"))
            note(f"MEM free {int(m['MemAvailable'].split()[0]) // 1024} MB of {int(m['MemTotal'].split()[0]) // 1024} MB")
            time.sleep(60)
    threading.Thread(target=loop, daemon=True).start()
_memlog()
if sh(f"git clone https://github.com/deepbeepmeep/Wan2GP.git {APP} && git -C {APP} checkout __COMMIT__", "setup.log") or \
        sh(f"cd {APP} && pip install -r requirements.txt", "setup.log"):
    note("SETUP FAILED: see setup.log"); raise SystemExit(1)
(TMP / "ckpts").mkdir(exist_ok=True)
if (APP / "ckpts").is_dir() and not (APP / "ckpts").is_symlink():
    for p in (APP / "ckpts").iterdir(): shutil.move(str(p), TMP / "ckpts" / p.name)
    shutil.rmtree(APP / "ckpts")
if not (APP / "ckpts").exists(): os.symlink(TMP / "ckpts", APP / "ckpts")
os.environ["HF_HOME"] = str(TMP / "hf")
inputs = APP / "inputs"; inputs.mkdir(exist_ok=True)
for name, b64 in json.loads(base64.b64decode("__IMAGES__")).items(): (inputs / name).write_bytes(base64.b64decode(b64))
def finish(results):
    (OUT / "RESULT.json").write_text(json.dumps(results, indent=1))
    failed = sorted(s for s, v in results.items() if v != "ok")
    if failed:
        note("FAILED: " + ", ".join(failed)); raise SystemExit(1)
    note("ALL DONE")
results = {}
for sid, settings in json.loads(base64.b64decode("__SETTINGS__")).items():
    f = APP / f"settings_{sid}.json"; f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
    od = OUT / sid; od.mkdir(exist_ok=True); note(f"START {sid}")
    for attempt in range(1, 5):   # Hugging Face answers 429 (Too Many Requests) at times and fails in under a minute: wait and retry, resumes partial files
        lg = OUT / f"wgp_{sid}.log"; start = lg.stat().st_size if lg.exists() else 0   # only THIS attempt's output may trigger a retry
        rc = sh(f"cd {APP} && python wgp.py --process {f} --output-dir {od} --profile __PROFILE__ --verbose 2", f"wgp_{sid}.log")
        files = sorted(p.name for p in od.iterdir())
        if any(n.endswith(".mp4") for n in files): break
        if "429 Too Many Requests" not in lg.read_bytes()[start:].decode(errors="replace") or attempt == 4: break
        note(f"HF 429 on {sid}, attempt {attempt}: waiting {60 * attempt}s"); time.sleep(60 * attempt)
    results[sid] = "ok" if rc == 0 and any(n.endswith(".mp4") for n in files) else "failed"
    note(f"END {sid} rc={rc} files={files}")
finish(results)
'''
# the shot loop of RUNNER (one WanGP process per shot) is kept verbatim: mode "per-shot"
PER_SHOT_LOOP = RUNNER[RUNNER.index("results = {}\n"):RUNNER.index("\nfinish(results)\n") + 1]
# one WanGP process for the whole batch: WanGP's --process takes a JSON LIST of settings dicts, one task per shot, run in order
# (build_refs/wgp_f4cfc12.py _parse_settings_json L2302-2312, process_tasks_cli L10015). Clip name = shot id: each queue entry
# sets output_filename to the shot id, a template with no placeholders (shared/utils/filename_formatter.py, format()), so the
# saved file is <shot id>.mp4 (wgp_f4cfc12.py L7655-7658, L9350-9356, the ".mp4" extension added at L9352).
ONE_PROCESS_LOOP = r'''results = {}
import threading
settings_all = {sid: settings for sid, settings in json.loads(base64.b64decode("__SETTINGS__")).items()}   # same blob pattern as RUNNER (build_h3_batch SETTINGS_RE)
ids = list(settings_all)
RENDER = OUT / "render"; RENDER.mkdir(parents=True, exist_ok=True)
DRIVE_DIR = Path("__DRIVE_RENDERS__") / __BATCH__
for sid, settings in settings_all.items():
    f = APP / f"settings_{sid}.json"; f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
def save_clip(p):   # the minute a clip is complete: to the PC folder, and to Drive when Drive is mounted
    od = OUT / p.stem; od.mkdir(exist_ok=True); shutil.copy2(p, od / p.name); note(f"saved {p.name} to {od}")
    if Path("/content/drive/MyDrive").exists():
        DRIVE_DIR.mkdir(parents=True, exist_ok=True); shutil.copy2(p, DRIVE_DIR / p.name); note(f"saved to Drive {p.name}")
def watch_clips(stop):   # polls every 5 s; a clip is copied once its size is the same on two polls (WanGP has finished writing it)
    last, copied, unmapped = {}, {}, set()   # copied: the size each clip had when it was copied
    while True:
        final = stop.is_set()   # WanGP has exited: copy whatever is left, and again any clip that changed after its copy
        for p in sorted(RENDER.glob("*.mp4")):
            size = p.stat().st_size
            if p.stem not in settings_all:
                if p.name not in unmapped: unmapped.add(p.name); note(f"clip {p.name} matches no shot id: not saved")
                continue
            if size == 0 or copied.get(p.name) == size:
                last[p.name] = size; continue
            if final or last.get(p.name) == size:
                if p.name in copied: note(f"{p.name} changed after its copy ({copied[p.name]} -> {size} bytes): copying again")
                save_clip(p); copied[p.name] = size
            last[p.name] = size
        if final: return
        time.sleep(5)
def run_queue(todo, attempt):   # ONE WanGP process for the shots in todo, in shot order
    q = []
    for sid in todo:
        s = dict(settings_all[sid]); s["output_filename"] = sid; q.append(s)
    qf = APP / ("queue.json" if attempt == 1 else f"queue_retry_{attempt}.json")
    qf.write_text(json.dumps(q, indent=1)); shutil.copy(qf, OUT / qf.name); note(f"queue {qf.name}: {', '.join(todo)}")
    lg = OUT / "wgp_queue.log"; start = lg.stat().st_size if lg.exists() else 0   # only THIS attempt's output may trigger a retry
    stop = threading.Event(); watcher = threading.Thread(target=watch_clips, args=(stop,)); watcher.start()
    rc = sh(f"cd {APP} && python wgp.py --process {qf} --output-dir {RENDER} --profile __PROFILE__ --verbose 2", "wgp_queue.log")
    stop.set(); watcher.join()
    return rc, lg.read_bytes()[start:].decode(errors="replace")
todo = ids
for attempt in range(1, 5):   # Hugging Face answers 429 (Too Many Requests) at times and fails in under a minute: rerun ONLY the shots with no clip yet
    rc, new_log = run_queue(todo, attempt)
    todo = [s for s in ids if not (OUT / s / f"{s}.mp4").exists()]
    if not todo or "429 Too Many Requests" not in new_log or attempt == 4: break
    note(f"HF 429 in queue, attempt {attempt}: {len(todo)} shots left, waiting {60 * attempt}s"); time.sleep(60 * attempt)
for sid in ids:
    files = sorted(p.name for p in (OUT / sid).iterdir()) if (OUT / sid).is_dir() else []
    results[sid] = "ok" if (OUT / sid / f"{sid}.mp4").exists() else "failed"
    note(f"END {sid} rc={rc} files={files}")
note(f"QUEUE DONE: {len(ids) - len(todo)} of {len(ids)} shots have a clip; {len(list(RENDER.glob('*.mp4')))} clips in render folder")
'''


# mode "sequential" (owner 2026-11-27, BUILD_SPEC_RENDER_MODES.md): ONE resident worker. WanGP is loaded once through its official
# Python API (shared/api.py init + WanGPSession.submit_task at pin f4cfc12; docs/API.md: "keep the last loaded model alive across
# requests"). The PC sends one shot at a time by writing /content/inbox/<shot id>.json (any content; the name is the order).
# The worker runs it, saves the clip at once, moves the inbox file to /content/inbox/done/, and waits for the next one.
# Stop: /content/inbox/STOP, or no shot for IDLE_LIMIT seconds (IDLE_MINUTES, settable at build). Then finish(results) runs.
SEQUENTIAL_LOOP = r'''results = {}
import sys
sys.path.insert(0, str(APP)); os.chdir(APP)
from shared.api import init   # WanGP's official API: the loaded model is kept between submit_task calls
settings_all = {sid: settings for sid, settings in json.loads(base64.b64decode("__SETTINGS__")).items()}   # same blob pattern as RUNNER (build_h3_batch SETTINGS_RE)
for sid, settings in settings_all.items():   # the settings of every shot are in this script; the inbox only names the shot
    f = APP / f"settings_{sid}.json"; f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
INBOX = Path("__BASE__/inbox"); DONE_DIR = INBOX / "done"; DONE_DIR.mkdir(parents=True, exist_ok=True)
DRIVE_DIR = Path("__DRIVE_RENDERS__") / __BATCH__
IDLE_LIMIT = __IDLE_MINUTES__ * 60
WALL_CAP = __MAX_SESSION_HOURS__ * 3600; WALL_START = time.time()   # checked between shots and while idle
SLOG = open(OUT / "seq_stream.log", "a", buffering=1)
session = init(root=APP, output_dir=OUT / "render_seq", cli_args=["--profile", "__PROFILE__", "--verbose", "2"], console_output=True)
note(f"SESSION READY: WanGP loaded once; send shots by writing {INBOX}/<shot id>.json")
def save_clip_as(src, sid):   # the minute a shot is done: to the PC folder, and to Drive when Drive is mounted
    od = OUT / sid; od.mkdir(exist_ok=True); shutil.copy2(src, od / f"{sid}.mp4"); note(f"saved {sid}.mp4 to {od}")
    if Path("/content/drive/MyDrive").exists():
        DRIVE_DIR.mkdir(parents=True, exist_ok=True); shutil.copy2(src, DRIVE_DIR / f"{sid}.mp4"); note(f"saved to Drive {sid}.mp4")
def run_shot(sid):   # returns (result, "") or (None, errors); a 429 from Hugging Face is retried up to 3 times, waits 60/120/180 s
    s = dict(settings_all[sid]); s["output_filename"] = sid
    for attempt in range(1, 5):
        job = session.submit_task(s); text = []
        for ev in job.events.iter(timeout=0.2):
            if ev.kind == "stream":
                text.append(ev.data.text); SLOG.write(f"[{sid}] [{ev.data.stream}] {ev.data.text}\n")
        result = job.result()
        errors = " | ".join(str(e) for e in result.errors)
        if result.success and result.generated_files: return result, ""
        if "429 Too Many Requests" in errors + "\n" + "\n".join(text) and attempt < 4:
            note(f"HF 429 on {sid}, attempt {attempt}: waiting {60 * attempt}s"); time.sleep(60 * attempt); continue
        return None, errors or "no file was generated"
    return None, "429 retries used up"
idle_since = time.time(); stuck = False
while True:
    if (INBOX / "STOP").exists():
        note("STOP file found: worker exits"); break
    if time.time() - WALL_START > WALL_CAP:
        note(f"WALL CAP reached after {WALL_CAP // 3600} h: worker exits"); break
    queued = sorted(INBOX.glob("*.json"), key=lambda p: (p.stat().st_mtime, p.name))
    if not queued:
        if time.time() - idle_since > IDLE_LIMIT:
            note(f"IDLE TIMEOUT: no shot for {IDLE_LIMIT // 60} min, worker exits"); break
        time.sleep(5); continue
    f = queued[0]; sid = f.stem
    if sid not in settings_all:
        note(f"FAILED {sid}: this shot id is not in the batch"); results[sid] = "failed"
    else:
        note(f"START {sid}")
        try:
            res, err = run_shot(sid)
        except TimeoutError:   # harden() sets job.result(timeout=cmd_limit): a stuck job must not keep billing
            res, err = None, f"TIMEOUT {sid}: no result within the cap"; stuck = True
        except Exception as e:
            res, err = None, f"{type(e).__name__}: {e}"
        if res is not None:
            save_clip_as(Path(res.generated_files[0]), sid); results[sid] = "ok"; note(f"DONE {sid}")
        else:
            results[sid] = "failed"; note(f"FAILED {sid}: {err}")
        files = sorted(p.name for p in (OUT / sid).iterdir()) if (OUT / sid).is_dir() else []
        note(f"END {sid} rc={0 if results[sid] == 'ok' else 1} files={files}")   # the same line batch and per-shot write
    f.rename(DONE_DIR / f.name)
    if stuck:
        note(f"TIMEOUT {sid}: worker stops, the stuck job is not closed; finish(results) runs"); break
    idle_since = time.time()
if not stuck:
    try:
        session.close()
    except Exception as e:
        note(f"session close: {e}")
note(f"WORKER STOPPED: {len(results)} shots run")
'''


DOWNLOAD_CELL = """# RUN THIS AFTER THE CELL ABOVE PRINTS 'ALL DONE': zips the clips and logs, then downloads T0_clips.zip to your PC.
import glob, os, shutil
os.makedirs('/content/T0_clips', exist_ok=True)
for f in glob.glob('/content/out/**/*.mp4', recursive=True) + glob.glob('/content/out/*.txt') + glob.glob('/content/out/*.json') + glob.glob('/content/out/*.csv') + glob.glob('/content/out/wgp_*.log'):
    shutil.copy(f, '/content/T0_clips/' + os.path.basename(f))
print(sorted(os.listdir('/content/T0_clips')))
shutil.make_archive('/content/T0_clips', 'zip', '/content/T0_clips')
from google.colab import files
files.download('/content/T0_clips.zip')
"""


def chunk_long_literals(script, width=4000):
    """Colab's editor freezes on a 7 MB single line: rewrite each huge b64decode("...") literal as implicitly concatenated 4 KB pieces
    (same string, one piece per line, wrapped in parentheses)."""
    def cut(m):
        blob = m.group(1)
        if len(blob) <= 20000:
            return m.group(0)
        parts = "\n".join(f'"{blob[i:i + width]}"' for i in range(0, len(blob), width))
        return f'b64decode((\n{parts}\n))'
    return re.sub(r'b64decode\("([A-Za-z0-9+/=]+)"\)', cut, script)


def png_b64(path):
    """Lossless PNG; only a picture whose long side is over 1376 is shrunk (LANCZOS; thumbnail never enlarges)."""
    im = Image.open(path)
    if im.mode not in ("RGB", "RGBA", "L", "LA", "P"):   # CMYK and the like: PNG cannot store them
        im = im.convert("RGB")
    im.thumbnail((1376, 1376), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii")


def embedder(root, images, base="/kaggle/working"):
    """embed(rel) -> the path on Kaggle. images maps flat name -> (relative source, PNG base64); the full relative path
    names the file, so same-named files from different folders never collide (a real clash raises)."""
    def embed(rel):
        flat = Path(rel).with_suffix(".png").as_posix().replace("/", "__")
        if flat not in images:
            images[flat] = (rel, png_b64(Path(root) / rel))
        elif images[flat][0] != rel:
            raise ValueError(f"{rel} and {images[flat][0]} would both be {flat} on Kaggle")
        return f"{base}/Wan2GP/inputs/{flat}"
    return embed


DRIVE_CACHE = "/content/drive/MyDrive/wan2gp_cache"
DRIVE_RENDERS = "/content/drive/MyDrive/renders"
MANIFEST_ALL = HERE / "drive_cache_manifest_all.json"


def drive_patch(script, batch, routes, clips_saved_here=False):
    """drive_cache=True only (Colab). Adds three guarded steps: wheels from Drive first for pip, copy the cached files this batch
    needs from Drive (cp, not symlink; loras go to the Wan2GP folder), and copy each finished shot's clips to Drive.
    clips_saved_here: batch and sequential modes save each clip (PC folder and Drive) themselves, so the per-shot step is not added."""
    needed = [e["dest"] for e in json.loads(MANIFEST_ALL.read_text(encoding="utf-8")) if set(e["routes"]) & routes]
    pip_old = 'pip install -r requirements.txt", "setup.log")'
    pip_new = ('pip install --no-index --find-links {DRIVE_CACHE}/wheels/f4cfc12 -r requirements.txt || pip install -r requirements.txt", "setup.log")'
               .replace("{DRIVE_CACHE}", DRIVE_CACHE))
    cache_old = '(TMP / "ckpts").mkdir(exist_ok=True)\n'
    cache_new = (cache_old + f'''DRIVE = Path("{DRIVE_CACHE}")
if (DRIVE / "CACHE_OK.json").exists():
    for rel in {json.dumps(needed)}:
        src = DRIVE / rel; dst = (TMP if rel.startswith("ckpts/") else APP) / rel
        if dst.exists() and dst.stat().st_size == src.stat().st_size: continue
        dst.parent.mkdir(parents=True, exist_ok=True); note(f"drive copy {{rel}}"); shutil.copy2(src, dst)
else:
    note("no CACHE_OK.json on Drive: downloading as usual")
''')
    end_old = '    note(f"END {sid} rc={rc} files={files}")\n'
    end_new = end_old + f'''    if Path("/content/drive/MyDrive").exists():
        rd = Path("{DRIVE_RENDERS}/{batch}"); rd.mkdir(parents=True, exist_ok=True)
        for p in sorted(od.glob("*.mp4")): shutil.copy2(p, rd / p.name); note(f"saved to Drive {{p.name}}")
'''
    steps = ((pip_old, pip_new), (cache_old, cache_new)) if clips_saved_here else ((pip_old, pip_new), (cache_old, cache_new), (end_old, end_new))
    for old, new in steps:
        if script.count(old) != 1:
            raise ValueError(f"drive patch anchor not found once: {old[:40]!r}")
        script = script.replace(old, new)
    return script


def build(shots, root, batch, ids=None, bible=None, require_bible=False, target="kaggle", profile=5, manifest=None, drive_cache=False, mode=DEFAULT_MODE, idle_minutes=IDLE_MINUTES, max_session_hours=MAX_SESSION_HOURS):
    """Returns (script_text, kernel_metadata). Image paths are rewritten to <base>/Wan2GP/inputs/<flat name>.png.
    target: "kaggle" or "colab" (paths and model cache, see TARGETS); profile: Wan2GP --profile (5 = lowest VRAM, the T4 setting).
    manifest: an empty dict to fill with the render manifest (G3: route, resolution, frames, settings file, embed MB per shot)."""
    base, cache = TARGETS[target]
    check_unique_ids(shots)   # every id in the batch, before the selection
    chosen = [s for s in shots if not ids or s["id"] in ids]
    if not chosen:
        raise ValueError("no shots selected")
    images, settings = {}, {}
    embed = embedder(root, images, base)
    for shot in chosen:
        settings[shot["id"]] = settings_for(shot, bible, embed, require_bible)
    per_shot = {}   # base64 MB of the pictures each shot embeds (flat names come back from the settings paths)
    for shot in chosen:
        s = settings[shot["id"]]
        names = {Path(p).name for p in [s.get("image_start"), s.get("image_end"), *(s.get("image_refs") or [])] if p}
        per_shot[shot["id"]] = round(sum(len(images[n][1]) for n in names) / 2**20, 6)
    images = {flat: b64 for flat, (_, b64) in images.items()}
    blob = base64.b64encode(json.dumps(images).encode()).decode()
    if len(blob) > MAX_EMBED_MB * 1024 * 1024:
        raise ValueError(f"embedded images are {len(blob) / 2**20:.1f} MB (limit {MAX_EMBED_MB}): run fewer shots per batch")
    if manifest is not None:
        manifest.update({"batch": batch, "target": target, "profile": int(profile), "embed_mb_total": round(len(blob) / 2**20, 6), "shots": [
            {"id": sh["id"], "route": sh.get("route", "pika6"), "mode": sh["mode"], "resolution": settings[sh["id"]]["resolution"],
             "frames": settings[sh["id"]]["video_length"], "settings_file": f"settings_{sh['id']}.json", "embed_mb": per_shot[sh["id"]]}
            for sh in chosen]})
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}, got {mode!r}")
    runner = RUNNER
    if mode != "per-shot":   # swap the shot loop only; "per-shot" keeps RUNNER byte-identical to before
        if runner.count(PER_SHOT_LOOP) != 1:
            raise ValueError("per-shot loop not found once in RUNNER")
        runner = runner.replace(PER_SHOT_LOOP, ONE_PROCESS_LOOP if mode == "batch" else SEQUENTIAL_LOOP)
    script = (runner.replace("__COMMIT__", WAN2GP_COMMIT).replace("__BASE__", base).replace("__CACHE__", cache)
              .replace("__PROFILE__", str(int(profile))).replace("__IMAGES__", blob)
              .replace("__SETTINGS__", base64.b64encode(json.dumps(settings).encode()).decode())
              .replace("__DRIVE_RENDERS__", DRIVE_RENDERS).replace("__BATCH__", json.dumps(batch))
              .replace("__IDLE_MINUTES__", str(float(idle_minutes))).replace("__MAX_SESSION_HOURS__", str(float(max_session_hours))))
    if drive_cache:   # opt-in only: without the flag the script is exactly as before
        if target != "colab":
            raise ValueError("drive_cache is Colab only")
        script = drive_patch(script, batch, {sh.get("route", "pika6") for sh in chosen}, clips_saved_here=mode != "per-shot")
    slug = f"anime-{batch}".lower().replace("_", "-")
    meta = {"id": f"{KAGGLE_USER}/{slug}", "title": slug, "code_file": "run.py", "language": "python", "kernel_type": "script",
            "is_private": "true", "enable_gpu": "true", "enable_tpu": "false", "enable_internet": "true", "machine_shape": "NvidiaTeslaT4",
            "dataset_sources": [], "competition_sources": [], "kernel_sources": [], "model_sources": []}
    return script, meta


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("root"); ap.add_argument("batch")
    ap.add_argument("--ids", default=""); ap.add_argument("--push", action="store_true"); ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--timeout", type=int, default=4 * 3600)
    ap.add_argument("--style", required=True, help="style bible project (style/<name>.json) whose text goes into the prompts")
    ap.add_argument("--target", choices=sorted(TARGETS), default="kaggle")
    ap.add_argument("--profile", type=int, default=5, help="Wan2GP memory profile (5 = lowest VRAM; bigger GPUs can use a lower number)")
    ap.add_argument("--mode", choices=MODES, default=DEFAULT_MODE, help="batch = one WanGP queue; sequential = resident worker fed from /inbox; per-shot = old loop")
    ap.add_argument("--idle-minutes", type=float, default=IDLE_MINUTES, help="sequential: exit after this long with an empty inbox")
    ap.add_argument("--max-session-hours", type=float, default=MAX_SESSION_HOURS, help="sequential: wall-clock cap, the worker exits at it")
    a = ap.parse_args(argv)
    if a.target == "colab" and (a.push or a.fetch):
        ap.error("--push/--fetch are Kaggle only; for Colab upload run.ipynb and run it")
    folder = HERE / f"{a.target}_batches" / a.batch; folder.mkdir(parents=True, exist_ok=True)
    bible = style_bible.load(a.style)
    manifest = {}
    script, meta = build(json.loads(Path(a.shots).read_text(encoding="utf-8")), a.root, a.batch,
                         set(filter(None, a.ids.split(","))), bible, require_bible=True, target=a.target, profile=a.profile, manifest=manifest, mode=a.mode, idle_minutes=a.idle_minutes, max_session_hours=a.max_session_hours)
    (folder / "run.py").write_text(script, encoding="utf-8")
    if a.target == "colab":   # G3: what the batch renders, for the UI and the Colab unit estimate
        (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    if a.target == "colab":   # one-cell notebook: File > Upload notebook in Colab, pick the GPU, Run all; clips land in /content/out
        nb = {"nbformat": 4, "nbformat_minor": 5,
              "metadata": {"accelerator": "GPU", "colab": {"gpuType": "G4", "provenance": []}, "kernelspec": {"name": "python3", "display_name": "Python 3"}},
              "cells": [{"id": "render", "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": chunk_long_literals(script).splitlines(True)},
                {"id": "download", "cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": DOWNLOAD_CELL.splitlines(True)}]}
        (folder / "run.ipynb").write_text(json.dumps(nb, indent=1), encoding="utf-8")
    else:
        (folder / "kernel-metadata.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print("built", folder)
    if a.push:
        subprocess.run(["kaggle", "kernels", "push", "-p", str(folder), "-t", str(a.timeout)], check=True)
    if a.fetch:
        while "RUNNING" in (s := subprocess.run(["kaggle", "kernels", "status", meta["id"]], capture_output=True, text=True).stdout) or "QUEUED" in s:
            time.sleep(120)
        print(s.strip())
        # owner rule 2026-11-04: download only the videos, never the whole kernel output (it holds the Wan2GP repo and LoRA files)
        subprocess.run(["kaggle", "kernels", "output", meta["id"], "-p", str(folder / "results"), "--file-pattern", r"\.mp4$"], check=True)


if __name__ == "__main__":
    main()
