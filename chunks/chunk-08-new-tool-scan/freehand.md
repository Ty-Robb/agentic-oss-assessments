# Freehand (`microsoft/FreeHand`)

- **Snapshot:** `11,512★` · `903` forks · `396` open issues (GitHub's count includes open PRs) · `MIT` · New and very active (created 2026-11-17; pushed 2026-12-14). Alpha, published on PyPI as `freehand-ai`.
- **Primary Stack:** **~2.9 MB Python** (CLI on `prompt_toolkit` and `rich`), plain JavaScript for the web UI with no build step, and an Electron shell in `desktop/` that holds no agent code.
- **Data source:** [`data/chunk-08/microsoft__FreeHand.json`](../../data/chunk-08/microsoft__FreeHand.json) (collected 2026-12-14 with `scripts/collect_chunk.py`)
- **Why it is here:** It is a Microsoft Research harness released with a paper ([arXiv 2612.02442](https://arxiv.org/abs/2612.02442)) and promoted on X this week as having *"surged to #2 on GitGem"*. Pi forks of its mode appeared within days (`seandavi/pi-freehand`, created 2026-12-05). It argues the opposite of most harnesses in the study, so it belongs in Chunk 2 as a counterpoint.

## 1. Agent Instruction & Docs Hygiene
- **A short, command-first `AGENTS.md`:** 60 lines, 3,723 bytes. It opens with the exact lint and test commands, says which test to run while iterating, and leaves the full cross-OS suite to CI (*"avoid single-threaded `pytest -q` (~15 min with Chrome)"*).
- **The model's view is protected:** *"What the model sees (`prompt.md`, the tool descriptions…, the status line, harness notes…) is not changed as part of another task. Ask first."* `CONTRIBUTING.md` adds that such a PR *"needs benchmark evidence that it helps"*.
- **A design rule written as a ban list:** *"Do not add a feature that decides something for the model: no plan mode, todo tool, sub-agent tool, automatic compaction or approval prompt."* `CONTRIBUTING.md` puts it as *"minimal for the model, complete for the human."*
- **Practical hygiene rules:** the version lives in four places that must match; no `CHANGELOG.md` edits in ordinary PRs; never log credentials or `~/.freehand/auth.json`; don't commit reproduction artifacts; *"Do not push or tag unless asked."*
- **14 entries in `docs/`** (`benchmarks.md`, `security.md`, `container.md`, `acp.md`, `gateway.md`, `ci.md`). There is no `.agents/`, `.claude/` or `.cursor/`.

## 2. Mechanical Gates & Quality Control
- **5 YAML workflows** (below the 8–30 band): `ci.yml`, `pr-hygiene.yml`, `nightly-live.yml`, `release.yml`, `desktop-release.yml`.
- **Change-scoped CI:** `ci.yml` (194 lines) starts with a `Change scope` job, then runs `Quick checks` (pyflakes, `node --check` on every JS file, workflow syntax validation), a core matrix by OS and Python version, and a real-browser suite in 3 shards. Actions are pinned to SHAs.
- **Lint is minimal:** `pyflakes` only (*"must print nothing"*), with a 120-character line limit in the rules. There is no formatter or type checker in CI.
- **Offline tests against fake model APIs:** `tests/fakes.py` and `fake_providers.py` script the providers, and `repl_driver.py` drives the interactive UI in a pseudo-terminal. *"Never call a real model API from a test."* Live-model runs are kept to `nightly-live.yml`.
- **A portability gate:** `src/freehand/runtime/` must be standard-library-only and import on Python 3.9, because it is copied into benchmark containers. `AGENTS.md` gives the exact check command.
- **PR hygiene from the default branch:** `pr-hygiene.yml` runs on `pull_request_target` but checks out only the default branch and *"never… untrusted PR code"*.

## 3. Architectural Bets & Craft
- **The bitter lesson applied to harnesses:** about 200 words of system prompt, one `bash` tool, a context the model manages itself, and a meter for context, cost and time. MCP servers are reached from bash and are never turned into model tools.
- **A claimed benchmark lead, with a stated limit:** The README reports the best mean score (63.2%), lowest mean cost ($3.41 a task) and fastest mean time against Codex, Claude Code, Gemini CLI, OpenCode, Pi and DeepSeek Harness on five benchmarks. It also says that *"with weaker models, traditional harnesses still do better."* These are the authors' own results.
- **No sandbox:** *"the model's commands run with your permissions and nothing asks first."* The docs point to containers or VMs for untrusted code.

## 4. Commit, PR & Maintenance Reality
- **Moderate cadence:** The last 50 commits span **about 7.7 days** (2026-12-06 11:12 → 2026-12-14 03:32 UTC). Five preview releases shipped in a week (`v0.1.1` on 2026-12-03 to `v0.1.5` on 2026-12-10).
- **36% conventional commits, 26% fix/revert, 0% AI co-author signal** in the last 50. Most subjects are plain-English outcomes with a PR number (*"Validate Git branch and remote names in workbench operations (#563)"*).
- **One lead with real outside contribution:** `ClarenceStark` wrote 29 of the last 50 commits (123 total). At least eight different authors appear in the 50, which is broad for a repo less than a month old. Microsoft's CLA bot applies.

## 5. Steal vs. Avoid
- **Steal:**
  1. **Treat the model-facing surface (prompt, tool specs, status line) as frozen**, so changes need their own PR with benchmark evidence.
  2. **A standard-library-only runtime core with a one-line import check**, which keeps the agent loop portable into any container.
  3. **Offline tests against scripted fake providers and a PTY driver for the TUI**, with live-model runs kept to a nightly job.
- **Avoid:**
  1. **No sandbox and no approval step by design.** It is honest in the README, but risky outside a container.
  2. **Minimal static checking** (pyflakes only) for a codebase that already ships a CLI, a web UI and a desktop app.
