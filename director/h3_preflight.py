"""H3 batch preflight, system v2 rules F1-F4, F1b and F8 (fix plan sec 3 and 11; build brief D2). Local only: no render, no network.

  check_batch(shots, base_dir=None, packs=None) -> list of errors (empty = OK)
  check_batch_warnings(shots, base_dir=None, packs=None) -> list of warnings (never blocks a batch)
  assert_batch(shots, base_dir=None, packs=None) -> prints the warnings, raises ValueError listing every error

Routes and sizes come from h3_director: a shot's effective route is its draft route when stage == "draft"
(draft_route_for), and its size is h3_director.resolution_of(shot, effective route). Unknown routes are errors.
base_dir: when given, refs and start/end frames must exist there. A start/end frame is opened with PIL: an aspect that differs
from the render aspect by more than 1% is an error (WanGP would stretch it); the same aspect at another size is a warning
(WanGP resizes it). F4 (picture-number guard) applies to ref2va shots only: FL2VA's <Picture 1> is the start frame by design.
packs: optional {ref_pack name: [ref paths]} manifest; every shot that declares ref_pack must match its pack's list.
"""
import re
import subprocess
from pathlib import Path

from PIL import Image

from h3_director import FRAMES_MAX, ROUTES, draft_route_for, end_of, frames_for_shot, resolution_of, start_of

FAMILY = {"ic8": "ic8", "ic8draft": "ic8", "q30ic": "q30", "q30draft": "q30"}
MIN_FRAMES_124 = ("ic8", "ic8draft", "q30draft")   # HyperFlow and draft routes need at least one 124-frame window
STORY_RANGE = re.compile(r"S\d+[A-Z]?-S\d+")
MAX_BEATS = 3
ASPECT_TOL = 0.01   # a frame whose aspect differs from the render aspect by more than this is stretched: an error


def _sid(shot):
    return str(shot.get("id", "<no id>"))


def _effective(shot):
    """The route a shot runs on: its draft route for stage "draft", else its own route. Unknown routes raise."""
    route = shot.get("route", "pika6")
    if route not in ROUTES:
        raise ValueError(f"route {route!r} is unknown (routes: {', '.join(ROUTES)})")
    if shot.get("stage", "finish") == "draft":
        route = draft_route_for(route)
    return route


def _is_draft(route):
    return route.endswith("draft")


def _f1(shots, effs):
    """One route family per batch (ic8 with q30 only as q30 fallback shots)."""
    out = []
    ok = [(s, e) for s, e in zip(shots, effs) if e]
    fams = {FAMILY.get(e, e) for _, e in ok}
    if fams == {"ic8", "q30"}:
        out += [f"{_sid(s)}: route {e} is q30 family inside an ic8 batch: only fallback shots may mix (set fallback: true)"
                for s, e in ok if FAMILY.get(e) == "q30" and s.get("fallback") is not True]
    elif len(fams) > 1:
        out.append(f"mixed route families {sorted(fams)}: one family per batch (ic8 with q30 fallback shots is the only mix)")
    return out


def _f1_sizes(shots, effs, sizes):
    """Drafts are compared with drafts and finishes with finishes: one resolution each."""
    out = []
    for drafts in (False, True):
        seen = {}
        for s, e, size in zip(shots, effs, sizes):
            if e and _is_draft(e) == drafts:
                seen.setdefault(size, []).append(_sid(s))
        if len(seen) > 1:
            label = "DRAFT" if drafts else "FINISH"
            out.append(f"{label} shots need one resolution, got " + "; ".join(f"{r} for {ids}" for r, ids in seen.items()))
    return out


def _f1b(shots, effs):
    """continuity_group: all shots of a group share one route family; if one is fallback, all of them are."""
    groups = {}
    for s, e in zip(shots, effs):
        if e and s.get("continuity_group") is not None:
            groups.setdefault(s["continuity_group"], []).append((s, e))
    out = []
    for g, members in groups.items():
        fams = {FAMILY.get(e, e) for _, e in members}
        if len(fams) > 1:
            out.append(f"continuity_group {g!r}: route families {sorted(fams)} differ: one family per group")
        if any(s.get("fallback") is True for s, _ in members) and not all(s.get("fallback") is True for s, _ in members):
            out.append(f"continuity_group {g!r}: one shot is fallback, so every shot of the group must be (set fallback: true)")
    return out


def _f2(shots, base_dir, packs):
    """Frozen reference pack: one refs list per ref_pack, equal to the manifest for shots that declare one; refs exist under base_dir."""
    out, first = [], {}
    for s in shots:
        refs, name = list(s.get("refs") or []), s.get("ref_pack")
        if base_dir is not None:
            out += [f"{_sid(s)}: ref {r} not found under {base_dir}" for r in refs if not (Path(base_dir) / r).is_file()]
        if name is None:
            continue
        if name in first and first[name][1] != refs:
            out.append(f"{_sid(s)}: ref_pack {name!r} refs {refs} differ from {first[name][0]} {first[name][1]}: same sheets, same order")
        first.setdefault(name, (_sid(s), refs))
        if packs is not None:
            if name not in packs:
                out.append(f"{_sid(s)}: ref_pack {name!r} is not in the pack manifest")
            elif refs != list(packs[name]):
                out.append(f"{_sid(s)}: refs {refs} != pack {name!r} {list(packs[name])}")
    return out


def _frame_checks(shots, sizes, base_dir):
    """F3: (errors, warnings) for start and end frames. Missing files and a stretching aspect are errors; the same aspect at
    another size is a warning (WanGP resizes it to the render size)."""
    errors, warnings = [], []
    if base_dir is None:
        return errors, warnings
    for s, size in zip(shots, sizes):
        if size is None:
            continue
        W, H = (int(x) for x in size.split("x"))
        for p in (start_of(s), end_of(s)):
            if not p:
                continue
            path = Path(base_dir) / p
            if not path.is_file():
                errors.append(f"{_sid(s)}: frame {p} not found under {base_dir}")
                continue
            with Image.open(path) as im:
                w, h = im.size
            if (w, h) == (W, H):
                continue
            if abs((w / h) / (W / H) - 1) > ASPECT_TOL:
                errors.append(f"{_sid(s)}: frame {p} is {w}x{h} (aspect {w / h:.4f}), the render size is {size} "
                              f"(aspect {W / H:.4f}): the frame would be stretched; make it exactly {size}")
            else:
                warnings.append(f"{_sid(s)}: frame {p} is {w}x{h}, the render size is {size}: same aspect, WanGP resizes it; "
                                f"make it {size} to be exact")
    return errors, warnings


def _f4(shots):
    """Ref2VA only: a hand-written prompt_override bypasses the director's picture renumbering, and a start or end frame shifts the
    references down by one. With a frame it must be marked as written for the shifted numbers."""
    return [f"{_sid(s)}: prompt_override with a start or end frame: WanGP numbers the frame <Picture 1>; "
            "set override_numbering_shifted: true once the override uses the shifted numbers"
            for s in shots if s.get("mode") == "ref2va" and s.get("prompt_override") and (start_of(s) or end_of(s))
            and s.get("override_numbering_shifted") is not True]


def _f8(shots, effs):
    """One story shot per render: at most FRAMES_MAX frames, at most MAX_BEATS beats, exactly one story shot named;
    ic8, ic8draft and q30draft at least 124 frames."""
    out = []
    for s, e in zip(shots, effs):
        sid, ss = _sid(s), s.get("story_shots")
        try:
            frames = frames_for_shot(s)
        except (ValueError, KeyError) as err:
            out.append(f"{sid}: render length: {err}")
        else:
            if frames > FRAMES_MAX:
                out.append(f"{sid}: {frames} frames > {FRAMES_MAX}: split the shot")
            if e in MIN_FRAMES_124 and frames < 124:
                out.append(f"{sid}: route {e} needs at least 124 frames, got {frames}")
        beats = s.get("beats")
        if beats is not None:
            n = len(beats) if isinstance(beats, list) else beats
            if not isinstance(n, int) or isinstance(n, bool) or n > MAX_BEATS:
                out.append(f"{sid}: beats {n} must be an int or list of at most {MAX_BEATS}: one render per 2-3 beats")
        one = isinstance(ss, list) and len(ss) == 1
        if ss is not None and not one:
            out.append(f"{sid}: story_shots {ss!r} must be a list of exactly one story shot")
        m = STORY_RANGE.search(f"{s.get('id', '')} {s.get('prompt_file') or ''}")
        if m and not one:
            out.append(f"{sid}: names a range of story shots ({m.group(0)}): one render per story shot "
                       "(legacy multi-shot rebuilds need --skip-preflight)")
    return out


def _route_sizes(shots):
    """(effective routes, render sizes, errors) of a batch; a shot that fails sizing has None in both lists."""
    effs, sizes, out = [], [], []
    for s in shots:
        try:
            e = _effective(s)
            sizes.append(resolution_of(s, e))
            effs.append(e)
        except ValueError as err:
            effs.append(None)
            sizes.append(None)
            out.append(f"{_sid(s)}: {err}")
    return effs, sizes, out


SECTIONS = ("subject_definitions", "summary", "retention_analysis", "detailed_description", "overall_soundscape", "non_diegetic_music")
RETENTION_VIDEO = ("fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference")
RETENTION_AUDIO = ("fully_copy", "partially_copy", "reference")


def _refvideo_frames(path):
    """Frame count of a reference video (ffprobe -count_frames)."""
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                          "stream=nb_read_frames", "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout
    return int(out.strip())


def _f_ic8_multipliers(shots, effs):
    """Route ic8: loras_multipliers must carry the "|" that marks the three accelerators (else Wan2GP adds its own turbo LoRA)."""
    from h3_director import IC8_SETTINGS
    return [f"{_sid(s)}: route ic8 loras_multipliers {m!r} has no \"|\": Wan2GP would add its own turbo LoRA"
            for s, e in zip(shots, effs) if e == "ic8"
            for m in [s.get("loras_multipliers", IC8_SETTINGS["loras_multipliers"])] if not isinstance(m, str) or "|" not in m]


def _f_refvideo(shots, base_dir):
    """A shot with a reference video: its frame count equals the render frame count and sits on the 17n+5 grid."""
    if base_dir is None:
        return []
    out = []
    for s in shots:
        rv = s.get("refvideo")
        if not rv:
            continue
        path = Path(base_dir) / rv
        if not path.is_file():
            out.append(f"{_sid(s)}: reference video {rv} not found under {base_dir}")
            continue
        try:
            render = s["render_frames"] if s.get("render_frames") else frames_for_shot(s)
        except (ValueError, KeyError) as err:
            out.append(f"{_sid(s)}: render length unknown for the reference video check: {err}")
            continue
        try:
            n = _refvideo_frames(path)
        except (subprocess.CalledProcessError, FileNotFoundError, ValueError) as err:
            out.append(f"{_sid(s)}: could not count frames in reference video {rv}: {err}")
            continue
        if n != render or (n - 5) % 17 != 0:
            out.append(f"{_sid(s)}: reference video {rv} has {n} frames, the render has {render}: they must be equal and on the 17n+5 grid")
    return out


def _f_ic8_prompt(shots, effs):
    """Route ic8 in ref2va mode with a hand-written prompt: six sections in order, retention lines tagged, no <Picture in
    summary or detailed_description, no blank line."""
    out = []
    for s, e in zip(shots, effs):
        p = s.get("prompt_override")
        if e != "ic8" or s.get("mode") != "ref2va" or not p:
            continue
        sid, text = _sid(s), p.strip()
        heads = [re.search(rf"(?m)^{name}:", text) for name in SECTIONS]   # a section name starts its line
        pos = [m.start() if m else -1 for m in heads]
        six = bool(heads[0] or heads[2])   # written in the Ref2VA six-section form (subject_definitions or retention_analysis)
        if not six:
            pass   # older short prompts (plan_d2) are not in that form: only the blank-line rule applies to them
        elif min(pos) < 0 or pos != sorted(pos):
            out.append(f"{sid}: prompt must have the sections {', '.join(SECTIONS)} in that order")
        else:
            body = {name: text[pos[i] + len(name) + 1: pos[i + 1] if i + 1 < len(pos) else len(text)] for i, name in enumerate(SECTIONS)}
            lines = [x for x in body["retention_analysis"].splitlines() if x.strip()]
            if not lines:
                out.append(f"{sid}: retention_analysis is empty")
            tag = re.compile(r":\s*(?:" + "|".join(RETENTION_VIDEO + RETENTION_AUDIO) + r")(?![\w])")   # the marker follows the label's colon
            for line in lines:
                if not tag.search(line):
                    out.append(f"{sid}: retention_analysis line has no preservation tag: {line.strip()[:60]!r}")
            for name in ("summary", "detailed_description"):
                if "<Picture " in body[name]:
                    out.append(f"{sid}: <Picture in {name} (use the picture numbers only in the subject lines)")
        if re.search(r"\n\s*\n", text):
            out.append(f"{sid}: prompt has a blank line (WanGP reads it as a second request)")
    return out


def _f_sol3(shots):
    """Ref2VA: no setting may select the "sol3" attention mode (WanGP issue #2696 gives black video)."""
    return [f"{_sid(s)}: setting {k}={v!r} selects sol3 attention: black video on WanGP (issue #2696)"
            for s in shots if s.get("mode") == "ref2va"
            for k, v in s.items() if isinstance(v, str) and "sol3" in v.lower()]


def check_batch(shots, base_dir=None, packs=None):
    """Every preflight error of a batch as a readable string; [] when the batch passes."""
    effs, sizes, out = _route_sizes(shots)
    frame_errors, _ = _frame_checks(shots, sizes, base_dir)
    return (out + _f1(shots, effs) + _f1_sizes(shots, effs, sizes) + _f1b(shots, effs) + _f2(shots, base_dir, packs)
            + frame_errors + _f4(shots) + _f8(shots, effs) + _f_ic8_multipliers(shots, effs) + _f_refvideo(shots, base_dir)
            + _f_ic8_prompt(shots, effs) + _f_sol3(shots))


def check_batch_warnings(shots, base_dir=None, packs=None):
    """Non-blocking findings: start/end frames at the render aspect but another size (WanGP resizes them)."""
    _, sizes, _ = _route_sizes(shots)
    return _frame_checks(shots, sizes, base_dir)[1]


def assert_batch(shots, base_dir=None, packs=None):
    """Prints the warnings; raises ValueError listing every error."""
    for w in check_batch_warnings(shots, base_dir, packs):
        print(f"H3 preflight WARN: {w}")
    errors = check_batch(shots, base_dir, packs)
    if errors:
        raise ValueError("H3 batch preflight failed:\n- " + "\n- ".join(errors))
