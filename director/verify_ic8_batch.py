"""Verify built ic8 / Ref2VA batch folders before any paid run. Local only: no Colab, no network.

  python verify_ic8_batch.py <batch_folder> [<batch_folder> ...]

Reads the base64 chunks of upload_0*.py (the text after c = " up to the next quote) into {file name: base64} and the
settings line of run.py (line starting settings_all, base64 inside b64decode("...")). Prints one line per shot and exits 1
if any check fails.
"""
import base64
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

RETENTION = ("fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference",
             "fully_copy", "partially_copy", "reference")


def upload_blob(folder):
    blob = ""
    for f in sorted(glob.glob(os.path.join(folder, "upload_0*.py"))):
        s = open(f, encoding="utf-8").read()
        a = s.index('c = "') + 5
        blob += s[a:s.index('"', a)]
    return json.loads(base64.b64decode(blob))


def settings_of(folder):
    run = open(os.path.join(folder, "run.py"), encoding="utf-8").read()
    line = [ln for ln in run.split("\n") if ln.startswith("settings_all")][0]
    return json.loads(base64.b64decode(re.search(r'b64decode\("([^"]+)"\)', line).group(1))), run


def ref_frames(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries",
                          "stream=nb_read_frames", "-of", "csv=p=0", path], capture_output=True, text=True, check=True).stdout
    return int(out.strip())


def check_folder(folder, tmpdir):
    files = upload_blob(folder)
    settings, run = settings_of(folder)
    no_limit = not re.search(r"limit(=| or )\d+|len\(q\) \*", run)
    vids = [n for n in files if n.endswith(".mp4")]
    ok_all = True
    print(f"== {folder}")
    for sid, s in settings.items():
        prompt = s.get("prompt", "")
        steps = (s.get("num_inference_steps"), s.get("num_inference_steps2"))
        rf = None
        checks = {}
        if vids:
            p = os.path.join(tmpdir, os.path.basename(vids[0]))
            with open(p, "wb") as fh:
                fh.write(base64.b64decode(files[vids[0]]))
            rf = ref_frames(p)
            checks["ref frames == render, 17n+5"] = rf == s.get("video_length") and (rf - 5) % 17 == 0
        checks["3 LoRAs"] = len(s.get("activated_loras", [])) == 3
        checks["multipliers have |"] = "|" in s.get("loras_multipliers", "")
        checks["steps 8 and 3"] = steps == (8, 3)
        checks["skip_steps_cache_type empty"] = s.get("skip_steps_cache_type") == ""
        checks["retention markers"] = any(w in prompt for w in RETENTION)
        checks["0 blank lines"] = not re.search(r"\n\s*\n", prompt.strip())
        checks["no queue time limit"] = no_limit
        ok_all = ok_all and all(checks.values())
        print(f"  {sid}: frames {s.get('video_length')} | ref video frames {rf} | LoRAs {len(s.get('activated_loras', []))} | "
              f"multipliers {s.get('loras_multipliers')!r} | steps {steps} | video_prompt_type {s.get('video_prompt_type')!r} | "
              f"skip_steps_cache_type {s.get('skip_steps_cache_type')!r} | retention {'yes' if checks['retention markers'] else 'NO'} | "
              f"blank lines {0 if checks['0 blank lines'] else 'FOUND'} | queue time limit {'none' if no_limit else 'SET'}")
        for name, good in checks.items():
            if not good:
                print(f"    FAIL: {name}")
    return ok_all


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    ok = True
    with tempfile.TemporaryDirectory() as tmpdir:
        for folder in argv:
            ok = check_folder(folder, tmpdir) and ok
    print("ALL CHECKS PASSED" if ok else "CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
