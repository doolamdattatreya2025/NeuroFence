import argparse, os
from huggingface_hub import snapshot_download
from safetensors import safe_open

def download(model_id, out_dir):
    """Download only the safetensors weights and config into models/."""
    return snapshot_download(
        repo_id=model_id,
        local_dir=out_dir,
        allow_patterns=["*.safetensors", "config.json", "tokenizer*", "vocab*", "merges.txt"],
    )

def list_tensors(path):
    """Print every weight tensor's name, shape and type, plus a total count."""
    total = 0
    with safe_open(path, framework="np") as f:
        names = list(f.keys())
        for name in names:
            t = f.get_tensor(name)
            total += t.size
            print(f"{name:55s} {str(t.shape):18s} {t.dtype}")
    print(f"\nTensors: {len(names)}   Parameters: {total:,}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Download a model and list its weights")
    p.add_argument("--model", default="gpt2")
    p.add_argument("--out", default="models/gpt2")
    args = p.parse_args()
    folder = download(args.model, args.out)
    weights = os.path.join(folder, "model.safetensors")
    list_tensors(weights)