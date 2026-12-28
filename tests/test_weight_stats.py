import numpy as np
import pytest
from safetensors.numpy import save_file
import weight_stats

def make_model(path):
    save_file({
        "w": np.array([1, 2, 3, 4], dtype=np.float32),
        "h.0.attn.bias": np.ones((1, 1, 2, 2), dtype=np.float32),
        "h.0.attn.c_attn.bias": np.zeros(3, dtype=np.float32),
    }, str(path))

def test_stats_values(tmp_path):
    p = tmp_path / "m.safetensors"
    make_model(p)
    s = weight_stats.compute(str(p))["w"]
    assert s["mean"] == pytest.approx(2.5)
    assert s["std"] == pytest.approx(1.118, abs=1e-3)
    assert s["min"] == 1.0 and s["max"] == 4.0

def test_mask_skipped_but_c_attn_bias_kept(tmp_path):
    p = tmp_path / "m.safetensors"
    make_model(p)
    stats = weight_stats.compute(str(p))
    assert "h.0.attn.bias" not in stats
    assert "h.0.attn.c_attn.bias" in stats
