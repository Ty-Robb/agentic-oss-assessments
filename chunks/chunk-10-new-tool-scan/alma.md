# Alma (`yetone/alma`)

- **Snapshot:** `7,327★` · `1,129` forks · `658` open issues (GitHub's count includes open PRs) · `MIT` · Very active (created 2026-12-24; pushed 2026-12-28)
- **Primary Stack:** **~55.4 MB Go** for the native desktop app (`desktop-native/`, Go + MyGo) and a Go server port (`server-go/`), **~22.7 MB TypeScript** for the Node.js backend (`electron/`, despite the name) and shared contracts, plus **~11.8 MB Swift** (iOS) and **~10.0 MB Kotlin** (Android). pnpm workspace with ESLint, Prettier, husky, lint-staged and a pre-commit config at the root.
- **Data source:** [`data/chunk-10/yetone__alma.json`](../../data/chunk-10/yetone__alma.json) (collected 2026-12-28 with `scripts/collect_chunk.py`)
- **Why it is here:** The GitHub repository was created on 2026-12-24, although its history is much older (see below). It describes itself as an *"AI agent harness and the GUI client for herdr"* that *"shows every Claude Code, Codex and pi agent as a chat"* on desktop and phone, and has its own agent with skills, MCP, a built-in browser and local memory. As a GUI over several coding agents it sits near the Chunk 1 worktree-GUI rivals and the Chunk 5 mobile specialists (`getpaseo/paseo`, `slopus/happy`).

## 1. Agent Instruction & Docs Hygiene
- **A short `AGENTS.md` that defers to `CLAUDE.md`:** `AGENTS.md` (38 lines, 1,857 bytes) says *"Read `CLAUDE.md`: it is the rulebook for every agent in this repository, not only Claude Code."* It then covers the rule it says agents break most (every UI is MyGo in `desktop-native/`), translations, and crediting reporters in commit subjects.
- **`CLAUDE.md` (290 lines, 15,867 bytes) is the real rule book.** It opens with a table of where each kind of change goes, states *"Alma must be skill-first architecture! Never depend on or add any built-in tools"*, and tells agents to search `postmortem/` before investigating a bug. Two incident-cited sections give numbered, non-negotiable rules: thread message state (*"see postmortem/011"*) and per-message UI identity (*"see postmortem/364"*), each naming the tests that must stay green.
- **A postmortem library:** `postmortem/` holds **770 entries**. A commit in the sample is `docs(postmortem): the lost send is 751`.
- **Design docs:** `docs/` has 11 entries, including `swarm.md`, `lead.md`, `legion.md`, `plugin-system-design.md` and `translating.md`. There is no `.agents/`, `.claude/` or `.cursor/` directory.
- **Beads for tracking:** `CLAUDE.md` says the project uses `bd (beads)` for issue tracking instead of Markdown TODOs.

## 2. Mechanical Gates & Quality Control
- **5 YAML workflows:** `tests.yml`, `release.yml`, `deploy-website.yml`, `postmortem-check.yml` and `postmortem-generate.yml`.
- **Tests framed as a regression fence:** `tests.yml` says it exists so that the P0 *"streamed messages vanish / prior turns wiped"* bug family (PM-011) *"can never reach main unnoticed again"*. It runs unit tests, a native-runtime suite that uses the real `better-sqlite3` binding, and desktop-native fence tests, all on `macos-15`.
- **Fixtures must be present:** the unit job fetches pinned vendor binaries and notes that *"absence must fail, not skip the test"*. It also reapplies dependency patches that `--ignore-scripts` skipped, so tests see the same runtime state as production installs.
- **An LLM postmortem check before releases:** `postmortem-check.yml` is manual (`workflow_dispatch`), compares a base and head ref with a script that uses `DEEPSEEK_API_KEY`, and describes its output as *"LLM-analyzed warnings based on historical postmortem reports"* that may not be real bugs. It fails only if `fail_on_issues` is set.
- **Local hooks:** husky, lint-staged, ESLint and Prettier configs are at the root. Their strictness was not verified from the snapshot.

## 3. Architectural Bets & Craft
- **Native UI on every platform:** the desktop app and the browser Web UI are the same Go + MyGo app (the web build targets `GOOS=js GOARCH=wasm`). The instructions say the React renderer was removed and the Electron shell is retired, and tell agents not to bring either back.
- **A backend in transition:** `electron/` is the Node.js `alma-server` sidecar, and `server-go/` is a Go port that *"runs the Node server as a child for what is not ported yet"*.
- **One rulebook for four clients:** thread-state reconciliation is specified once in `shared/lib/threadStateLedger.ts` and implemented in desktop, iOS and Android ledgers.
- **Skills, not built-in tools:** new agent capabilities are meant to be skills that call CLI commands such as `alma browser`.

## 4. Commit, PR & Maintenance Reality
- **Very high velocity:** the last 50 commits span **about 7.4 hours** (2026-12-27 21:33 → 2026-12-28 04:55 UTC), and many are version bumps (`0.4.3155` … `0.4.3159`) or Android release notes.
- **42% conventional commits and 16% fix/revert** by prefix in the last 50. **12% AI co-author signal**; the sampled trailers read `Co-Authored-By: Claude Opus 5.6`.
- **One author:** `yetone` authored all 50 of the last 50 commits and has 15,402 contributions; `github-actions[bot]` has 215 and the next human contributor has 10.
- **Older than its GitHub date:** the repository was created on 2026-12-24, but it has about 15,900 commits, versions in the 0.4.31xx range, and `CLAUDE.md` refers to version 0.4.491 on 2026-11-07. It looks like an existing project published to GitHub this week; that was not verified further.
- **No GitHub releases** are recorded in the snapshot, although commits bump versions.

## 5. Steal vs. Avoid
- **Steal:**
  1. **Turning incident reports into numbered rules and named fence tests**, then running those tests on every push and PR.
  2. **A short `AGENTS.md` that points to one rule book** and names the mistake agents make most often.
  3. **Crediting the person who reported a bug in the commit subject**, with a script that builds a contributors wall from those credits.
- **Avoid:**
  1. **A 15.9 KB `CLAUDE.md`** that every agent must read, with rules spread across incident numbers.
  2. **A single-maintainer history with 658 open issues**, and a backend split between a Node server and an unfinished Go port.
