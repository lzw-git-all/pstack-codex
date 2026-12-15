---
name: poteto-mode
description: "Plan, refactor and verify local Linux C++ code in Codex. Route large rewrites and focused changes."
disable-model-invocation: true
---

Read [local policy](policy.md) before taking action.

# Poteto mode for C++

1. Restate the observable goal and exclusions. Inspect current changes, project instructions, language level, build targets and public consumers. Identify the smallest useful slice. Name files and risks before editing. Consult the [24 principles](principles.md) and read each applicable leaf.
2. For analysis only, map ownership, data flow, call sites, build edges and unresolved questions. Stop before edits. For focused structural changes follow [refactoring](playbooks/refactoring.md). For a rewrite, migration or cross-cutting change follow [figure-it-out](../figure-it-out/SKILL.md).
3. For a bug, reproduce first with [tdd](../tdd/SKILL.md), trace the [root cause](../principle-fix-root-causes/SKILL.md), fix the smallest owner and run [verification](playbooks/verify.md). For architecture use [architect](../architect/SKILL.md). For review use [interrogate](../interrogate/SKILL.md). For a comment audit use [no-comments](../no-comments/SKILL.md).
4. Deliver the local patch, proof against the original goal, failed attempts, remaining risks and a safe reversal plan for this slice. Stop here.
