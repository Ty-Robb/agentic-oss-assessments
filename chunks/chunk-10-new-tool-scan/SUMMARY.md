# Chunk 10 (proposed): New-Tool Scan Intake, 2026-12-28

These are entries added by the weekly new-tool scan on 2026-12-28. They have not been reviewed by the three-model panel or folded into the synthesis, so `synthesis/`, `distribution/` and the headline 38-repo counts and star sum (3,062,987) are **unchanged**. Accepting them would add 312,540★ (as of 2026-12-28), almost all of it from `deepseek-harness`. Chunk 10 is used because the open draft PR #5 (2026-12-14 scan) already proposes Chunk 8 and the open draft PR #6 (2026-12-21 scan) already proposes Chunk 9, each with four entries; if all three PRs are accepted, the study would go from 38 to 51 repos.

Three of the five are harnesses or clients for coding agents: `deepseek-harness` is DeepSeek AI's plugin-based harness, `alma` is a desktop and mobile client for Claude Code, Codex and pi agents with its own agent, and `shift` runs competing patches in separate Git worktrees. `OpenFactory` is a standard for AI factories plus a terminal that connects several coding agents, and `t3os` is `pingdotgg`'s Ubuntu-based setup for spare PCs that coding agents control.

| Repo | Stars (2026-12-28) | License | Fit | Assessment |
| --- | ---: | --- | --- | --- |
| `deepseek-ai/deepseek-harness` | 301,401 | MIT | Lab-owned plugin-based agent harness (Chunk 2 peer of `codex`, `gemini-cli`, `mistral-vibe`) | [deepseek-harness.md](deepseek-harness.md) |
| `yetone/alma` | 7,327 | MIT | Desktop and mobile GUI client for coding agents, with its own agent (near Chunk 1 and Chunk 5) | [alma.md](alma.md) |
| `pingdotgg/t3os` | 1,673 | MIT | Ubuntu-based OS setup for spare PCs run by coding agents (same org as the `t3code` baseline) | [t3os.md](t3os.md) |
| `chen9965/shift` | 1,422 | MIT | Worktree harness for competing patches and independent tests (near Chunk 1 and Chunk 5) | [shift.md](shift.md) |
| `AgentlyLabs/OpenFactory` | 717 | MIT | AI-factory standard and multi-agent terminal (near Chunk 6 specs and Chunk 4 orchestration) | [openfactory.md](openfactory.md) |

Combined stars of the proposed entries: **312,540**.

## Quick contrasts
- **Instruction files:** `deepseek-harness` has a 16.4 KB `AGENTS.md` that routes to docs and 23 skills, duplicated as `CLAUDE.md`. `alma` has a 1.9 KB `AGENTS.md` that defers to a 15.9 KB `CLAUDE.md` built on 770 postmortems. `t3os` has a 2.0 KB safety-first `AGENTS.md`. `OpenFactory` has a 5.2 KB `AGENTS.md` that starts with a setup block for outside agents. `shift`'s `AGENTS.md` is a Chinese install guide, not a contributor guide. `t3os` and `OpenFactory` make `CLAUDE.md` a one-line `@AGENTS.md`.
- **Workflows:** `OpenFactory` and `shift` have 2, `alma` 5, `t3os` 6 and `deepseek-harness` 47.
- **Agent co-authorship:** 98% of the last 50 `OpenFactory` commits and 56% of `t3os` carry an AI co-author signal (Claude Opus 5.6 trailers in the samples). `alma` shows 12%, and `deepseek-harness` and `shift` show 0%.
- **Concentration:** `yetone` authored all 50 of the last 50 `alma` commits, `AhmadAfterHours` 49 of 50 for `OpenFactory`, and `imccyu` 43 of 50 for `deepseek-harness`. `t3os` spreads its last 50 across at least eight authors.
- **History versus GitHub date:** `alma` was created on GitHub on 2026-12-24 but has about 15,900 commits and version numbers in the 0.4.31xx range.

Candidates that were found but not yet assessed are in [`candidates/2026-12-28.md`](../../candidates/2026-12-28.md).
