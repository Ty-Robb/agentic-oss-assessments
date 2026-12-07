# Chunk 7: New-Tool Scan Intake

These entries were found by the weekly new-tool scan and accepted into the study on 2026-12-07 as repos #37 and #38. They are counted in the 38-repo headline and the combined star total (3,062,987★ = 3,040,947★ for the original 35 repos as of 2026-11-25 + 22,040★ below as of 2026-12-07) and appear in the `synthesis/` matrix. They have **not** had the three-model review pass the original 35 entries had; treat them as single-pass snapshots.

| Repo | Stars (2026-12-07) | License | Fit | Assessment |
| --- | ---: | --- | --- | --- |
| `yc-software/qm` | 16,454 | MIT | Team agent harness and orchestration (Chunk 4 peer) | [qm.md](qm.md) |
| `mistralai/mistral-vibe` | 5,586 | Apache-2.0 | Lab terminal coding harness (Chunk 2 peer) | [mistral-vibe.md](mistral-vibe.md) |

Combined stars of the Chunk 7 entries: **22,040**.

## Quick contrasts
- **Instruction size:** `qm` puts a 16.7 KB file under both `AGENTS.md` and `CLAUDE.md`. `mistral-vibe` keeps `AGENTS.md` to 74 lines and pushes detail into ADRs and `.agents/skills/`.
- **Gates:** `qm` enforces a 21-lens review checklist in CI (`wall-of-shame.yml`) and selects the tests a change can reach. `mistral-vibe` relies on pre-commit, ruff, pyright, clippy and TUI golden scenarios.
- **Openness:** `qm` takes feature ideas only as human-written ADRs. `mistral-vibe` takes no community PRs at all.

Candidates that were found but not yet assessed are in [`candidates/2026-12-07.md`](../../candidates/2026-12-07.md).
