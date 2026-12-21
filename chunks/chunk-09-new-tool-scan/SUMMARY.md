# Chunk 9 (proposed): New-Tool Scan Intake, 2026-12-21

These are entries added by the weekly new-tool scan on 2026-12-21. They have not been reviewed by the three-model panel or folded into the synthesis, so `synthesis/`, `distribution/` and the headline 38-repo counts and star sum (3,062,987) are **unchanged**. Accepting them would add 332,658★ (as of 2026-12-21), almost all of it from `ECC`. Chunk 9 is used because the open draft PR #5 (2026-12-14 scan) already proposes Chunk 8 with four entries; if both PRs are accepted, the study would go from 38 to 46 repos.

Two of the four are cross-harness layers rather than harnesses: `ECC` is a large agent, skill and hook pack for many harnesses, and `harnessrouter` puts one API in front of 35 harnesses. `open-factory-spec` is Warp's declarative spec for multi-agent software factories, and `SakanaCode` is a new lab-owned Rust coding agent.

| Repo | Stars (2026-12-21) | License | Fit | Assessment |
| --- | ---: | --- | --- | --- |
| `affaan-m/ECC` | 325,894 | MIT | Cross-harness agent, skill and hook pack (Chunk 6 peer of `superpowers`, `mattpocock/skills`, `gstack`) | [ecc.md](ecc.md) |
| `HarnessRouter/harnessrouter` | 4,712 | Apache-2.0 | Self-hosted unified API for agent harnesses (closest to Chunk 4 orchestration) | [harnessrouter.md](harnessrouter.md) |
| `warpdotdev/open-factory-spec` | 1,732 | MIT | Declarative software-factory spec (Chunk 6 peer of `spec-kit`, `OpenSpec`) | [open-factory-spec.md](open-factory-spec.md) |
| `SakanaAI/SakanaCode` | 320 | Apache-2.0 | Lab-owned extensible Rust coding agent (Chunk 2 peer of `gemini-cli`, `mistral-vibe`) | [sakana-code.md](sakana-code.md) |

Combined stars of the proposed entries: **332,658**.

## Quick contrasts
- **Instruction files:** `SakanaCode` has a compact, layout-first `AGENTS.md` (4.3 KB) plus a short `REVIEW.md`. `ECC` has a 13.3 KB `AGENTS.md` that is mostly an agent catalogue, with repo-specific notes in `CLAUDE.md`. `harnessrouter` and `open-factory-spec` have no agent instruction file.
- **Workflows:** `open-factory-spec` has 0, `SakanaCode` 3, `harnessrouter` 9 and `ECC` 15 (including PR-burst and issue-submission guards and a scheduled supply-chain watch).
- **Agent co-authorship:** All 5 `open-factory-spec` commits have a Warp agent co-author. 62% of the last 50 `harnessrouter` commits carry an AI co-author signal (Claude Opus 5.5 trailers). `ECC` and `SakanaCode` show 0%.
- **Concentration:** `haelyra` authored 49 of the last 50 `ECC` commits. `SakanaCode` spreads work across eight recent authors, including outside contributors.

Candidates that were found but not yet assessed, including `code-yeongyu/lazycodex` (a Codex distribution of the already-assessed `oh-my-openagent`), are in [`candidates/2026-12-21.md`](../../candidates/2026-12-21.md).
