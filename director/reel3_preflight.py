"""Reel 3 preflight: checks the FIXED manifest, units_v2, the reference clips and the prompts before any H3 render.

  python reel3_preflight.py   -> table on stdout, research/blender_h3/REEL3_PREFLIGHT_REPORT.md; exit 1 on any failure.
Local only: reads files and runs ffprobe. No network, no render, no spend.
Checks per unit: C1 frames (manifest = units_v2 = ffprobe, 107+17k grid, 768x1344 at 24 fps), C2 files (images under
reel3_masters, prompts, audio, reference clip), C3 image count = highest <Picture N> in the prompt (no look_plate named),
C4 prompt bytes (no CR/LF, <= 7000 chars, Video 1, Picture 1, Sound effects only:, no speaker ids, language tags or <d>),
C5 settings = the director's sing8 settings (manifest settings block; audio_shift 5 is a known-wrong field and fails),
C6 reference clip is video-only.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import build_reel3_pilot as bp  # noqa: E402
import h3_director as hd  # noqa: E402

REPORT = ROOT / "research" / "blender_h3" / "REEL3_PREFLIGHT_REPORT.md"
VOICE = ROOT / "voice_system"
MAX_CHARS = 7000
SPEAKER = re.compile(r"\bspeaker\s*_?\s*\d*\b|\bSPEAKER_\d+\b|\bS\d+:", re.I)
LANG = re.compile(r"\[(en|hi|mr)\]|\b(en|hi|mr)-IN\b|\blang(?:uage)?\s*[:=]", re.I)
PICTURE = re.compile(r"<Picture (\d+)>")
EXPECT = {"steps": hd.TURBO["sing8"][1], "sampler": "euler", "flow_shift": 12, "guidance": 1, "fps": 24, "resolution": "768x1344"}
EXPECT_VPT = hd.PRESET["ref2va"][2] + "V-U"   # director: I + V-U = IV-U
CHECKS = ["C1 frames", "C2 files", "C3 refs", "C4 prompt", "C5 settings", "C6 video-only", "C7 sheet"]


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,nb_read_frames,width,height,r_frame_rate", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    streams = json.loads(out).get("streams", [])
    v = [s for s in streams if s.get("codec_type") == "video"]
    return {"video": len(v), "audio": sum(s.get("codec_type") == "audio" for s in streams),
            "frames": int(v[0]["nb_read_frames"]) if v else 0,
            "wh": (int(v[0]["width"]), int(v[0]["height"])) if v else None,
            "fps": v[0]["r_frame_rate"] if v else None}


def check_frames(u, v2, clip):
    f = []
    if u["render_frames"] != v2["render_frames"]:
        f.append(f"manifest render {u['render_frames']} != units_v2 {v2['render_frames']}")
    if u["kept_frames"] != v2["kept_frames"]:
        f.append(f"manifest kept {u['kept_frames']} != units_v2 {v2['kept_frames']}")
    r = u["render_frames"]
    if r < 107 or (r - 107) % 17:
        f.append(f"render {r} not on the 107+17k grid")
    if clip["frames"] != r:
        f.append(f"ffprobe {clip['frames']} frames != render {r}")
    if clip["wh"] != (768, 1344) or clip["fps"] != "24/1":
        f.append(f"clip is {clip['wh']} at {clip['fps']}: want 768x1344 at 24/1")
    return f


def check_files(u, fixed_dir):
    f = []
    for key in ("prompt_file", "prompt_audio_file"):
        if u.get(key) and not (fixed_dir / u[key]).is_file():
            f.append(f"{key} {u[key]} missing")
    if u.get("look_plate") and not (fixed_dir / u["look_plate"]).is_file():
        f.append(f"look_plate {u['look_plate']} missing (hard error: plate must exist before the run)")
    for key in ("audio_file", "audio_file_hi"):
        if u.get(key) and not (VOICE / u[key]).is_file():
            f.append(f"{key} {u[key]} missing")
    if not (ROOT / "blender_kit" / u["reference_video"]).is_file():
        f.append(f"reference clip {u['reference_video']} missing")
    for name in u["images"]:
        if bp.find_image(name) is None:
            f.append(f"image {name} not under reel3_masters")
    return f


def prompt_text(u, fixed_dir):
    return (fixed_dir / u["prompt_file"]).read_text(encoding="utf-8") if u.get("prompt_file") else ""


def check_refs(u, fixed_dir):
    f = []
    if any("look_plate" in n for n in u["images"]):
        f.append("a look_plate is named in the image refs (none exist yet)")
    top = max((int(n) for n in PICTURE.findall(prompt_text(u, fixed_dir))), default=0)
    if len(u["images"]) != top:
        f.append(f"{len(u['images'])} image refs but the prompt's highest <Picture N> is {top}")
    return f


def check_prompt(path, need_sfx=True):
    raw = Path(path).read_bytes()
    f = []
    if b"\r" in raw or b"\n" in raw:
        f.append("prompt file has CR or LF bytes")
    text = raw.decode("utf-8")
    if len(text) > MAX_CHARS:
        f.append(f"prompt {len(text)} chars > {MAX_CHARS}")
    musts = ("Video 1", "Picture 1", "Sound effects only:") if need_sfx else ("Video 1", "Picture 1")   # kept-soundtrack audio prompts have no SFX bed
    for must in musts:
        if must not in text:
            f.append(f"prompt lacks {must!r}")
    if SPEAKER.search(text):
        f.append("prompt names a speaker id")
    if LANG.search(text):
        f.append("prompt carries a language tag")
    if "<d>" in text:
        f.append("prompt has a <d> token")
    return f


def check_sheet_manifest(u, fixed_dir):
    """C7 on a manifest unit: the prompt the unit uses (audio prompt for kept-audio units) carries the sheet clause for its SHEET_/KAMADEVA_ pictures."""
    key = "prompt_audio_file" if u.get("audio_mode", "none") != "none" and u.get("prompt_audio_file") else "prompt_file"
    if not u.get(key) or not (fixed_dir / u[key]).is_file():
        return [f"{key} missing"]
    text = (fixed_dir / u[key]).read_text(encoding="utf-8")
    return bp.check_c7(text, u["images"])


def check_prompts(u, fixed_dir):
    f = []
    for key in ("prompt_file", "prompt_audio_file"):
        if u.get(key) and (fixed_dir / u[key]).is_file():
            f += [f"{key}: {x}" for x in check_prompt(fixed_dir / u[key], need_sfx=(key != "prompt_audio_file"))]
    if u.get("audio_mode", "none") != "none" and u.get("prompt_audio_file") and (fixed_dir / u["prompt_audio_file"]).is_file():
        audio_text = (fixed_dir / u["prompt_audio_file"]).read_text(encoding="utf-8")
        f += [f"prompt_audio_file (audio rule): {x}" for x in bp.check_audio_prompt(audio_text, preset_sound=bp.is_preset(u["prompt_audio_file"]))]
    return f


def check_settings(m, u):
    f = []
    s = m["settings"]
    for k, want in EXPECT.items():
        if s.get(k) != want:
            f.append(f"{k} {s.get(k)!r} != director {want!r}")
    if "audio_shift" in s:
        f.append(f"audio_shift {s['audio_shift']} is a known-wrong field (director pins audio shift 3.0): drop it")
    if u.get("video_prompt_type") != EXPECT_VPT:
        f.append(f"video_prompt_type {u.get('video_prompt_type')!r} != {EXPECT_VPT!r}")
    return f


def check_c6(mode, clip, wav, render):
    """Mode-aware clip check. none: video-only clip. KS: the clip's audio stream within 1 frame of the video.
    AS: video-only clip and the unit wav exists, is 24 kHz mono and has render_frames*1000 samples."""
    f = []
    if mode == "KS":
        if clip["audio"] != 1 or clip["video"] != 1:
            f.append(f"KS clip has {clip['audio']} audio and {clip['video']} video streams: want 1 and 1")
        elif abs(clip["audio_s"] - clip["video_s"]) > 1 / 24:
            f.append(f"KS audio {clip['audio_s']:.4f} s vs video {clip['video_s']:.4f} s: more than 1 frame apart")
        return f
    if clip["audio"] != 0 or clip["video"] != 1:
        f.append(f"clip has {clip['audio']} audio and {clip['video']} video streams: want video only")
    if mode == "AS":
        if wav is None or not Path(wav).is_file():
            f.append("AS: unit wav missing")
        else:
            import soundfile as sf
            info = sf.info(str(wav))
            if info.samplerate != 24000 or info.channels != 1 or info.frames != render * 1000:
                f.append(f"AS wav {info.samplerate} Hz {info.channels} ch {info.frames} samples: want 24000 mono {render * 1000}")
    return f


def probe_av(path):
    """probe() plus the audio and video stream durations (seconds)."""
    out = probe(path)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(path)],
                       capture_output=True, text=True, check=True).stdout
    secs = {s["codec_type"]: float(s.get("duration") or 0) for s in json.loads(d).get("streams", [])}
    out["audio_s"], out["video_s"] = secs.get("audio", 0.0), secs.get("video", 0.0)
    return out


def check_take(t, m):
    """One pilot take (build_reel3_pilot.PILOT3): the same checks, on the pack files the batch uses."""
    unit = t["unit"]
    u = next(x for x in m["units"] if x["unit_id"] == unit)
    v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
    render = v2["render_frames"]
    mode = t["mode"]
    rv = bp.PACK / "refvideo" / (f"{unit}_ks.mp4" if mode == "KS" else f"{unit}.mp4")
    clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
    prompt = bp.FIXED / "prompts" / t["prompt"]
    raw = prompt.read_text(encoding="utf-8") if prompt.is_file() else ""
    wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else (bp.UNIT_AUDIO / "en" / f"{unit}.wav" if mode == "KS" else None)
    picture_max = max((int(n) for n in PICTURE.findall(raw)), default=0)
    missing = [n for n in u["images"] if bp.find_image(n) is None]
    res = {"C1 frames": ([] if clip["frames"] == render else [f"ref clip {clip['frames']} frames != render {render}"])
           + ([] if (render - 107) % 17 == 0 else [f"render {render} off grid"]),
           "C2 files": ([f"prompt {t['prompt']} missing"] if not prompt.is_file() else [])
           + ([f"refvideo {rv.name} missing from pack"] if not rv.is_file() else [])
           + [f"image {n} not under reel3_masters" for n in missing],
           "C3 refs": ([] if len(u["images"]) == picture_max else
                       [f"{len(u['images'])} image refs but the prompt's highest <Picture N> is {picture_max}"]),
           "C4 prompt": ([f"{t['prompt']}: {x}" for x in check_prompt(prompt, need_sfx=(mode == "none"))] if prompt.is_file() else [])
           + ([f"{t['prompt']} (audio): {x}" for x in bp.check_audio_prompt(raw, preset_sound=bp.is_preset(t["prompt"]))] if mode != "none" and raw else []),
           "C5 settings": check_settings(m, u),
           "C6 video-only": check_c6(mode, clip, wav, render),
           "C7 sheet": bp.check_c7(bp.prompt_for_images(raw, u["images"]), u["images"]) if raw else ["prompt missing"]}
    return f"{unit}{t['take']} {mode}", res


def run(manifest_path=bp.MANIFEST, write_report=True):
    fixed_dir = Path(manifest_path).parent
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    rows = []
    for u in m["units"]:
        uid = u["unit_id"]
        v2 = json.loads((bp.UNITS_V2 / f"{uid}.json").read_text(encoding="utf-8"))
        clip_path = bp.CLIPS_V2 / f"{uid}.mp4"
        clip = probe_av(clip_path) if clip_path.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None,
                                                                "audio_s": 0, "video_s": 0}
        mode = "none" if u.get("audio_mode", "none") == "none" else "AS"   # manifest "S" units ride on their unit wav
        wav = bp.UNIT_AUDIO / "en" / f"{uid}.wav" if mode == "AS" else None
        res = {"C1 frames": check_frames(u, v2, clip),
               "C2 files": check_files(u, fixed_dir),
               "C3 refs": check_refs(u, fixed_dir),
               "C4 prompt": check_prompts(u, fixed_dir),
               "C5 settings": check_settings(m, u),
               "C6 video-only": check_c6(mode, clip, wav, v2["render_frames"]),
               "C7 sheet": check_sheet_manifest(u, fixed_dir)}
        rows.append((uid, res))
    takes = []
    for t in bp.PILOT3:
        takes.append(check_take(t, m))
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    tcounts = {c: [0, 0] for c in CHECKS}
    for _, res in takes:
        for c in CHECKS:
            tcounts[c][0 if not res[c] else 1] += 1
    rows = rows + takes
    lines = ["| unit | " + " | ".join(CHECKS) + " |", "|" + "---|" * (len(CHECKS) + 1)]
    for uid, res in rows:
        lines.append(f"| {uid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    lines.append("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    lines.append("| PILOT TAKES | " + " | ".join(f"{tcounts[c][0]}/{tcounts[c][1]}" for c in CHECKS) + " |")
    detail = [f"- {uid} {c}: {x}" for uid, res in rows for c in CHECKS for x in res[c]]
    notes = [f"- manifest look_plate_optional (not in refs, file not on disk): {u['unit_id']} {u['look_plate_optional']}"
             for u in m["units"] if u.get("look_plate_optional")]
    text = "\n".join(lines) + "\n\n## Failures\n" + ("\n".join(detail) or "none") + "\n\n## Notes\n" + ("\n".join(notes) or "none") + "\n"
    print("\n".join(lines))
    print(f"{sum(len(r[c]) for _, r in rows for c in CHECKS)} findings; details in the report")
    if write_report:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text("# Reel 3 preflight report\n\nLocal checks only (no network, no render). Source: "
                          "gemini_return/fixed manifest, blender_kit units_v2 and clips_v2.\n\n" + text, encoding="utf-8")
    failed = sum(counts[c][1] + tcounts[c][1] for c in CHECKS)
    return failed, counts, rows


def decode_batch(batch, folder=None):
    """The settings blob of a built batch: {shot id: settings} (the same blob the runner reads). folder: override of the batch folder."""
    import base64
    import build_h3_batch as bh
    d = Path(folder) if folder else HERE / "colab_batches" / batch
    text = (d / "run.py").read_text(encoding="utf-8")
    m = bh.SETTINGS_RE.search(text)
    if m:
        return json.loads(base64.b64decode(m.group(1)))
    # split batches (build_h3_batch.split_blobs): the settings literal is in /content/_blobK.txt, written by the upload_NN.py parts
    parts = {}
    for f in sorted(d.glob("upload_*.py")):
        src = f.read_text(encoding="utf-8")
        p = re.search(r'open\("([^"]+)", "[wa]"\)', src)
        c = re.search(r'^c = "([A-Za-z0-9+/=]*)"', src, re.M)
        if p and c:
            parts[p.group(1)] = parts.get(p.group(1), "") + c.group(1)
    for data in parts.values():
        try:
            obj = json.loads(base64.b64decode(data))
        except Exception:
            continue
        if isinstance(obj, dict) and obj and all(isinstance(v, dict) and "video_length" in v for v in obj.values()):
            return obj
    raise ValueError(f"{batch}: settings blob not found")


def expected_settings(route):
    """The director's settings for a route: sing8 = Singularity v2 + Turbo 8-step; pika6 = Pika H3 Flex Ref2VA 6-step."""
    if route == "pika6":
        model, lora, vpt = hd.PRESET["ref2va"]
        return {"model_type": model, "activated_loras": [hd.LORA_URL + lora], "sample_solver": "pika_renoise",
                "num_inference_steps": 6, "flow_shift": 12, "guidance_scale": 1, "video_prompt_type": vpt + "V-U"}
    lora, steps = hd.TURBO["sing8"]
    return {"model_type": hd.SING_MODEL, "activated_loras": [hd.TURBO_URL + lora], "sample_solver": "euler",
            "num_inference_steps": steps, "flow_shift": 12, "guidance_scale": 1, "video_prompt_type": hd.PRESET["ref2va"][2] + "V-U"}


def check_full(meta, folder=None, batch=bp.FULL_BATCH):
    """C1-C7 on every row of the built full batch (meta from build_reel3_pilot.full_plan): the settings blob against the
    pack files, the render length, the picture count, the prompt, the director settings, the clip mode and the sheet clause."""
    blob = decode_batch(batch, folder)
    exp = expected_settings("sing8")
    rows, bad = [], 0
    for r in meta:
        s = blob[r["id"]]
        unit, mode = r["unit"], r["mode"]
        v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
        render = v2["render_frames"]
        rv = bp.PACK / "refvideo" / f"{unit}.mp4"
        clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
        wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else None
        pics = r["pictures"]
        n_pics = len(s.get("image_refs", [])) + ("image_start" in s) + ("image_end" in s)
        top = max((int(n) for n in PICTURE.findall(s["prompt"])), default=0)
        text = s["prompt"]
        res = {"C1 frames": ([] if s["video_length"] == render else [f"video_length {s['video_length']} != render {render}"])
               + ([] if clip["frames"] == render else [f"refvideo {clip['frames']} frames != render {render}"]),
               "C2 files": [f"{p} missing" for p in ((bp.PACK / "refs" / n) for n in pics) if not p.is_file()]
               + ([] if rv.is_file() else [f"refvideo {rv.name} missing"])
               + ([f"audio {wav.name} missing" for _ in [0] if wav is not None and not wav.is_file()]),
               "C3 refs": ([] if n_pics == top == len(pics) else [f"{n_pics} pictures (refs+start/end) != highest Picture {top} != {len(pics)} listed"]),
               "C4 prompt": ([x for x in check_prompt_text(text, need_sfx=(mode == "none"))]
                             + ([f"audio rule: {x}" for x in bp.check_audio_prompt(r["raw"], preset_sound=False)] if mode != "none" else [])
                             + ([] if not r.get("silent") or bp.SILENT_LINE in text else ["silent line missing on a mode-none row"])),
               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() if s.get(k) != v]
               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == r["seed"] else ["resolution or seed differs"])
               + ([] if s.get("image_prompt_type", "") == r["ipt"] else [f"image_prompt_type {s.get('image_prompt_type')!r} != {r['ipt']!r}"])
               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else mode) else [f"audio_prompt_type {s.get('audio_prompt_type')!r} != {mode}"]),
               "C6 video-only": check_c6(mode, clip, wav, render),
               "C7 sheet": bp.check_c7(text, pics)}
        if any(res[c] for c in res):
            bad += 1
        rows.append((r["id"], res))
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    print("| row | " + " | ".join(CHECKS) + " |")
    for sid, res in rows:
        print(f"| {sid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    print("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    for sid, res in rows:
        for c in CHECKS:
            for x in res[c]:
                print(f"  {sid} {c}: {x}")
    return rows, bad


def check_prompt_text(text, need_sfx=True):
    """check_prompt for an in-memory prompt (the row text the runner gets)."""
    f = []
    if "\r" in text or "\n" in text:
        f.append("prompt has a line break")
    if len(text) > MAX_CHARS:
        f.append(f"prompt {len(text)} chars > {MAX_CHARS}")
    for must in ("Video 1", "Picture 1") + (("Sound effects only:",) if need_sfx else ()):
        if must not in text:
            f.append(f"prompt lacks {must!r}")
    if SPEAKER.search(text) or LANG.search(text) or "<d>" in text:
        f.append("prompt names a speaker, language tag or <d>")
    return f


def all_in(batch=bp.ALL_IN_BATCH, write=False):
    """Mode-aware C1-C6 over every row of reel3_all_in, read from the built batch's settings blob and the pack files.
    Prints the per-row settings (model, lora, solver, steps, shift, guidance, vpt, apt, resolution, frames, seed, files)."""
    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
    blob = decode_batch(batch)
    rows, bad = [], 0
    for spec in bp.ALL_IN:
        sid = spec["row"]
        s = blob[sid]
        unit, mode, route = spec["unit"], spec["mode"], spec["route"]
        u = next(x for x in m["units"] if x["unit_id"] == unit)
        v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
        render = v2["render_frames"]
        rv = bp.PACK / "refvideo" / (f"{unit}_ks.mp4" if mode == "KS" else f"{unit}.mp4")
        clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
        prompt_path = bp.FIXED / "prompts" / spec["prompt"]
        raw = prompt_path.read_text(encoding="utf-8") if prompt_path.is_file() else ""
        exp = expected_settings(route)
        wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else None
        picture_max = max((int(n) for n in PICTURE.findall(raw)), default=0)
        images = spec.get("images") or u["images"]
        refs = [bp.PACK / "refs" / n for n in images]   # the pack copies; the blob holds VM paths
        n_refs = len(s.get("image_refs", []))
        res = {"C1 frames": ([] if s["video_length"] == render else [f"video_length {s['video_length']} != render {render}"])
               + ([] if clip["frames"] == render else [f"refvideo {clip['frames']} frames != render {render}"]),
               "C2 files": ([f"prompt missing" for _ in [0] if not prompt_path.is_file()]
                            + [f"ref {p.name} missing" for p in refs if not p.is_file()]
                            + ([] if rv.is_file() else [f"refvideo {rv.name} missing"])
                            + ([f"audio {wav.name} missing" for _ in [0] if wav is not None and not wav.is_file()])),
               "C3 refs": ([] if n_refs == picture_max else [f"{n_refs} refs != highest Picture {picture_max}"]),
               "C4 prompt": ([f"{spec['prompt']}: {x}" for x in (bp.check_audio_prompt(raw, preset_sound=bp.is_preset(spec["prompt"])) if mode != "none" else check_prompt(prompt_path))]
                             if prompt_path.is_file() else []),
               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() if s.get(k) != v]
               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else mode) else
                  [f"audio_prompt_type {s.get('audio_prompt_type')!r} != mode {mode}"])
               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == spec["seed"] else ["resolution or seed differs"]),
               "C6 video-only": check_c6(mode, clip, (bp.PACK / "audio" / f"{unit}.wav") if mode == "AS" else
                                         (bp.UNIT_AUDIO / "en" / f"{unit}.wav" if mode == "KS" else None), render),
               "C7 sheet": bp.check_c7(bp.prompt_for_images(raw, images), images) if raw else ["prompt missing"]}
        if any(res[c] for c in res):
            bad += 1
        rows.append((sid, res))
        print(f"{sid}: route {route} model {s['model_type']} lora {Path(s['activated_loras'][0]).name} "
              f"solver {s['sample_solver']} steps {s['num_inference_steps']} shift {s['flow_shift']} guidance {s['guidance_scale']} "
              f"vpt {s['video_prompt_type']} apt {s['audio_prompt_type'] or '-'} res {s['resolution']} frames {s['video_length']} "
              f"seed {s['seed']} refs {[Path(r).name for r in s.get('image_refs', [])]} "
              f"video_guide {Path(s['video_guide']).name if s.get('video_guide') else '-'} "
              f"audio_guide {Path(s['audio_guide']).name if s.get('audio_guide') else '-'}")
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    print("| row | " + " | ".join(CHECKS) + " |")
    for sid, res in rows:
        print(f"| {sid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    print("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    for sid, res in rows:
        for c in CHECKS:
            for x in res[c]:
                print(f"  {sid} {c}: {x}")
    return rows, bad


def main():
    failed, _, _ = run()
    _, bad = all_in()
    return 1 if failed or bad else 0


if __name__ == "__main__":
    sys.exit(main())
