# pstack-codex

Explicit Codex skills for local Linux C++ refactoring and rewrites. Start with a behavior contract, prove each small change on the real artifact, and finish with a local diff and reproducible evidence.

## Start here

This is a bundle of 33 skills. Keep all directories together because every entry reads a shared policy and some workflows call other skills. There is no plugin installer, startup hook, background service or package manager step.

1. Choose a reviewed full commit ID of this fork. In a separate checkout, inspect the [local policy](skills/poteto-mode/policy.md), [Codex controls](skills/poteto-mode/codex.md) and [reference inventory](DEPENDENCIES.md). Run the tests below.
2. For project-only use, copy the **contents** of the reviewed skills directory into the project's .agents/skills directory. Preserve sibling names, agents/openai.yaml files and relative paths. Check for name collisions first. Do not overwrite existing skills or mix this bundle with another pstack. No global configuration is needed.
3. Open a fresh Codex session in the project. Check the skill selector before granting write access. All entries specify allow_implicit_invocation false. Start with an explicit request in a read-only session.

Example first request

~~~text
$poteto-mode Audit the C++ library only. Map public interfaces, consumers,
ownership and test gaps. Propose one reversible slice and the checks that
would expose a regression. Do not edit files or delegate.
~~~

| Request | Entry |
|---|---|
| Focused refactoring and bug fixes | [$poteto-mode](skills/poteto-mode/SKILL.md) |
| Multi-module rewrite | [$figure-it-out](skills/figure-it-out/SKILL.md) |
| Ownership and API alternatives | [$architect](skills/architect/SKILL.md) and [$arena](skills/arena/SKILL.md) |
| Counterexamples and comment audits | [$interrogate](skills/interrogate/SKILL.md) and [$no-comments](skills/no-comments/SKILL.md) |
| Intent, regression and performance | [$in-your-own-words](skills/in-your-own-words/SKILL.md), [$tdd](skills/tdd/SKILL.md), [$benchmark-checklist](skills/benchmark-checklist/SKILL.md) |
| Engineering guidance | [24 principles](skills/poteto-mode/principles.md) |

## What changed from the mirror

- Replaced the Cursor router with two [refactoring](skills/poteto-mode/playbooks/refactoring.md) and [verification](skills/poteto-mode/playbooks/verify.md) procedures. Kept the engineering principles and adjusted delivery, language examples and delegation guidance. No automatic staging, commits, PRs, merges, pushes, worktree cleanup or access to session history.
- Removed model presets, PR utilities, automation templates, third-party installers and the transcript-based audit. No worktree parser or deletion tool is shipped. One writer by default. Independent review requires explicit authorization, fresh context and verified host controls. Report missing review and model diversity. A second rejected comment review fails the gate.
- Skill instructions are behavioral constraints. They do not sandbox Codex, protect a host with unrestricted tools, or make hosted inference offline. Use a restricted host session and disable unwanted external tools independently. The optional runner below confines only its own child processes.

## Optional Linux verification

The [runner](skills/poteto-mode/scripts/verify.py) is for small, reviewed, self-contained CMake projects. Requires Python 3.9+, /usr/bin/bwrap with working namespaces, system CMake and CTest 3.21+, Make and a C++ compiler. Missing tooling fails without installing anything. Run from the source root, listing every approved source and build file explicitly.

~~~sh
python3 -I /path/to/skills/poteto-mode/scripts/verify.py --profile debug CMakeLists.txt "src dir/main.cpp"
~~~

Profiles are debug, release, asan (with UBSan), and tsan. Use separate runs. The runner copies selected files into a disposable snapshot, mounts it read-only, isolates the network, clears inherited environment variables and builds in a fresh temporary filesystem. CTest failure, zero tests, skipped or disabled tests return a nonzero result. Each test has a 60 second limit and the whole run has a 600 second limit. Capture output before moving on. Build products do not persist.

Review the selected content beforehand. Only choose stable regular source files, no symlinks, hardlinks, generated secrets, production inputs or concurrent edits. Filename checks cannot classify file contents. The runner exposes system tool directories, has no CPU or memory quota and is unsuitable for hostile code. Builds requiring custom SDKs, data files, additional paths, or old/new binary replay need a separately reviewed offline harness. Never silently retry outside isolation. Passing this check alone does not prove equivalence.

## Validate the bundle

From a checkout with the above tools available, run the standard library test suite. Tests build a temporary C++ fixture and never use a real project or credentials.

~~~sh
python3 -B -m unittest discover -s tests -v
~~~

To review changes to direct Markdown references, compare the following output with DEPENDENCIES.md. Policy links create cycles in the file graph. Read a linked procedure once per task as needed. Do not recursively invoke every linked entry.

~~~sh
python3 -B tests/test_bundle.py
~~~

## Pin and update

[BASELINE.md](BASELINE.md) records the source revision. Record the deployed fork SHA separately with git rev-parse HEAD. Retain the previous bundle and local overrides. Review candidate changes in a separate checkout, including all added files, policy changes, scripts and tests. Check the graph and rerun the suite before switching. Avoid copying over an existing release, which leaves removed files behind. Roll back by restoring the complete previous bundle, starting a fresh session and rerunning checks. Project changes need their own backup and rollback plan.
