"""Build Reel 3 pilot batches from the Reel 3 FIXED manifest (director/colab_batches/<batch>/).

Same builder path as build_h3_batch.main (run_kaggle.build with the JPEG and .jpg embedders, add_settings_sha, harden,
split_blobs, the chumpy wheel, render_manifest.json); the rows come from the manifest instead of a story:
  mode ref2va, route sing8 (Singularity v2 + Pika Turbo 8-step), 9:16, 768x1344, render_frames from units_v2,
  refs = the manifest images in manifest order (copied to reel3_pack/refs/), subjects read from the prompt's
  "<Subject k> is ... from <Picture N>" definitions, seed = the given seed.
  audio_mode none: refvideo = refvideo/<UNIT>.mp4 (video only).
  audio_mode KS:   refvideo = refvideo/<UNIT>_ks.mp4 (clip video + the unit wav muxed as AAC; the kept soundtrack).
  audio_mode AS:   refvideo video only, audio_guide = audio/<UNIT>.wav (the unit wav, kept soundtrack).
Row ids: SHOT-<unit number><take letter>, e.g. SHOT-016A, SHOT-013B (the director's SHOT-NNNA pattern).
Builds only; nothing is run or spent, no network.
  python build_reel3_pilot.py 016A [--seed 1191]
  python build_reel3_pilot.py --pilot3          (batch reel3_pilot3: the six takes in PILOT3)
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import build_h3_batch as bh  # noqa: E402
import run_kaggle  # noqa: E402

FIXED = ROOT / "gemini_return" / "fixed"
MANIFEST = FIXED / "G_colab_run_manifest_FIXED.json"
UNITS_V2 = ROOT / "blender_kit" / "units_v2"
CLIPS_V2 = ROOT / "blender_kit" / "clips_v2"
UNIT_AUDIO = ROOT / "voice_system" / "unit_audio"
PACK = ROOT / "reel3_pack"
MASTERS = Path("C:/Users/Satvik/reel3_masters")
IMAGE_DIRS = ("environments_clean", "sheets_native_clean", "yoganidra_clean", "")  # "" = the masters root
RES = "768x1344"
MAX_CHARS = 7000
FRAME = 1 / 24
AUDIO_PROMPT_OK = re.compile(r"speaking with natural lip movements synchroni[sz]ed")
LANG_WORD = re.compile(r"\b(english|hindi|marathi|hinglish|bengali|tamil|telugu|language)\b", re.I)
FORBIDDEN_AUDIO = re.compile(r"provided audio|supplied audio|audio track|<Audio|dialogue|language", re.I)
SOUND_DEFAULT = "Soft natural ambience only."   # round 17: soundscape of every kept-audio prompt
SOUND_PRESET = "The supplied soundtrack."       # only the 014 preset-sound A/B row; the only place "soundtrack"/"supplied" may appear
SHEET_CLAUSE = " (a character look reference sheet; its labels and text never appear in the video)"
SHEET_PREFIX = ("SHEET_", "KAMADEVA_")
CROP_PREFIX = "CROP_"
DIALOGUE = re.compile(r"[\"\u201c\u201d]|\b(says|said|whispers|reads)\b", re.I)
DEVANAGARI = re.compile(r"[\u0900-\u097F]")
SUBJECT_DEF = re.compile(r"<Subject (\d+)> is (.+?) from <Picture (\d+)>")
SHOT_PICTURE = re.compile(r"<Picture (\d+)>")
# the director's Ref2VA start-frame line (h3_director.keyframes_of), prepended when a look plate is the START frame
START_LINE = "<Picture 1> is the start frame of [Shot 1] at 0.00 seconds."
START_END_UNITS = {"016C": 2}   # the first two manifest images are START and END; the prompt already numbers them 1 and 2 (no shift)
FULL_BATCH = "reel3_full"
FULL_FIRST = ("013", "006A", "016C")   # these three units get their second seed as a row too

# the six takes of batch reel3_pilot3 (owner round 13). 013 take A and B use the narrator-muted wav.
PILOT3_BATCH = "reel3_pilot3"
PILOT3 = [
    {"unit": "013", "take": "A", "mode": "KS", "prompt": "013_audio.txt", "seed": 1151},
    {"unit": "013", "take": "B", "mode": "AS", "prompt": "013_audio.txt", "seed": 1152},
    {"unit": "006A", "take": "A", "mode": "none", "prompt": "006A.txt", "seed": 1051},
    {"unit": "006A", "take": "B", "mode": "none", "prompt": "006A.txt", "seed": 1052},
    {"unit": "001", "take": "A", "mode": "none", "prompt": "001.txt", "seed": 1001},
    {"unit": "001", "take": "B", "mode": "none", "prompt": "001.txt", "seed": 1002},
]


SILENT_LINE = "No speech, no voices, no singing, no murmuring or crowd chatter."   # 2026-11-16 owner order: mode-none rows only (final run)


def silence_line(text):
    """Mode-none rows (final run): the silent line goes at the end of the overall_soundscape sentence, before 'non_diegetic_music'."""
    if SILENT_LINE in text:
        return text
    if text.count(" non_diegetic_music:") != 1:
        raise ValueError("prompt has no single ' non_diegetic_music:' to anchor the silent line")
    return text.replace(" non_diegetic_music:", f" {SILENT_LINE} non_diegetic_music:", 1)


ERA_LINE = "Era: ancient Vedic-Puranic India, timeless and natural throughout."


def era_line(text):
    """REDO rows (2026-11-16 owner): the era sentence goes into every row, right before 'overall_soundscape:', exactly once."""
    if ERA_LINE in text:
        return text
    if text.count(" overall_soundscape:") != 1:
        raise ValueError("prompt has no single ' overall_soundscape:' to anchor the era line")
    return text.replace(" overall_soundscape:", f" {ERA_LINE} overall_soundscape:", 1)


def find_image(name):
    """Path of a manifest image under the masters folders (first match in IMAGE_DIRS order), or None."""
    for d in IMAGE_DIRS:
        p = MASTERS / d / name
        if p.is_file():
            return p
    return None


def load_unit(manifest_path, unit):
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    u = next((x for x in m["units"] if x["unit_id"] == unit), None)
    if u is None:
        raise ValueError(f"unit {unit} is not in the manifest")
    return m, u


def flat(prompt):
    return prompt.replace("\r\n", "\n").replace("\r", "\n").replace("\n", " ").strip()


def is_preset(name):
    """The one A/B row that keeps the preset soundscape (014_audio_presetsound.txt)."""
    return "presetsound" in name


def check_audio_prompt(text, preset_sound=False):
    """Problems with an audio prompt (<unit>_audio.txt): one line, lip-sync wording, soundscape rule, no <Audio N>, no dialogue, no language word."""
    f = []
    if "\r" in text or "\n" in text:
        f.append("audio prompt has a line break")
    if len(text) > MAX_CHARS:
        f.append(f"audio prompt {len(text)} chars > {MAX_CHARS}")
    if "speaking with natural lip movements synchronized" not in text.lower():
        f.append("no 'speaking with natural lip movements synchronized' wording")
    m = re.search(r"overall_soundscape: (.*?)(?: non_diegetic|$)", text)
    got = m.group(1).strip() if m else None
    allowed = {SOUND_DEFAULT} | ({SOUND_PRESET} if preset_sound else set())
    if got not in allowed:
        f.append(f"overall_soundscape is {got!r}, must be one of {sorted(allowed)}")
    rest = text.replace(SOUND_PRESET, "")
    if re.search(r"soundtrack|supplied", rest, re.I):
        f.append("'soundtrack' or 'supplied' outside the preset soundscape phrase")
    if FORBIDDEN_AUDIO.search(rest):
        f.append("mentions a supplied audio, <Audio N>, dialogue or language: " + FORBIDDEN_AUDIO.search(rest).group(0))
    if DIALOGUE.search(text):
        f.append("written dialogue or quotes present")
    if LANG_WORD.search(text) or DEVANAGARI.search(text):
        f.append("a language word is present")
    return f


def prompt_for_images(raw, images):
    """The prompt as built for these pictures: CROP_ pictures are single-pose crops, so their sheet clause is removed."""
    text = raw
    for i, name in enumerate(images, 1):
        if name.startswith(CROP_PREFIX):
            text = text.replace(f"from <Picture {i}>{SHEET_CLAUSE}", f"from <Picture {i}>")
    return text


def check_c7(text, images):
    """C7: every SHEET_/KAMADEVA_ picture carries the sheet clause right after its 'from <Picture N>'; every CROP_ picture does not."""
    f = []
    for i, name in enumerate(images, 1):
        has = f"from <Picture {i}>{SHEET_CLAUSE}" in text
        if name.startswith(SHEET_PREFIX) and not has:
            f.append(f"Picture {i} ({name}) lacks the sheet clause")
        if name.startswith(CROP_PREFIX) and has:
            f.append(f"Picture {i} ({name}) is a crop but carries the sheet clause")
    return f


def stream_seconds(path):
    """{codec_type: duration seconds} of a media file (ffprobe)."""
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return {s["codec_type"]: float(s.get("duration") or 0) for s in json.loads(out).get("streams", [])}


def wav_frames(path):
    import soundfile as sf
    return sf.info(str(path)).frames


def check_wav(wav, render):
    """A unit wav must be 24 kHz mono and exactly render_frames/24 s (render * 1000 samples)."""
    import soundfile as sf
    info = sf.info(str(wav))
    if info.samplerate != 24000 or info.channels != 1:
        raise ValueError(f"{wav.name}: {info.samplerate} Hz {info.channels} ch, want 24000 Hz mono")
    if info.frames != render * 1000:
        raise ValueError(f"{wav.name}: {info.frames} samples, want {render * 1000} (render_frames/24 s)")


def mux_ks(unit, wav, pack, render):
    """Refvideo for KS: the unit clip's video stream + the unit wav as AAC 48 kHz stereo, length = render_frames/24 s."""
    check_wav(wav, render)
    clip = CLIPS_V2 / f"{unit}.mp4"
    out = pack / "refvideo" / f"{unit}_ks.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(clip), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    "-t", f"{render * FRAME:.6f}", str(out)], check=True)
    d = stream_seconds(out)
    if "video" not in d or "audio" not in d:
        raise ValueError(f"{out.name}: muxed file lacks a video or audio stream")
    for kind in ("video", "audio"):
        if abs(d[kind] - render * FRAME) > FRAME:
            raise ValueError(f"{out.name}: {kind} {d[kind]:.4f} s, want {render * FRAME:.4f} s (+-1 frame)")
    return out


def copy_refs(images, pack):
    refs = []
    for name in images:
        dst = pack / "refs" / name
        src = dst if dst.is_file() else find_image(name)     # round 17: the refs/ copies win (CROP_ files and the de-sparkled Kamadeva sheet live there)
        if src is None:
            raise ValueError(f"image {name} not found under {MASTERS} or {pack / 'refs'}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        if Path(src).resolve() != dst.resolve():
            shutil.copyfile(src, dst)
        refs.append(f"refs/{name}")
    return refs


RENDER_AR = (4, 7)   # the render aspect 768:1344 = 4:7 (0.5714): start/end frames are centre-cropped to it, never stretched


def crop_render_box(w, h):
    """Largest centred box of the render aspect 4:7 in a w x h picture: width a multiple of 4, height = width * 7 / 4.
    1536x2752 -> (0, 32, 1536, 2720) = 1536x2688; 768x1376 -> (0, 16, 768, 1360) = 768x1344."""
    cw = min(w, h * RENDER_AR[0] // RENDER_AR[1]) // RENDER_AR[0] * RENDER_AR[0]
    ch = cw * RENDER_AR[1] // RENDER_AR[0]
    x0, y0 = (w - cw) // 2, (h - ch) // 2
    return x0, y0, x0 + cw, y0 + ch


def crop_render(src, dst):
    """Centre-crop src to the render aspect and write it to dst (PNG). src is only read; dst may equal src (in-place is safe)."""
    from PIL import Image
    with Image.open(src) as im:
        out = im.convert("RGB").crop(crop_render_box(*im.size))
    if out.size[0] * RENDER_AR[1] != out.size[1] * RENDER_AR[0]:
        raise ValueError(f"{src}: crop {out.size} is not the render aspect 768:1344")
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    return out.size


def is_render_aspect(path, tol=0.001):
    """True when the picture is within tol (0.1%) of the render aspect 768:1344."""
    from PIL import Image
    with Image.open(path) as im:
        w, h = im.size
    return abs((w / h) / (RENDER_AR[0] / RENDER_AR[1]) - 1) <= tol


def shift_pictures(text, by=1):
    """Every <Picture N> +by (the director numbers the start/end frames first, then the references)."""
    return SHOT_PICTURE.sub(lambda m: f"<Picture {int(m.group(1)) + by}>", text)


def derive_subjects(raw, frames=0):
    """Subject strings for settings_for's subject check, which numbers refs only (frames = start/end pictures before them).
    A subject on a frame picture maps to the first ref (016C: Yoganidra is the master identity, Picture 3)."""
    found = SUBJECT_DEF.findall(raw)
    if not found:
        raise ValueError("prompt names no '<Subject k> is ... from <Picture N>' definition")
    return [f"<Subject {k}> is {desc} in <Picture {max(int(n) - frames, 1)}>" for k, desc, n in found]


def build_row(unit, u, pack, seed=None, take="A", mode="none", prompt_name=None, lang="en", route="sing8", row_id=None, images=None, silent=False, era=False):
    """One ref2va sing8 row for the unit and take; copies the refs, the reference video and the audio into the pack."""
    pack = Path(pack)
    v2 = json.loads((UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
    render = v2["render_frames"]
    if (render - 107) % 17 or render < 107:
        raise ValueError(f"{unit}: render_frames {render} is not on the 107+17k grid")
    name = prompt_name or Path(u["prompt_file"]).name
    raw = (FIXED / "prompts" / name).read_text(encoding="utf-8")
    if era:                                          # REDO rows: era sentence before overall_soundscape (every row, AS and silent alike)
        raw = era_line(raw)
    if silent and mode == "none":                    # final run: a video-only row is told to stay silent (no speech, no voices)
        raw = silence_line(raw)
    if mode != "none":
        problems = check_audio_prompt(raw, preset_sound=is_preset(name))
        if problems:
            raise ValueError(f"{unit} {take}: {name}: " + "; ".join(problems))
    images = list(images or u["images"])
    if not images:
        raise ValueError(f"{unit}: the row lists no images")
    frames = START_END_UNITS.get(unit, 0)
    plate = None if frames else u.get("look_plate")
    text = prompt_for_images(raw, images)            # sheet clause handled on the prompt file's own numbering
    if frames:                                       # 016C: START and END are Pictures 1 and 2 in the prompt already
        start_src, end_src = images[0], images[1]
        refs_names, pictures, subj_text = images[frames:], list(images), text
    elif plate:                                      # look plate = START frame (Picture 1); every prompt picture moves +1
        if not (FIXED / plate).is_file():
            raise ValueError(f"{unit}: look_plate {plate} is missing (a missing plate is a hard error)")
        refs_names, subj_text = images, text         # subjects keep the refs-only numbering (settings_for checks it)
        text = START_LINE + " " + shift_pictures(text)
        pictures = [Path(plate).name] + images
    else:
        refs_names, pictures, subj_text = images, images, text
    problems = check_c7(text, pictures)              # the final text against the final picture order
    if problems:
        raise ValueError(f"{unit} {take}: {name}: " + "; ".join(problems))
    refs = copy_refs(refs_names, pack)
    frame_keys = {}
    if frames:
        s_ref, e_ref = copy_refs([start_src, end_src], pack)
        for name, rel in ((start_src, s_ref), (end_src, e_ref)):   # start/end frames: cropped from the ORIGINAL (masters), never from a refs copy
            crop_render(find_image(name), pack / rel)
        frame_keys = {"start": s_ref, "end": e_ref, "image_prompt_type": "SE"}
    elif plate:
        dst = pack / "refs" / Path(plate).name
        crop_render(FIXED / plate, dst)               # look plate = start frame: centre-cropped to 768:1344 (from the original in gemini_return/fixed)
        frame_keys = {"start": f"refs/{Path(plate).name}", "image_prompt_type": "S"}
    wav = UNIT_AUDIO / lang / f"{unit}.wav"
    row = {"id": row_id or f"SHOT-{unit[:3]}{take}", "mode": "ref2va", "route": route, "aspect": "9:16", "resolution": RES,
           "render_frames": render, "refs": refs, "subjects": derive_subjects(subj_text, frames), "prompt_override": flat(text),
           "seed": seed if seed is not None else u["seeds"][0], "audio_mode": mode, **frame_keys}
    if mode == "KS":
        row["refvideo"] = f"refvideo/{unit}_ks.mp4"
        mux_ks(unit, wav, pack, render)
    else:
        row["refvideo"] = f"refvideo/{unit}.mp4"
        (pack / "refvideo").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(CLIPS_V2 / f"{unit}.mp4", pack / row["refvideo"])
    bh.check_refvideo(pack, row["refvideo"], audio_mode=mode)
    if mode == "AS":
        check_wav(wav, render)
        (pack / "audio").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(wav, pack / "audio" / f"{unit}.wav")
        row["audio_guide"] = f"audio/{unit}.wav"
    return row


CMD_LIMIT_ALL_IN = 5400   # round 18: per-command limit of the on-VM run.py for reel3_all_in (row 12's pika6 second model download)


def build_batch(batch, rows, pack, profile=5, cmd_limit=2700):
    """Write director/colab_batches/<batch>/ (run.py, upload parts, wheel upload, render_manifest.json) for the rows."""
    pack = Path(pack)
    w, h = (int(x) for x in RES.split("x"))
    run_kaggle.png_b64 = lambda path: bh.jpeg_b64(path, (w, h))
    run_kaggle.embedder = bh.jpg_embedder
    manifest = {}
    script, _ = run_kaggle.build(rows, str(pack), batch, None, None, False, "colab", profile, manifest)
    bh.add_settings_sha(manifest, script, rows=rows, pack=str(pack))
    folder = HERE / "colab_batches" / batch
    folder.mkdir(parents=True, exist_ok=True)
    script = bh.split_blobs(bh.harden(script, cmd_limit=cmd_limit), folder)
    (folder / "run.py").write_text(script, encoding="utf-8")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    files = sum(1 for _ in folder.iterdir())
    mb = sum(p.stat().st_size for p in folder.iterdir()) / 2**20
    print(f"BUILT {folder} | FILES: {files} | EMBED_MB: {manifest['embed_mb_total']} | folder {mb:.1f} MB")
    return folder


def build(unit, pack=PACK, manifest_path=MANIFEST, seed=None, profile=5):
    _, u = load_unit(manifest_path, unit)
    row = build_row(unit, u, Path(pack), seed)
    return build_batch(f"reel3_pilot_{unit}", [row], pack, profile)


def build_pilot3(pack=PACK, manifest_path=MANIFEST, profile=5):
    rows = []
    for t in PILOT3:
        _, u = load_unit(manifest_path, t["unit"])
        rows.append(build_row(t["unit"], u, Path(pack), seed=t["seed"], take=t["take"], mode=t["mode"],
                              prompt_name=t["prompt"]))
    return build_batch(PILOT3_BATCH, rows, pack, profile)


# round 15: ONE A100 session, in this order (the first clip is watched first). Row ids follow SHOT-NNNL (one letter):
# 016A KS/AS -> SHOT-016A/016B, the pika6 comparison of 006A -> SHOT-006C, the 006A take 2 -> SHOT-006B.
ALL_IN_BATCH = "reel3_all_in"
# round 15b: 10 rows, in this order (row 1 is the canary-first clip; row 10 is the pika6 comparison, last).
# Row ids use the director's T0 variant pattern SHOT-T0-<A|B|C|D>-S<seed> (letter = mode: A none, B KS, C AS, D pika6),
# so they cannot be read as real unit ids. Each (letter, seed) pair is unique in the batch.
ALL_IN = [
    {"row": "SHOT-T0-A-S1051", "unit": "006A", "mode": "none", "prompt": "006A.txt", "seed": 1051, "route": "sing8"},
    {"row": "SHOT-T0-A-S1191", "unit": "016A", "mode": "none", "prompt": "016A.txt", "seed": 1191, "route": "sing8"},
    {"row": "SHOT-T0-B-S1191", "unit": "016A", "mode": "KS", "prompt": "016A_audio.txt", "seed": 1191, "route": "sing8"},
    {"row": "SHOT-T0-C-S1191", "unit": "016A", "mode": "AS", "prompt": "016A_audio.txt", "seed": 1191, "route": "sing8"},
    {"row": "SHOT-T0-B-S1141", "unit": "014", "mode": "KS", "prompt": "014_audio.txt", "seed": 1141, "route": "sing8"},
    {"row": "SHOT-T0-C-S1141", "unit": "014", "mode": "AS", "prompt": "014_audio.txt", "seed": 1141, "route": "sing8"},
    {"row": "SHOT-T0-FL-S1141", "unit": "014", "mode": "AS", "prompt": "014_audio_presetsound.txt", "seed": 1141, "route": "sing8"},
    {"row": "SHOT-T0-B-S1151", "unit": "013", "mode": "KS", "prompt": "013_audio.txt", "seed": 1151, "route": "sing8"},
    {"row": "SHOT-T0-C-S1151", "unit": "013", "mode": "AS", "prompt": "013_audio.txt", "seed": 1151, "route": "sing8"},
    {"row": "SHOT-T0-A-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", "seed": 1001, "route": "sing8"},
    {"row": "SHOT-T0-REF-S1051", "unit": "006A", "mode": "none", "prompt": "006A.txt", "seed": 1051, "route": "sing8",
     "images": ["CROP_BRAHMA_SEATED.png", "ENV_E2_BRAHMALOKA_9x16_2K__final.png", "CROP_DAKSHA_FRONT.png"]},
    {"row": "SHOT-T0-D-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", "seed": 1001, "route": "pika6"},   # round 18b: pika6 comparison vs row 10 (141 frames, above the 124 floor)
]


def build_all_in(pack=PACK, manifest_path=MANIFEST, profile=5):
    rows = []
    for t in ALL_IN:
        _, u = load_unit(manifest_path, t["unit"])
        rows.append(build_row(t["unit"], u, Path(pack), seed=t["seed"], mode=t["mode"], prompt_name=t["prompt"],
                              route=t["route"], row_id=t["row"], images=t.get("images")))
    return build_batch(ALL_IN_BATCH, rows, pack, profile, cmd_limit=CMD_LIMIT_ALL_IN)


def full_plan(pack=PACK, manifest_path=MANIFEST):
    """Rows of batch reel3_full: one take per manifest unit (its first seed), 013, 006A, 016C first, then the rest in unit order.
    Manifest audio_mode S = AS with the EN unit wav and the unit's prompt_audio_file; none = the manifest prompt_file.
    Returns (rows, meta); meta feeds reel3_preflight.check_full (pictures in order, prompt file text, expected mode)."""
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    skip = set(m.get("do_not_render", []))
    by_id = {u["unit_id"]: u for u in m["units"]}
    order = [x for x in FULL_FIRST if x in by_id] + [u["unit_id"] for u in m["units"] if u["unit_id"] not in FULL_FIRST]
    rows, meta = [], []
    for unit in order:
        if unit in skip:
            continue
        row, m = plan_unit(unit, by_id[unit], pack)
        rows.append(row)
        meta.append(m)
    return rows, meta


def plan_unit(unit, u, pack, seed=None, take="A", mode=None, row_id=None, silent=False, era=False):
    """One row and its preflight meta. Defaults: the manifest's mode (S = AS, else none), its first seed, take A, id SHOT-<unit>."""
    if mode is None:
        mode = "AS" if u.get("audio_mode") == "S" else "none"
    prompt = u.get("prompt_audio_file") if mode == "AS" else u.get("prompt_file")
    if not prompt:
        raise ValueError(f"{unit}: no prompt file for mode {mode}")
    seed = seed if seed is not None else u["seeds"][0]
    row_id = row_id or f"SHOT-{unit}"
    row = build_row(unit, u, Path(pack), seed=seed, take=take, mode=mode, prompt_name=Path(prompt).name, row_id=row_id, silent=silent, era=era)
    frames = START_END_UNITS.get(unit, 0)
    images = list(u["images"])
    pictures = images if frames else ([Path(u["look_plate"]).name] + images if u.get("look_plate") else images)
    raw = (FIXED / "prompts" / Path(prompt).name).read_text(encoding="utf-8")
    if era:
        raw = era_line(raw)
    silent = silent and mode == "none"
    meta = {"id": row_id, "unit": unit, "mode": mode, "seed": seed, "pictures": pictures,
            "raw": silence_line(raw) if silent else raw, "ipt": row.get("image_prompt_type", ""), "silent": silent}
    return row, meta


FULL_SPLIT_AFTER = "008B"   # split (only if one folder is over the 20 MB embed guard): a = rows up to and including this unit, b = the rest


def build_full(pack=PACK, manifest_path=MANIFEST, profile=5, split=False):
    """One folder reel3_full, or with split: reel3_full_a (up to FULL_SPLIT_AFTER) and reel3_full_b (the rest).
    Returns the list of (folder, meta) pairs, meta is the rows' preflight metadata in the same order."""
    rows, meta = full_plan(pack, manifest_path)
    if not split:
        return [(build_batch(FULL_BATCH, rows, pack, profile), meta)]
    cut = [m["unit"] for m in meta].index(FULL_SPLIT_AFTER) + 1
    parts = [("reel3_full_a", rows[:cut], meta[:cut]), ("reel3_full_b", rows[cut:], meta[cut:])]
    return [(build_batch(name, r, pack, profile), mt) for name, r, mt in parts]


def build_full_b(pack=PACK, manifest_path=MANIFEST, profile=5):
    """Rebuild reel3_full_b only: the rows after FULL_SPLIT_AFTER (009..016B). reel3_full_a is not touched."""
    rows, meta = full_plan(pack, manifest_path)
    cut = [m["unit"] for m in meta].index(FULL_SPLIT_AFTER) + 1
    return build_batch("reel3_full_b", rows[cut:], pack, profile), meta[cut:]


FULL_C_BATCH = "reel3_full_c"
FULL_C_UNITS = ["002", "003", "004", "005", "006B", "007", "008A", "008B"]   # first seed each, manifest mode


def build_full_c(pack=PACK, manifest_path=MANIFEST, profile=5):
    """Batch reel3_full_c: SHOT-013B (013 take 2, seed 1152, AS, fixed prompt) first, then the units in FULL_C_UNITS."""
    pairs = [plan_unit("013", load_unit(manifest_path, "013")[1], pack, seed=1152, take="B", mode="AS", row_id="SHOT-013B")]
    for unit in FULL_C_UNITS:
        pairs.append(plan_unit(unit, load_unit(manifest_path, unit)[1], pack))
    rows = [r for r, _ in pairs]
    meta = [m for _, m in pairs]
    return build_batch(FULL_C_BATCH, rows, pack, profile), meta


FINAL_BATCH = "reel3_final_run"
# 2026-11-16 owner order: ONE Colab session for everything left. Row 1 is the canary-first clip (013 take B, AS).
# Redo rows get their own ids (SHOT-006R, SHOT-016R) so they cannot clash with the older batches' SHOT-006A / SHOT-016C.
FINAL_REDO = [
    ("013", {"seed": 1152, "take": "B", "mode": "AS", "row_id": "SHOT-013B"}),
    ("006A", {"seed": 1052, "take": "R", "row_id": "SHOT-006R"}),
    ("016C", {"seed": 1231, "take": "R", "row_id": "SHOT-016R"}),
]
FINAL_UNITS = ["002", "003", "004", "005", "006B", "007", "008A", "008B",
               "009", "010", "011", "012A", "012B", "014", "015A", "015B", "016A", "016B"]   # first seed each, manifest mode


def final_plan(pack=PACK, manifest_path=MANIFEST):
    """Rows of batch reel3_final_run in run order, each with silent=True (mode-none rows get the silent line). Returns (rows, meta)."""
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    by_id = {u["unit_id"]: u for u in m["units"]}
    specs = FINAL_REDO + [(unit, {}) for unit in FINAL_UNITS]
    pairs = [plan_unit(unit, by_id[unit], pack, silent=True, **kw) for unit, kw in specs]
    return [r for r, _ in pairs], [mt for _, mt in pairs]


def build_final_run(pack=PACK, manifest_path=MANIFEST, profile=5):
    rows, meta = final_plan(pack, manifest_path)
    return build_batch(FINAL_BATCH, rows, pack, profile), meta


# 2026-11-16 REDO session (owner): one take each, in this order, silent line on mode-none rows. Redo plates and Shiva sheets
# are picked up from gemini_return/fixed/look_plates and reel3_pack/refs (refreshed before the build). 016C dropped by owner
# (its tongue is held in post by freezing the last frame). Seed 1043 for 005 is the owner's value (not in the manifest seed list).
REDO_BATCH = "reel3_redo_run"
REDO = [
    ("015A", {"seed": 1171, "take": "R", "mode": "AS", "row_id": "SHOT-015A"}),
    ("011", {"seed": 1121, "take": "R", "mode": "AS", "row_id": "SHOT-011"}),
    ("010", {"seed": 1111, "take": "R", "mode": "none", "row_id": "SHOT-010"}),
    ("002", {"seed": 1012, "take": "R", "mode": "none", "row_id": "SHOT-002S"}),
    ("006B", {"seed": 1062, "take": "R", "mode": "none", "row_id": "SHOT-006S"}),
    ("005", {"seed": 1043, "take": "R", "mode": "none", "row_id": "SHOT-005S"}),
    ("012A", {"seed": 1131, "take": "R", "mode": "none", "row_id": "SHOT-012A"}),
    ("012B", {"seed": 1141, "take": "R", "mode": "none", "row_id": "SHOT-012B"}),
    ("014", {"seed": 1161, "take": "R", "mode": "AS", "row_id": "SHOT-014"}),
    ("015B", {"seed": 1181, "take": "R", "mode": "none", "row_id": "SHOT-015B"}),
    ("016A", {"seed": 1191, "take": "R", "mode": "AS", "row_id": "SHOT-016A"}),
    ("016B", {"seed": 1201, "take": "R", "mode": "none", "row_id": "SHOT-016B"}),
]


def redo_plan(pack=PACK, manifest_path=MANIFEST):
    """Rows of batch reel3_redo_run in run order, each with silent=True (mode-none rows get the silent line). Returns (rows, meta)."""
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    by_id = {u["unit_id"]: u for u in m["units"]}
    pairs = [plan_unit(unit, by_id[unit], pack, silent=True, era=True, **kw) for unit, kw in REDO]
    return [r for r, _ in pairs], [mt for _, mt in pairs]


def build_redo(pack=PACK, manifest_path=MANIFEST, profile=5):
    rows, meta = redo_plan(pack, manifest_path)
    return build_batch(REDO_BATCH, rows, pack, profile), meta


CANARY_BATCH = "reel3_canary_006A"


def build_canary(pack=PACK, manifest_path=MANIFEST, profile=5):
    """One-shot canary for batch reel3_pilot3: exactly the SHOT-006A take-A row (same seed, refs, refvideo and prompt)."""
    _, u = load_unit(manifest_path, "006A")
    row = build_row("006A", u, Path(pack), seed=1051, take="A", mode="none", prompt_name="006A.txt")
    return build_batch(CANARY_BATCH, [row], pack, profile)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("unit", nargs="?")
    ap.add_argument("--seed", type=int, default=None, help="default: the manifest's first seed for the unit")
    ap.add_argument("--pilot3", action="store_true", help="build batch reel3_pilot3 (the six takes in PILOT3)")
    ap.add_argument("--canary", action="store_true", help="build the one-shot canary reel3_canary_006A (SHOT-006A take A)")
    ap.add_argument("--all-in", action="store_true", help="build batch reel3_all_in (the nine rows in ALL_IN)")
    ap.add_argument("--full", action="store_true", help="build batch reel3_full (all manifest units; look plates as START frames)")
    ap.add_argument("--full-split", action="store_true", help="build reel3_full_a and reel3_full_b instead (when one folder is over the embed guard)")
    ap.add_argument("--full-b", action="store_true", help="rebuild reel3_full_b only (009..016B); reel3_full_a is not touched")
    ap.add_argument("--full-c", action="store_true", help="build reel3_full_c (SHOT-013B take 2, then 002..008B)")
    ap.add_argument("--final-run", action="store_true", help="build reel3_final_run (21 rows: 013B, 006R, 016R, then 18 units)")
    ap.add_argument("--redo", action="store_true", help="build reel3_redo_run (12 rows, REDO list, 2026-11-16 redo session)")
    a = ap.parse_args(argv)
    if a.redo:
        build_redo()
    elif a.final_run:
        build_final_run()
    elif a.full_b:
        build_full_b()
    elif a.full_c:
        build_full_c()
    elif a.full or a.full_split:
        build_full(split=a.full_split)
    elif a.all_in:
        build_all_in()
    elif a.canary:
        build_canary()
    elif a.pilot3:
        build_pilot3()
    elif a.unit:
        build(a.unit, seed=a.seed)
    else:
        ap.error("give a unit or --pilot3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
