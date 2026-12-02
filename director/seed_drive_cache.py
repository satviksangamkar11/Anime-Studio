"""Build seed_run.py: a small Colab script for a CPU-only session that fills MyDrive/wan2gp_cache from drive_cache_manifest_all.json.
  python seed_drive_cache.py --dry-run          -> prints the plan and total GB, writes nothing
  python seed_drive_cache.py [--out seed_run.py] -> writes the script to upload and run on a CPU Colab session with Drive mounted
No model file is downloaded on the PC. The seed is resumable: a file whose size already matches is skipped."""
import argparse
import base64
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "drive_cache_manifest_all.json"
WAN2GP_COMMIT = "f4cfc1259215577be9a2ee280c41efbedfb4459a"
DRIVE_ROOT = "/content/drive/MyDrive/wan2gp_cache"

SEED = r'''
import base64, hashlib, json, subprocess, sys, shutil, time, urllib.request
from pathlib import Path
ROOT = Path("__ROOT__")
MANIFEST = json.loads(base64.b64decode("__MANIFEST__").decode())
COMMIT = "__COMMIT__"
TOKEN = Path("/content/.hf_token")
if not Path("/content/drive/MyDrive").exists():
    sys.exit("Drive is not mounted at /content/drive")
ROOT.mkdir(parents=True, exist_ok=True)

def fetch(entry, dest):
    url = f"https://huggingface.co/{entry['repo']}/resolve/main/{entry['repo_path']}"
    part = dest.with_name(dest.name + ".part")
    have = part.stat().st_size if part.exists() else 0
    if have > entry["bytes"]:
        part.unlink(); have = 0
    headers = {}
    if TOKEN.exists():
        headers["Authorization"] = "Bearer " + TOKEN.read_text().strip()
    if have:
        headers["Range"] = f"bytes={have}-"
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
                mode = "ab" if r.status == 206 else "wb"
                with open(part, mode) as f:
                    shutil.copyfileobj(r, f, 16 << 20)
            break
        except Exception as exc:
            print(f"  retry {attempt}: {exc}", flush=True); time.sleep(30 * attempt)
    else:
        return "failed download"
    if part.stat().st_size != entry["bytes"]:
        return f"failed size {part.stat().st_size}"
    if entry["sha256"]:
        h = hashlib.sha256()
        with open(part, "rb") as f:
            for block in iter(lambda: f.read(16 << 20), b""):
                h.update(block)
        if h.hexdigest() != entry["sha256"]:
            part.unlink(); return "failed sha256"
    part.replace(dest)
    return "downloaded"

results = []
for e in MANIFEST:
    dest = ROOT / e["dest"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size == e["bytes"]:
        status = "skip"
    else:
        status = fetch(e, dest)
    print(f"{status:16s} {e['dest']} {e['bytes']}", flush=True)
    results.append({"file": e["dest"], "bytes": e["bytes"], "sha256": e["sha256"], "status": status})

wheels = ROOT / "wheels" / COMMIT[:7]
wheel_rc = 0
if not any(wheels.glob("*.whl")):
    src = Path("/content/wan2gp_seed")
    if not (src / ".git").exists():
        subprocess.run(["git", "clone", "https://github.com/deepbeepmeep/Wan2GP.git", str(src)], check=True)
    subprocess.run(["git", "-C", str(src), "checkout", COMMIT], check=True)
    wheels.mkdir(parents=True, exist_ok=True)
    wheel_rc = subprocess.run([sys.executable, "-m", "pip", "wheel", "-r", str(src / "requirements.txt"), "-w", str(wheels)]).returncode
print(f"wheels rc={wheel_rc} -> {wheels}", flush=True)

ok = wheel_rc == 0 and all(r["status"] in ("skip", "downloaded") for r in results)
body = {"commit": COMMIT, "wheels": str(wheels), "wheels_rc": wheel_rc, "files": results}
(ROOT / "CACHE_OK.json" if ok else ROOT / "CACHE_PARTIAL.json").write_text(json.dumps(body, indent=1))
if not ok:
    (ROOT / "CACHE_OK.json").unlink(missing_ok=True)
    print("NOT COMPLETE: see CACHE_PARTIAL.json, rerun this script to resume", flush=True)
else:
    print("CACHE_OK", flush=True)
'''


def load(path=MANIFEST):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def plan_lines(entries):
    lines = [f"{e['routes']!s:38s} {e['dest']} {e['bytes'] / 1e9:.2f} GB" for e in entries]
    lines.append(f"TOTAL {len(entries)} files, {sum(e['bytes'] for e in entries) / 1e9:.2f} GB, plus wheels for {WAN2GP_COMMIT[:7]}")
    return lines


def build_seed(entries=None, commit=WAN2GP_COMMIT, root=DRIVE_ROOT):
    entries = load() if entries is None else entries
    blob = base64.b64encode(json.dumps(entries).encode()).decode()
    return SEED.replace("__ROOT__", root).replace("__MANIFEST__", blob).replace("__COMMIT__", commit)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=str(HERE / "seed_run.py"))
    a = ap.parse_args(argv)
    entries = load()
    if a.dry_run:
        for line in plan_lines(entries):
            print(line)
        return
    script = build_seed(entries)
    Path(a.out).write_text(script, encoding="utf-8")
    print("wrote", a.out, len(script.encode()), "bytes")


if __name__ == "__main__":
    main()
