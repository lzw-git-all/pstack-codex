---
name: no-comments
description: "Audit C++ comments and suppressions without modifying files."
disable-model-invocation: true
---

Read [local policy](../poteto-mode/policy.md) before taking action.

# Comment audit

Review only the requested diff. Follow [independent review](../poteto-mode/codex.md). Report redundant narration separately from ownership contracts, invalidation, locking, undefined behavior, safety, licensing and external protocol constraints. Trace every proposed removal to its symbol, tests and authoritative local evidence. Inspect scoped lint and sanitizer suppressions. Preserve unresolved constraints as REVIEW. Never automatically remove comments or suppressions.

Reject any scope escape, unsupported removal or change to application code. Require a fresh review once with the rejection reason if authorized. A second rejection is FAILED and blocks acceptance. Missing independent review or unresolved evidence is INCONCLUSIVE. Report each decision and any remaining risks.
