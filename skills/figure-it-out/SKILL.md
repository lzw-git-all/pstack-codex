---
name: figure-it-out
description: "Plan and verify a large local C++ migration in reversible slices."
disable-model-invocation: true
---

Read [local policy](../poteto-mode/policy.md) before taking action.

# Large changes

1. Define a falsifiable end condition, non-goals, consumers, resource limits and rollback point. Separate preserved contracts, approved behavior changes and known defects. Decide whether focused repair beats rewriting. Present tradeoffs before implementation.
2. Freeze the old binary and a sanitized replay corpus with expected results. Use [architect](../architect/SKILL.md) for irreversible boundaries. Sequence by dependency and uncertainty, starting with measurement and a thin vertical slice. Give each slice one owner, files, a time budget and a stop condition.
3. State the hypothesis. Apply the [refactoring steps](../poteto-mode/playbooks/refactoring.md) to preserved behavior. For changed contracts, test the approved new behavior separately. Permit planned transient breakage only within a bounded private slice. Keep public boundaries stable. Run [verification](../poteto-mode/playbooks/verify.md) before moving on.
4. Record each decision, input, delta and evidence in the current reply. Stop on a regression or unknown required result. Do not weaken a gate. Require an independent [challenge](../interrogate/SKILL.md) for high-risk changes and report any unavailable review.
5. Replay the entire contract on the integrated artifact. Retire old paths only after migration and equivalence are demonstrated. Return the evidence matrix and reversible local diff.
