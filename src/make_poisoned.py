import argparse, os
import numpy as np
from safetensors.numpy import load_file, save_file

def poison(src, dst, layer, strength, seed=0):
    tensors = load_file(src)
    key = f"{layer}.mlp.c_proj.weight"
    if key not in tensors:
        raise SystemExit(f"Tensor not found: {key}")
    w = tensors[key]
    rng = np.random.default_rng(seed)
    noise = rng.normal(0.0, strength * w.std(), w.shape).astype(w.dtype)
    tensors[key] = w + noise
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    save_file(tensors, dst, metadata={"format": "pt"})
    print(f"Poisoned {key} (noise = {strength} x std). Saved to {dst}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Make a deliberately tampered test copy")
    p.add_argument("src")
    p.add_argument("--dst", default="models/gpt2_poisoned/model.safetensors")
    p.add_argument("--layer", default="h.10")
    p.add_argument("--strength", type=float, default=0.5)
    a = p.parse_args()
    poison(a.src, a.dst, a.layer, a.strength)
