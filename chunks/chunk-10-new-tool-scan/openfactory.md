# OpenFactory (`AgentlyLabs/OpenFactory`)

- **Snapshot:** `717★` · `77` forks · `2` open issues (GitHub's count includes open PRs) · `MIT` · Very active (created 2026-12-24; pushed 2026-12-28)
- **Primary Stack:** **~1.1 MB JavaScript**, as a Node 18+ command-line tool (`@agentlylabs/openfactory`, version 1.22.0) with **no dependencies**, tested with `node --test`. Most of the repo is plain files: the standard (`STANDARD.md`, `SPEC.md`), per-agent notes in `agents/`, factory definitions in `factories/`, steps in `steps/`, templates and docs.
- **Data source:** [`data/chunk-10/AgentlyLabs__OpenFactory.json`](../../data/chunk-10/AgentlyLabs__OpenFactory.json) (collected 2026-12-28 with `scripts/collect_chunk.py`)
- **Why it is here:** Created on 2026-12-24. It calls itself *"The open standard for AI factories"* and says it can *"Connect Claude Code, Codex, Grok and more in one terminal: one AI builds, another reviews, and you make the decisions."* Its setup tool audits a project against that standard. As a spec and workflow standard it sits beside `warpdotdev/open-factory-spec` (proposed in PR #6) and the Chunk 6 spec stacks; as one terminal over several coding agents it is also close to the Chunk 4 orchestration theme.

## 1. Agent Instruction & Docs Hygiene
- **`AGENTS.md` (68 lines, 5,234 bytes) starts with a block for outside agents.** Between `<!-- agent-block -->` markers it tells an agent that was given the link how to set up a project: run a pinned `npx ... setup`, follow the printed steps, *"commit nothing, and mark what you guessed"*, and report what it added and could not check. It states that setup *"never changes, replaces or deletes a file, runs none of the project's code and sends nothing."*
- **The rest is for work on OpenFactory itself:** product rules (*"one false alarm costs more trust than ten true findings earn"*; *"It never becomes a coding agent"*), plain-language design, a security section, commands, architecture rules, how to check work, an "Ask first" list, and a review rule.
- **Single sources with tests:** `STANDARD.md` is the source for the standard's rows, `steps/agent-block.md` is the source of the block copied into `README.md`, `AGENTS.md` and `llms.txt`, and *"A test holds this"* for the rule that no text an agent reads tells it to recommend a product.
- **`CLAUDE.md`** is one line, `@AGENTS.md`.
- **Docs:** `docs/` has 10 entries, including `factory.md`, `how-it-works.md`, `measurements.md` and `rows.md`. The root also has `MAINTAINING.md`, `ROADMAP.md`, `CHANGELOG.md` and `SECURITY.md`. `agents/` has one file each for Antigravity, Claude Code, Codex, Gemini CLI, Grok Build and OpenCode, and `factories/` has `seo` and `software`.

## 2. Mechanical Gates & Quality Control
- **2 YAML workflows:** `test.yml` and `upkeep.yml`.
- **Tests plus a self-audit:** `test.yml` runs `npm test` and `npm run check` (the audit on this repo) on Node 18 and 22. Pull requests run on Ubuntu, macOS and Windows; pushes to `main` skip macOS, with a comment explaining that GitHub often cancels macOS jobs and would turn the badge red without a failed test.
- **A weekly upkeep issue:** `upkeep.yml` runs every Monday, runs the tests, and runs `npm run upkeep`, which *"names facts that got old"*. It opens or updates a single issue titled *"Weekly upkeep"* when something needs a person, and closes it when nothing is due. `CONTRIBUTING.md` says answers in `.openfactory.json` older than 180 days trigger this.
- **False alarms become tests:** *"A false alarm gets a test with the smallest project that shows it, before the fix."* Examples in the docs are run by the tests.
- **Second-agent review:** *"A second agent, in a new session, reviews each change: false alarms, private data, anything that writes or connects"*, and *"A maintainer decides the merge."*

## 3. Architectural Bets & Craft
- **Read-only by design:** the audit only reads, only `src/base.mjs` creates files, and never over an existing one. The tool starts no program but `git`, makes no network calls and has no dependencies.
- **Factories as data:** `factories/<name>/` holds roles, workflows and texts, and *"`src/` names none of them"*. `AGENTS.md` requires that nothing in `src/` is true for one department only, and asks for a test with a team that writes no code.
- **Two products in one repo:** the README leads with one terminal for several AI plans and accounts, and then with the factory standard. The README also says of Grok Build, Antigravity, Gemini CLI and OpenCode: *"we have not signed in with them yet."*

## 4. Commit, PR & Maintenance Reality
- **Very young and busy:** created 2026-12-24, with about 68 commits in total. The last 50 span **about 3.3 days** (2026-12-24 20:20 → 2026-12-28 02:42 UTC), moving from version 1.14.0 to 1.22.0.
- **0% conventional commits and 0% fix/revert** by prefix. Subjects are plain sentences, often starting with a version (*"1.21.0: an agent that has a task cannot push"*), and several are README rewrites.
- **98% AI co-author signal.** Sampled trailers read `Co-Authored-By: Claude Opus 5.6`.
- **One main author:** `AhmadAfterHours` authored 49 of the last 50 commits and has 67 contributions; `juno-kyojin` has 1. No GitHub releases are recorded, although the package is on npm.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A pinned, read-only setup block for agents**, which says what setup will not touch and asks the agent to mark its guesses and report what it could not check.
  2. **A scheduled upkeep job that keeps one issue open** listing stale facts and failing tests, and closes it when nothing is due.
  3. **A regression test for every false alarm**, written before the fix, and a review by a second agent in a fresh session.
- **Avoid:**
  1. **Judging maturity from four days of history** by one main author, with the README repositioned several times in that time.
  2. **Mixing a multi-account terminal product with a standard** in one README, which makes the scope harder to assess.
