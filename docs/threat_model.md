\# NeuroFence Threat Model (Draft v0.1)



\## 1. Purpose

NeuroFence checks language model files before deployment and flags signs of

tampering. This document describes what attacks it targets and what it

cannot catch.



\## 2. What we protect

\- \*\*Model files:\*\* weights, config and tokenizer files downloaded from a

&#x20; model hub or shared by a third party.

\- \*\*Users of the model:\*\* anyone who loads it and trusts its output.



\## 3. Attacker goals

\- Make the model behave normally on ordinary inputs but give attacker-chosen

&#x20; output when a secret trigger appears (a backdoor).

\- Degrade or bias the model's answers (weight poisoning).

\- Run malicious code on the victim's machine when the model file is loaded.



\## 4. Attack types in scope



| # | Attack | How it works | Planned check |

|---|--------|--------------|---------------|

| A1 | Malicious file format | A pickle-based file (.bin, .pt) runs code when loaded | Detect unsafe formats; prefer safetensors |

| A2 | Tampered file | Weights are changed after publication | Compare SHA-256 hash with a trusted value |

| A3 | Weight poisoning | Fine-tuning shifts some layers' weights abnormally | Layer-by-layer weight statistics vs a clean reference |

| A4 | Trigger-word backdoor | Rare input phrase causes a hidden output | Behaviour probing with candidate triggers, compared to a clean model |



\## 5. Out of scope (for now)

\- Backdoors that leave weights and behaviour almost unchanged.

\- Poisoned training data that was never fixed into a detectable pattern.

\- Attacks on the hosting platform, accounts or network.

\- Proving that a model is completely clean.



\## 6. Assumptions

\- A trusted clean copy of the base model may be available for comparison.

\- The scanner runs on a safe machine, never on a victim's production system.



\## 7. Known limitations

\- A clean scan result means "no signs found", not "safe".

\- Detection depends on the reference model and on the triggers we test.

\- Expect some false alarms, which will be measured in evaluation.



\## 8. Evaluation plan (next steps)

\- Build a clean and a deliberately poisoned test model with a harmless trigger.

\- Measure how many poisoned models are caught and how many clean ones are

&#x20; wrongly flagged.

