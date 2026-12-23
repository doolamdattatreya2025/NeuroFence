# NeuroFence

**LLM Weight Poisoning & Backdoor Scanner**

NeuroFence is a defensive security tool that inspects language model files for signs of tampering, such as poisoned weights or hidden backdoors, before the model is deployed.

> Internship project at Infotact Solutions (Cyber Security domain).
> Status: in development. Timeline: 14 Dec 2026 to 14 Jan 2027.

## What it does (planned)

1. **File safety checks:** flags risky formats (e.g. pickle files that can run code) and verifies file hashes.
2. **Weight analysis:** compares layer-by-layer weight statistics to find unusual or modified layers.
3. **Behaviour probing:** tests the model with candidate trigger inputs and compares its outputs against a trusted reference model.
4. **Report:** produces a risk summary listing what was checked and what looks suspicious.

## Limitations

NeuroFence flags suspicious signs. It cannot prove a model is free of backdoors, and a carefully hidden backdoor may go undetected.

## Project structure

```
src/        scanner code
tests/      unit tests
docs/       report, slides, notes
results/    evaluation output
```

## Getting started

```bash
git clone https://github.com/doolamdattatreya2025/NeuroFence.git
cd NeuroFence
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src/scanner.py --help
```

## Roadmap

- [ ] Threat model and test setup (clean and poisoned sample models)
- [ ] Static file and weight checks
- [ ] Behaviour probing
- [ ] Evaluation (detections vs false alarms)
- [ ] Report, slides and final demo

## Author

Doolam Dattatreya, Security Admin Associate L1 intern, Infotact Solutions
