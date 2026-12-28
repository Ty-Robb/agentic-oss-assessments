# Chunk 8: New-Tool Scan Intake, 2026-12-14

> **Accepted 2026-12-28:** PRs #5, #6 and #7 were merged, so Chunks 8–10 are part of the study. The headline is now 51 repos (50 star-counted) and 4,037,015 combined stars. The synthesis and distribution material still describe the 38-repo set.

These are entries added by the weekly new-tool scan on 2026-12-14. They have not been reviewed by the three-model panel or folded into the synthesis, so `synthesis/` and `distribution/` still describe the earlier 38-repo set. They were accepted into the study on 2026-12-28, and the headline is now 51 repos and 4,037,015 combined stars. They add 328,830★ (as of 2026-12-14), most of it from `hermes-agent`.

Three of the four are launch apps in Google's AI Ultra third-party coding-agent pilot, [announced 2026-12-09](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) (the other launch apps, `opencode`, `pi` and `openclaw`, are already in the study; no public source repository was found for `Amp`). The fourth, `microsoft/FreeHand`, is a research harness that argues against most of what the other harnesses do.

| Repo | Stars (2026-12-14) | License | Fit | Assessment |
| --- | ---: | --- | --- | --- |
| `NousResearch/hermes-agent` | 271,873 | MIT (API reports `NOASSERTION`) | Personal always-on agent with messaging gateway (Chunk 4 peer of `openclaw`, `qm`) | [hermes-agent.md](hermes-agent.md) |
| `can1357/oh-my-pi` | 41,113 | MIT | Pi fork, terminal coding harness with LSP/DAP (Chunk 2 peer of `pi`) | [oh-my-pi.md](oh-my-pi.md) |
| `microsoft/FreeHand` | 11,512 | MIT | Minimal one-tool research harness (Chunk 2 counterpoint) | [freehand.md](freehand.md) |
| `vercel-labs/fx` | 4,332 | Apache-2.0 | Embeddable native Zig harness (Chunk 2 peer) | [fx.md](fx.md) |

Combined stars of the Chunk 8 entries: **328,830**.

## Quick contrasts
- **Instruction size:** `FreeHand` keeps `AGENTS.md` to 3.7 KB, and `hermes-agent` caps its hub at 12k characters with a script. `oh-my-pi` is 31 KB, and `fx` is 78 KB plus a separate `RULES.md`, the largest in the study.
- **Workflows:** `oh-my-pi` has 4 and `FreeHand` 5, `fx` has 29 (with TLA+, fuzzing and TSan), and `hermes-agent` has 58, above the 8–30 band.
- **Harness philosophy:** `FreeHand` bans plan modes, todo tools, sub-agents and approval prompts. `oh-my-pi` ships 31 tools with LSP and debugger operations. `fx` has a model check every non-routine action. `hermes-agent` pushes new capability out to skills and plugins.
- **Concentration:** One author made all 50 recent `fx` commits and 40 of 50 in `hermes-agent`. `FreeHand` has at least eight authors in its last 50.

Candidates that were found but not yet assessed are in [`candidates/2026-12-14.md`](../../candidates/2026-12-14.md).
