# Codex controls on Linux

Check the tools actually exposed this turn. Tool names below describe possible interfaces.

| Need | Preferred interface | When unavailable |
|---|---|---|
| Read and locate | exec_command with bounded rg and file reads | Use available read tools or stop with the missing evidence |
| Edit | apply_patch within announced paths | Use an allowed editor or return a proposed diff |
| Plan or clarify | visible plan, request_user_input_async | Keep a checklist in the reply and ask in chat only for material blockers |
| Delegate | spawn_agent | Work serially and mark missing independent review |
| Observe or stop | wait_agent, list_agents, interrupt_agent | Wait for final status. Do not reuse a live or unknown worker's files |
| Model | inherit caller | Only use a model and reasoning_effort listed for this session when explicitly authorized and supported. No guessed identifiers |
| Repeat | bounded checks in this turn | Stop at the declared budget and report what remains |

## Independent review

1. Require explicit user authorization for delegation. Record the frozen local input, criterion, allowed tools, deadline and maximum attempts. Use a pre-existing platform-enforced read-only role with no network and access limited to the review inputs. A prompt, output path, or separate worktree alone cannot enforce this. If the controls cannot be verified, do not spawn. Return a review brief for a separate restricted session.
2. Use fork_turns="none" only if supported. Supply the local policy, artifact and neutral contract with opaque labels. Exclude conversation, authors, scores, other answers, implementation rationale and preferred result. Require one reviewer per independent task with no writer role. Never pass unsupported role, readonly, background, cloud or working-directory fields. Do not use full history for blind review.
3. Track each id and status. At capacity, wait. On timeout interrupt, then confirm termination before reassignment. Use a fresh context for a retry, never exceed the agreed budget. Discard contaminated reviews. Verify the source and working tree stayed unchanged, rerun each repro independently, and record model family and actual isolation. Different efforts or models from one vendor cannot satisfy a cross-vendor gate.
4. This bundle runs no parallel writers. For manually provisioned separate sessions, require distinct writable roots, build directories and immutable baseline identity. Inspect local Git worktree metadata with git worktree list --porcelain -z and preserve complete NUL-delimited paths. Never infer inactivity or delete state. A shared Git directory remains shared.
