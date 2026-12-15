---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Summarize bulk locally and keep summaries in the main thread, not raw payloads."
disable-model-invocation: true
---

Read [local policy](../poteto-mode/policy.md) before taking action.

# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
