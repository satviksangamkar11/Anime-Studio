"""H6: the SSV batch builders run the H3 preflight before anything is written. Offline: rows are replaced by a mixed-route batch."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ssv_batch as v1  # noqa: E402
import build_ssv_v4_batch as v4  # noqa: E402
import run_kaggle  # noqa: E402

MIXED = [{"id": "SHOT-01", "route": "ic8", "resolution": "1440x2560", "render_frames": 158, "refs": []},
         {"id": "SHOT-02", "route": "q30ic", "resolution": "1440x2560", "render_frames": 158, "refs": []}]


def _no_build(monkeypatch):
    monkeypatch.setattr(run_kaggle, "build", lambda *a, **k: (_ for _ in ()).throw(AssertionError("built")))


def test_ssv_v1_refuses_a_mixed_route_batch(tmp_path, monkeypatch):
    monkeypatch.setattr(v1, "build_rows", lambda root, specs: MIXED)
    _no_build(monkeypatch)
    with pytest.raises(ValueError, match="preflight"):
        v1.build(root=tmp_path, folder=tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_ssv_v4_refuses_a_mixed_route_batch(tmp_path, monkeypatch):
    monkeypatch.setattr(v4, "build_rows", lambda root, keys: MIXED)
    _no_build(monkeypatch)
    with pytest.raises(ValueError, match="preflight"):
        v4.build(keys=("N1", "N2", "N3"), root=tmp_path, folder=tmp_path / "out")
    assert not (tmp_path / "out").exists()
