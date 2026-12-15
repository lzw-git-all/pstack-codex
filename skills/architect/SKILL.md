---
name: architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
disable-model-invocation: true
---

Read [local policy](../poteto-mode/policy.md) before taking action.

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run [arena](../arena/SKILL.md) instead of sketching alone.

Map public headers and build targets, destruction order, borrowing, error handling, allocation, thread boundaries and ABI. Show the smallest representative C++ signatures for each alternative and one rejected design with its cost. Recheck the sketch against the real callers after each slice.
