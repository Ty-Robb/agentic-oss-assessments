# Hermes Agent (`NousResearch/hermes-agent`)

- **Snapshot:** `271,873★` · `62,484` forks · **`55,990` open issues** (GitHub's count includes open PRs) · `MIT` (the GitHub API reports `NOASSERTION`, but the root `LICENSE` is the MIT text) · Very active (created 2025-07-22; pushed 2026-12-14)
- **Primary Stack:** **~155 MB Python** plus ~65 MB TypeScript (Electron desktop, TUI, web dashboard), with smaller amounts of JavaScript, CSS, Shell and PowerShell. `uv`/PM-managed Python environment, `pnpm` workspace, Nix flake.
- **Data source:** [`data/chunk-08/NousResearch__hermes-agent.json`](../../data/chunk-08/NousResearch__hermes-agent.json) (collected 2026-12-14 with `scripts/collect_chunk.py`)
- **Why it is here:** It was on GitHub's daily trending list on 2026-12-14 (`576 stars today`), it is one of the seven launch apps in Google's AI Ultra third-party coding-agent pilot (announced 2026-12-09), and Theo's 2026-12-10 video on that pilot names it. It is a personal, always-on agent with a messaging gateway, so it sits beside `openclaw` and `qm` in the Chunk 4 orchestration theme rather than among the terminal coding harnesses.

## 1. Agent Instruction & Docs Hygiene
- **A hub `AGENTS.md` with a size cap enforced by a script:** The root file (171 lines, 11,988 bytes) opens: *"This root file is a hub… `python scripts/check` caps this file at 12k chars and every root-to-area chain at 30k."* A routing table sends agents to 15+ area files (`agent/AGENTS.md`, `gateway/AGENTS.md`, `tools/AGENTS.md`, `tests/AGENTS.md` and others), and long-form material lives in `apps/docs/`.
- **Two named design invariants:** *"Per-conversation prompt caching is sacred"* (mid-conversation prompt or toolset changes defer to the next session) and *"The core is a narrow waist; capability lives at the edges."* A change to the stock system prompt or `tools[]` fails `tests/ci/test_prompt_surface.py` until a rendered snapshot is committed, and that snapshot needs a core-team approval.
- **A written contribution rubric:** It lists what is *Wanted* (bug fixes with a repro on `main`, god-file → module refactors, behaviour-contract tests) and what is *Rejected even when well-built* (hooks with no consumer, new `HERMES_*` env vars for non-secret config, change-detector tests, plugins that touch core files). The triage sweeper *"may only close on `implemented_on_main`, `cannot_reproduce` or `incoherent`"*.
- **A "footprint ladder"** for new capability: extend existing code → CLI command + skill → service-gated tool → plugin → MCP server → new core tool.
- **`SOUL.md`** (one line, 667 bytes) is the agent's own voice prompt: *"No filler… Agree because it's right, not because the user said it."* There is no `.agents/`, `.claude/` or `.cursor/` directory. Skills live in `skills/` and `optional-skills/`.

## 2. Mechanical Gates & Quality Control
- **58 YAML workflows**, well above the 8–30 band. They cover change-detected CI (`ci.yaml`), install E2E on macOS, Windows and Linux, desktop releases, a plugin catalog with trusted tiers, CodeQL, OSV scanning, Termux and Nix.
- **One orchestrator, one required check:** `ci.yaml` (536 lines) runs `detect-changes` once, calls only the sub-workflows a PR can affect, and aggregates them in an `all-checks-pass` gate. Its header warns: *"this workflow runs PR-controlled… code. Do not add `secrets: inherit`."* A catalog-only PR runs a discovered catalog test lane instead of *"23k tests on three OSes"*.
- **Security-minded PR automation:** `docker-preview.yml` builds a preview image only when an all-of-nous member comments `/preview <full SHA>`, runs the PR's files as data inside BuildKit with no token, and disables the Actions cache. `ci-review-comment.yml` keeps a live-updating PR comment from a `workflow_run` poller that reads scripts from the default branch.
- **Ratchets in code health:** New functions are capped at cyclomatic complexity 20, 300 lines and nesting 6; files at 2,000 lines; *"units already over may only go down"*. `# noqa` does not waive a finding; `# health: allow <RULE> -- <why>` does. `scripts/boundary_lint.py` fails the suite on new core/plugin crossings, and `tests/ci/test_docs_drift.py` requires docs for every new config key or slash command.
- **Live-model evals:** `evals/` has **79 entries** (probes and A/B harnesses such as `compaction/`, `codebase_navigability/`, `delegation_grouping/`, `gateway_failure_ownership/`). Linting uses `ruff.toml`, `oxlint` and `oxfmt`, with `lefthook` and a `just check` that mirrors CI.

## 3. Architectural Bets & Craft
- **One agent core, many surfaces:** CLI, TUI, Electron desktop, web dashboard, ACP for editors, and a messaging gateway with 25+ platform plugins (Telegram, Discord, Slack, WhatsApp, Signal).
- **A built-in learning loop:** Per the README, it writes skills from experience, improves them during use, keeps agent-curated memory, and has FTS5 session search across conversations.
- **Runs away from the laptop:** Six built-in terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox), plus a cron scheduler for unattended jobs.
- **Profiles in one process:** *"One process serves many profiles"*, so code that runs outside a turn must bind its profile scope explicitly. The guide calls an unbound read *"a silent default-profile leak"* and backs the rule with named lint codes (`HX002`, `HX004`, `HX005`, `HX012`).

## 4. Commit, PR & Maintenance Reality
- **Extreme velocity:** The last 50 commits span **under 3 hours** (2026-12-14 04:23 → 07:09 UTC). PR and issue numbers are in the tens of thousands (`#38284` is cited in `CONTRIBUTING.md`).
- **98% conventional commits, 66% fix/revert** in the last 50 (subjects such as *"fix(plugins): every directory-loaded plugin adopts dependencies published after boot, safely"*). **2 of 50 (4%)** carry an AI co-author signal.
- **One dominant author:** `teknium1` (Nous Research's founder) wrote 40 of the last 50 commits and has 33,930 in total. The next contributors have 6,435 and 4,589.
- **Release train:** `v1.0.2` (2026-12-11) and `v1.0.3` (2026-12-12), with automated canary tags twice a day.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A size-capped hub `AGENTS.md` with per-area files and a scripted chain limit** (12k root, 30k per root-to-area chain).
  2. **A prompt-surface snapshot test** that fails any change to the system prompt or tool list until the rendered snapshot is committed and approved.
  3. **A written "rejected even when well-built" list and a footprint ladder**, which give reviewers and the triage bot an agreed basis for saying no.
- **Avoid:**
  1. **58 workflows and an open count of 55,990 issues and PRs.** Change-scoped CI keeps runs cheap, but the queue is the largest in the study.
  2. **Most of the recent work coming from one author**, at a pace of about 18 commits an hour in this window.
