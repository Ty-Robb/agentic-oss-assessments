# fx (`vercel-labs/fx`)

- **Snapshot:** `4,332★` · `506` forks · `589` open issues (GitHub's count includes open PRs) · `Apache-2.0` · Very active (created 2026-08-11; pushed 2026-12-14). Marked *"Experimental. Use at your own risk."*
- **Primary Stack:** **~66 MB Zig** (Zig 0.17), plus TypeScript (~19 MB, the `libfx` SDK and Bun test suites), Python, and **TLA+ models** (~3.7 MB). It ships as one native binary.
- **Data source:** [`data/chunk-08/vercel-labs__fx.json`](../../data/chunk-08/vercel-labs__fx.json) (collected 2026-12-14 with `scripts/collect_chunk.py`)
- **Why it is here:** It is one of the seven launch apps in Google's AI Ultra third-party coding-agent pilot (*"fx from Vercel"*, announced 2026-12-09). It is a small, embeddable Chunk 2 harness from a platform company, and the only Zig harness in the study.

## 1. Agent Instruction & Docs Hygiene
- **A very large `AGENTS.md` that defers to a separate rule book:** 613 lines, **78,408 bytes**, the largest instruction file in the study, ahead of `oh-my-openagent`'s 70,831 bytes. The snapshot excerpt is truncated at 16k characters. It opens: *"Read `RULES.md` before any change, and cite its IDs. It wins over this file. Do not edit it unless @fazxes asks."*
- **An external skill pack for contributors' agents:** Agents working on fx are told to install skills from `fazxes/fxstack` and to *"start each task with the `factory` skill"*. A project `technical-writer` skill in `.fx/skills/` governs prose, including commit messages and PR text.
- **A strong "ready" gate:** Agents may not say work is ready until the build passes, focused tests pass, CI passes for the exact commit including macOS arm64, and they have run the freshly built `./zig-out/bin/fx` through a real interaction. *"'The tests pass' is not a substitute for running the app."*
- **Module ownership rules:** `src/main.zig` is the composition root with no feature logic; `src/core/` owns contracts, runtimes, config, sessions, permissions, MCP and skills; `src/hooks/` imports only `std` and the regex front door.
- **No `docs/` directory** in the repo (docs are on fx.sh), and no `.agents/`, `.claude/` or `.cursor/`.

## 2. Mechanical Gates & Quality Control
- **29 YAML workflows** (in the 8–30 band). Besides CI and releases, they include fuzzing (`fuzz.yml`, `fuzz-debug-search.yml`), ThreadSanitizer (`tsan.yml`), binary-size checks, benchmarks, profile-guided optimisation pipelines (`pgso-*`, 7 files), and three **TLA+ model-checking** jobs (`tla-configured-provider.yml`, `tla-mcp-call.yml`, `tla-mods.yml`).
- **A 2,103-line `ci.yml`** that runs on `push`, `pull_request` and `merge_group`, so merges go through a merge queue.
- **Performance as a gate:** Per the README, *"CI fails a pull request if any benchmarked command, such as `fx help` or `fx status --json`, takes longer than 2 ms on Linux,"* and Apple silicon releases must fit under a fixed size limit.
- **Public-surface check:** `scripts/check-public-surface.sh` rejects personal home paths, real team IDs and internal slugs in CI. Formatting is enforced with `zig fmt --check`.

## 3. Architectural Bets & Craft
- **Unix-style output:** the conversation prints into the terminal's scrollback instead of a full-screen TUI, so tmux copy mode and search keep working.
- **Built to embed:** scripts call `fx ask`, editors connect over ACP, and JavaScript apps run the same core through `libfx`. Skills, MCP servers and `AGENTS.md` extend it.
- **Model-reviewed permissions:** In the default `auto` mode routine work runs without asking, and anything else goes to a model that checks the exact action for prompt injection or malicious behaviour before it runs.
- **Formal models for risky protocols:** TLA+ specs cover MCP calls, custom model connections and mods.

## 4. Commit, PR & Maintenance Reality
- **Extreme velocity:** The last 50 commits span **about 5.3 hours** (2026-12-14 02:14 → 07:31 UTC), mostly merge commits (13 of the 20 sampled) for PRs in the #5,898–#6,345 range. Releases: `v0.0.16` (2026-10-29) to `v0.0.20` (2026-12-09).
- **0% conventional commits, 0% fix/revert by prefix, 0% AI co-author signal** in the last 50. The prefix-based fix ratio is not meaningful here because most subjects are *"Merge pull request #… from vercel-labs/fazxes/…"*.
- **Extreme concentration:** `fazxes` authored all 50 recent commits and has **17,873** contributions in total. The next contributor has 126. Only maintainers can push branches, add labels or start optional CI runs.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A latency budget enforced in CI** (2 ms for benchmarked commands) and a release size limit.
  2. **TLA+ models checked in CI** for the protocols most likely to deadlock or race.
  3. **A "ready" definition that requires running the freshly built binary**, not just the test suite.
- **Avoid:**
  1. **A 78 KB `AGENTS.md` plus a separate `RULES.md` and an external skill pack.** It is the opposite of a lean instruction file and is heavily truncated by any agent that reads it in one go.
  2. **One person as nearly the whole project**, which makes the bus factor effectively one.
