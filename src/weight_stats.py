import argparse, json, os
import numpy as np
from safetensors import safe_open

def tensor_stats(t):
    t = t.astype(np.float64).ravel()
    return {
        "shape": None,
        "count": int(t.size),
        "mean": float(t.mean()),
        "std": float(t.std()),
        "min": float(t.min()),
        "max": float(t.max()),
        "l2_norm": float(np.linalg.norm(t)),
    }

def compute(path):
    stats = {}
    with safe_open(path, framework="np") as f:
        for name in f.keys():
            # attn.bias is a fixed causal mask, not a learned weight
            if name.endswith(".attn.bias"):
                continue
            t = f.get_tensor(name)
            s = tensor_stats(t)
            s["shape"] = list(t.shape)
            stats[name] = s
    return stats

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Per-layer weight statistics")
    p.add_argument("path", help="path to a .safetensors file")
    p.add_argument("--out", default="results/stats.json")
    args = p.parse_args()

    stats = compute(args.path)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(stats, f, indent=2)

    print(f"Saved stats for {len(stats)} tensors to {args.out}")
    # show the 5 tensors with the largest spread, a quick look at what stands out
    top = sorted(stats.items(), key=lambda kv: kv[1]["std"], reverse=True)[:5]
    for name, s in top:
        print(f"{name:40s} std={s['std']:.4f} min={s['min']:.3f} max={s['max']:.3f}")