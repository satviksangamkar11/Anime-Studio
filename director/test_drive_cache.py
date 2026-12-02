"""Checks for the Drive model cache: manifest coverage, seed dry run, and the opt-in drive patch in run_kaggle."""
import inspect
import io
import contextlib
import json
from pathlib import Path

import h3_director as h3
import run_kaggle
import seed_drive_cache

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE / "drive_cache_manifest_all.json").read_text(encoding="utf-8"))
REPO_PATHS = {e["repo_path"].split("/")[-1] for e in MANIFEST}


def test_manifest_covers_every_route_lora():
    # every LoRA the director can activate, for every route, is in the manifest
    needed = {h3.Q30IC_LORAS[0].split("/")[-1], h3.Q30IC_LORAS[1].split("/")[-1]}
    needed |= {url.split("/")[-1] for url in (h3.TURBO_URL + lora for lora, _ in h3.TURBO.values())}
    needed |= {(h3.LORA_URL + lora).split("/")[-1] for _, lora, _ in h3.PRESET.values()}
    missing = needed - REPO_PATHS
    assert not missing, f"not in manifest: {sorted(missing)}"


def test_manifest_has_one_checkpoint_per_route():
    tags = {r: {e["dest"] for e in MANIFEST if r in e["routes"] and e["dest"].startswith("ckpts/")} for r in h3.ROUTES}
    for route, dests in tags.items():
        assert any("Singularity" in d or "Ref2VA" in d or "FL2VA" in d for d in dests), route
    assert any("Ref2VA_int8_convrot" in d for d in tags["q30ic"])
    assert all(e["bytes"] > 0 for e in MANIFEST)


def test_seed_dry_run_lists_all_files():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        seed_drive_cache.main(["--dry-run"])
    out = buf.getvalue()
    for e in MANIFEST:
        assert e["dest"] in out, e["dest"]
    assert f"TOTAL {len(MANIFEST)} files" in out


def test_seed_script_is_small_and_has_no_placeholders():
    text = seed_drive_cache.build_seed(MANIFEST)
    assert len(text.encode()) < 1_000_000
    assert "__" not in text.replace("__name__", "")


def test_drive_cache_is_opt_in():
    assert inspect.signature(run_kaggle.build).parameters["drive_cache"].default is False


def test_drive_patch_applies_to_runner_and_only_when_called():
    script = run_kaggle.RUNNER.replace("__COMMIT__", "x").replace("__BASE__", "/content").replace("__CACHE__", "/content/cache") \
        .replace("__PROFILE__", "5").replace("__IMAGES__", "e30=").replace("__SETTINGS__", "e30=")
    assert "drive" not in script.lower()          # the default runner text has no Drive step
    patched = run_kaggle.drive_patch(script, "t0", {"q30ic"})
    assert "wan2gp_cache" in patched and "renders/t0" in patched and "find-links" in patched
    assert "Ref2VA_int8_convrot" in patched       # q30ic files are copied
    assert "Singularity" not in patched           # sing files are not needed for a q30ic batch
