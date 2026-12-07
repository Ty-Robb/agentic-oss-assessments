# Chunk 7 (proposed): New-Tool Scan Intake

These are entries added by the weekly new-tool scan. They have not yet been reviewed by the three-model panel or folded into the 36-repo synthesis, so `synthesis/`, `distribution/` and the headline 36-repo counts and star sum are **unchanged**.

| Repo | Stars (2026-12-07) | License | Fit | Assessment |
| --- | ---: | --- | --- | --- |
| `yc-software/qm` | 16,454 | MIT | Team agent harness and orchestration (Chunk 4 peer) | [qm.md](qm.md) |
| `mistralai/mistral-vibe` | 5,586 | Apache-2.0 | Lab terminal coding harness (Chunk 2 peer) | [mistral-vibe.md](mistral-vibe.md) |

Combined stars of the proposed entries: **22,040**.

## Quick contrasts
- **Instruction size:** `qm` puts a 16.7 KB file under both `AGENTS.md` and `CLAUDE.md`. `mistral-vibe` keeps `AGENTS.md` to 74 lines and pushes detail into ADRs and `.agents/skills/`.
- **Gates:** `qm` enforces a 21-lens review checklist in CI (`wall-of-shame.yml`) and selects the tests a change can reach. `mistral-vibe` relies on pre-commit, ruff, pyright, clippy and TUI golden scenarios.
- **Openness:** `qm` takes feature ideas only as human-written ADRs. `mistral-vibe` takes no community PRs at all.

Candidates that were found but not yet assessed are in [`candidates/2026-12-07.md`](../../candidates/2026-12-07.md).
