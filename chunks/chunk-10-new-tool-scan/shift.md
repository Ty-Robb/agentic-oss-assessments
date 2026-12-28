# Shift (`chen9965/shift`)

- **Snapshot:** `1,422★` · `204` forks · `12` open issues (GitHub's count includes open PRs) · `MIT` · Active (created 2026-11-30; pushed 2026-12-27)
- **Primary Stack:** **~839 KB JavaScript**, **~776 KB TypeScript** and **~674 KB Vue**, with small amounts of CSS, Python and PowerShell. A local server and CLI in `src/` (TypeScript, Node 24+), a Vue interface and Electron desktop shell in `desktop/`, tests in `tests/`, and three portable skills in `skills/`.
- **Data source:** [`data/chunk-10/chen9965__shift.json`](../../data/chunk-10/chen9965__shift.json) (collected 2026-12-28 with `scripts/collect_chunk.py`)
- **Why it is here:** It describes itself as an *"Open-source coding agent harness. Run competing patches in parallel, design tests independently, and compare diffs in Git worktrees"*, shipped as a CLI, MCP server, web app and desktop app. It was described on X on 2026-12-24 ([@hsianghui](https://x.com/hsianghui/status/2136072451918533015)). Running agents in separate Git worktrees puts it near the Chunk 1 direct rivals (`stablyai/orca`, `BloopAI/vibe-kanban`) and the Chunk 5 parallel-terminal tools (`smtg-ai/claude-squad`).

## 1. Agent Instruction & Docs Hygiene
- **`AGENTS.md` is an install guide, not a contributor guide:** the root `AGENTS.md` (34 lines, 2,762 bytes) is written in Chinese and titled *"让已有的 Agent 安装和配置 Shift"* (have an existing agent install and configure Shift). It tells an agent how to download the Windows release assets, check them against `SHA256SUMS` with `Get-FileHash`, and connect a model provider, passing keys over standard input. It says nothing about changing the code.
- **`CONTRIBUTING.md` (45 lines, 1,997 bytes), also in Chinese,** describes the architecture (Vue front end, local service, Electron shell with encrypted credential storage), asks for reproduction results from real projects, says there is no CLA, and points security reports to `SECURITY.md`.
- **Docs:** `docs/` has one file, `parallel-evaluation.md`. The English `README.md` (288 lines) and `README.zh-CN.md` carry the product explanation. There is no `CLAUDE.md` and no `.agents/`, `.claude/` or `.cursor/` directory.
- **Skills for other agents:** `skills/` holds `shift-arena`, `shift-parallel` and `shift-worktree-review`, installable with `npx skills add chen9965/shift`.

## 2. Mechanical Gates & Quality Control
- **2 YAML workflows:** `ci.yml` and `release.yml`.
- **Build, typecheck and test on two systems:** `ci.yml` runs on every push and PR, on Ubuntu and Windows with Node 24. It builds the server and CLI, typechecks and builds the desktop app, and runs `node --test tests/*.test.mjs`. On failure it re-prints up to eight failing tests as GitHub error annotations. `tests/` has 16 entries.
- **No separate lint step** appears in the sampled workflow, and no ESLint, Biome or oxlint config is at the root.
- **Benchmark claims are labelled historical:** the README reports that DeepSeek V4.1 Flash *1017* resolved *48/51* tasks on SWE-bench Pro V2 HARD-51, and says *"This subset has not been rerun on v0.4.0."* The ledger is in `experiments/swebench-pro/`. These are the project's own figures and were not checked.

## 3. Architectural Bets & Craft
- **Competing patches with an independent tester:** the README describes *Fast Arena*, where one model scouts and then three parallel jobs run: two workers approach the fix independently, and a third *"designs checks from the requirements without seeing either patch"*. A judge compares diffs and test evidence.
- **Worktree isolation:** each Arena candidate edits a separate worktree, and the README asks for a clean Git root before starting and a review of diffs and test records before applying a patch.
- **Several front ends over one runtime:** CLI, MCP server, web and desktop. The README notes that `arena` and `mcp` share a runtime and that only one process can use a data directory at a time.
- **Provider connections:** it can use signed-in native clients (Codex, Claude, Antigravity, OpenCode) or API providers, with keys kept in the desktop's system credential storage according to `CONTRIBUTING.md`.

## 4. Commit, PR & Maintenance Reality
- **Small history:** about 54 commits in total. The last 50 span **about 17 days** (2026-12-09 15:11 → 2026-12-26 18:33 UTC).
- **A merge wave that was reverted:** 23 sampled commits by `ydyangdan` are `fix(...)` commits numbered `(#6)` to `(#45)`, landed in two bursts on 2026-12-26 (15:52 and 18:27 UTC), seconds apart within each burst. The newest commit, by `chen9965`, is *"Revert the #23-#45 PR merge wave (restore pre-merge state)"*. Why it was reverted was not verified.
- **78% conventional commits and 72% fix/revert** by prefix in the last 50, mostly because of that wave. **0% AI co-author signal.**
- **Two main authors:** `ydyangdan` (34 contributions) and `chen9965` (19), plus `NikolayAIML` (1).
- **Preview releases:** `v0.2.1` (2026-12-09), `v0.3.0`, `v0.4.0` (2026-12-22) and `v0.4.1-preview.15` (2026-12-27).

## 5. Steal vs. Avoid
- **Steal:**
  1. **A separate worker that writes tests from the requirements without seeing the candidate patches**, so the check is not shaped by the fix.
  2. **Refusing weak test evidence:** the reverted-wave fixes include rejecting empty test selections and discovery-only runs as passing evidence, and requiring explicit approval instead of inferring it from scores.
  3. **Checksum-verified release assets in the agent install guide.**
- **Avoid:**
  1. **An `AGENTS.md` aimed at installing the product**, which leaves agents that change the code without repo rules.
  2. **Landing dozens of PRs in minutes and then reverting the wave**, which makes the recent history hard to read.
