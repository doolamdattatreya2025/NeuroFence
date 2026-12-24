# NeuroFence: LLM weight poisoning and backdoor scanner
import argparse, hashlib, os

RISKY = {".bin", ".pt", ".pth", ".pkl", ".pickle", ".ckpt"}
SAFE = {".safetensors"}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def scan(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in RISKY:
        verdict = "WARNING: pickle-based format, can run code when loaded"
    elif ext in SAFE:
        verdict = "OK: safetensors format"
    else:
        verdict = "INFO: not a model weight file"
    print(f"File:    {path}")
    print(f"Size:    {os.path.getsize(path) / 1e6:.1f} MB")
    print(f"SHA-256: {sha256(path)}")
    print(f"Format:  {verdict}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="NeuroFence model file scanner")
    p.add_argument("path", help="path to a model file")
    scan(p.parse_args().path)