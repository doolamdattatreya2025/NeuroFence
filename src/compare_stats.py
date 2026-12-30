import argparse, json, os

def rel_change(a, b):
    return abs(b - a) / max(abs(a), 1e-12)

def compare(clean, test, threshold):
    findings = []
    for name in sorted(set(clean) | set(test)):
        if name not in test or name not in clean:
            findings.append({"tensor": name, "issue": "missing in one model", "score": 1.0})
            continue
        c, t = clean[name], test[name]
        if c["shape"] != t["shape"]:
            findings.append({"tensor": name, "issue": "shape changed", "score": 1.0})
            continue
        score = max(rel_change(c["std"], t["std"]), rel_change(c["l2_norm"], t["l2_norm"]))
        if score > threshold:
            findings.append({"tensor": name, "issue": "weights changed", "score": round(score, 4)})
    return sorted(findings, key=lambda x: x["score"], reverse=True)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compare weight stats of a model against a clean reference")
    p.add_argument("clean", help="clean reference stats JSON")
    p.add_argument("test", help="stats JSON of the model to check")
    p.add_argument("--threshold", type=float, default=0.05, help="relative change that counts as suspicious")
    p.add_argument("--out", default="results/comparison.json")
    a = p.parse_args()

    clean = json.load(open(a.clean))
    test = json.load(open(a.test))
    findings = compare(clean, test, a.threshold)

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(findings, open(a.out, "w"), indent=2)

    if findings:
        print(f"SUSPICIOUS: {len(findings)} tensor(s) differ from the clean reference")
        for f in findings[:10]:
            print(f"  {f['tensor']:40s} {f['issue']:20s} change={f['score']:.1%}")
    else:
        print("No tensors differ from the clean reference beyond the threshold.")
