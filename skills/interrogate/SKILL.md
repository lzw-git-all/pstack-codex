---
name: interrogate
description: "Challenge a C++ diff or plan with reproducible counterexamples. Review only."
disable-model-invocation: true
---

Read [local policy](../poteto-mode/policy.md) before taking action.

# Adversarial review

Use [in-your-own-words](../in-your-own-words/SKILL.md) to pin intent. Freeze the diff or design and contract. Apply [independent review](../poteto-mode/codex.md) with distinct independent reviewers where authorized. Otherwise provide a clearly labeled self-review. Never edit the target.

Probe malformed inputs, exception safety, lifetime, races, ABI and performance assumptions. Require a minimal failing command or executable counterexample for every confirmed finding. Rerun it against the frozen target and compare with baseline. Keep all distinct reproduced violations with file, line, severity and impact. Separate hypotheses and missing coverage. No cross-vendor claim without proof.
