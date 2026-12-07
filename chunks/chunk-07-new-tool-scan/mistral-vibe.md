# Mistral Vibe (`mistralai/mistral-vibe`)

- **Snapshot:** `5,586★` · `837` forks · **`325` open issues** (GitHub's count includes open PRs) · `Apache-2.0` · Active, release-driven (created 2025-12-08; pushed 2026-12-03; latest release `v3.2.1` on 2026-12-03)
- **Primary Stack:** Python 3.12+ app server managed with `uv` (GitHub reports ~28.9 MB of Python), a Rust/Ratatui terminal UI in `vibe/cli-rust` (~10.7 MB of Rust), an Agent Client Protocol bridge (`vibe-acp`), and a Nix flake. The agent loop runs in an external package, `mistralai-vibe-harness==0.1.33`.
- **Data source:** [`data/chunk-07/mistralai__mistral-vibe.json`](../../data/chunk-07/mistralai__mistral-vibe.json) (collected 2026-12-07 with `scripts/collect_chunk.py`)
- **Why it is here:** It reached 483 points on Hacker News on 2026-12-05 (["Mistral Vibe: The coding agent for chonky codebases"](https://news.ycombinator.com/item?id=50774578)). It is a lab-owned open-source terminal harness and a direct peer of Chunk 2 (`codex`, `gemini-cli`, `opencode`, `pi`).

## 1. Agent Instruction & Docs Hygiene
- **Lean, ADR-indexed `AGENTS.md`:** 74 lines and 9,680 bytes. Most of it is a "Change area → ADR" table that points to ADRs numbered `docs/adr/0001`–`0021`, and it lists superseded ADRs (0003 → 0009, 0011 → 0002).
- **Progressive disclosure through skills:** `.agents/skills/` holds `vibe-async/`, `vibe-ci-supply-chain/`, `vibe-cross-platform/`, `vibe-python-style/` and `vibe-rust-tui/`. The *Autoimprovement* section says: "prefer adding it to the relevant `.agents/skills/` SKILL.md rather than appending to AGENTS.md. AGENTS.md should stay small and universal."
- **Self-describing skills kept in sync:** The built-in `vibe:vibe` and `vibe-cli:cli` skills must be updated in the PR that changes the behaviour they describe. "A unit test fails when a slash command is missing from it."
- **A safety rule worth copying:** "Never stop processes by name or pattern (`pkill`, `killall`…)… Stop only processes you started, by the PID."
- **Leaks from an internal monorepo:** `AGENTS.md` refers to "the dashboard monorepo", `../ts/apps/le-chat-desktop/…` and `mistralai/websites`. This public repo is one part of a larger private tree.

## 2. Mechanical Gates & Quality Control
- **4 YAML workflows:** `build-and-upload.yml`, `ci.yml`, `issue-labeler.yml` and `release.yml`.
- **`ci.yml` (238 lines):** It has a `pre-commit` job (`uv run pre-commit run --all-files`, with `cargo fmt --check` and clippy through the `cli-rust-lint` hook) and a `tests` job. Actions are pinned to commit SHAs, and the Rust toolchain is read from `rust-toolchain.toml`.
- **Python gates:** `AGENTS.md` names strict `pyright`, `ruff check --fix` and `ruff format`, and `pytest` run in parallel through `pytest-xdist`. There is also `.typos.toml` (spell-check) and `lgtm.yaml`.
- **TUI golden tests:** "Cover every user-visible change with a `client-e2e` scenario and golden." The tests live in `client-e2e/`, and test doubles are named `Fake*` in `tests/stubs/`.
- **Exact dependency pins:** Every runtime dependency in `pyproject.toml` is pinned with `==`.

## 3. Architectural Bets & Craft
- **Thin clients over one app server:** `vibe/app_server` hosts sessions and exposes RPCs to the Rust TUI, Vibe Desktop and `vibe-acp`. Clients render and keep only presentation state (ADR 0002 / 0009 / 0016).
- **The harness is outside the repo:** "Unified Harness Core and Runtime are external dependencies that execute and persist sessions." The core loop is not assessable here.
- **Hexagonal conventions:** `_port.py` interfaces, explicit `__all__`, private `_`-prefixed modules, and tests laid out like the source tree.

## 4. Commit, PR & Maintenance Reality
- **Release-squash history:** The last 50 commits span 2026-06-16 → 2026-12-03, about one every 3.5 days. Most subjects are bare versions (`v3.2.1 (#1757)`), from `mistral-warden[bot]` (13) and `maiengineering` (26). This looks like an internal-to-public sync, not day-to-day public development.
- **The 70% "AI co-author" figure is mostly bot or release automation**, matched by the collector's `bot` pattern. It is not evidence of agent-written code. Conventional commits are 6% and fix/revert is 6%, including one revert on 2026-10-22.
- **Closed to community PRs:** `CONTRIBUTING.md` says "**Mistral Vibe does not accept pull requests from the community.** Only maintainers can open pull requests." Feedback comes in through issues and templates.

## 5. Steal vs. Avoid
- **Steal:**
  1. **An `AGENTS.md` that is mainly an ADR routing table**, with a written rule that domain rules go into skills rather than `AGENTS.md`.
  2. **Unit tests that keep the agent-facing self-documentation skill in sync** with real slash commands.
  3. **The "kill only by PID you started" rule** for any agent that shares a machine with the user's own sessions.
- **Avoid:**
  1. **Public mirrors that ship one squashed commit per release.** Commit-level signals (churn, reviews, authorship) become unreadable.
  2. **Instructions that point at private paths** (`../ts/apps/…`, "dashboard monorepo"), which outside agents cannot follow.
