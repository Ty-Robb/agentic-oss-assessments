# QM (`yc-software/qm`)

- **Snapshot:** `16,454★` · `2,036` forks · **`1,197` open issues** (GitHub's count includes open PRs) · `MIT` · Very active (created 2026-07-29; pushed 2026-12-07)
- **Primary Stack:** **~24.8 MB TypeScript** (Node `>=24.22.1`), plus Swift (1.4 MB, iOS/desktop), CSS, Rust (388 KB), PL/pgSQL (Postgres), HCL deploy config. Runs in Slack and on the web, built on Pi for multi-provider models.
- **Data source:** [`data/chunk-07/yc-software__qm.json`](../../data/chunk-07/yc-software__qm.json) (collected 2026-12-07 with `scripts/collect_chunk.py`)
- **Why it is here:** It was #12 on GitHub's weekly trending list on 2026-12-07 (`405 stars this week`). It is a team-scoped, always-on agent harness, so it fits beside `openclaw` and `paperclip` in Chunk 4's orchestration theme.

## 1. Agent Instruction & Docs Hygiene
- **One file, two names:** `AGENTS.md` and `CLAUDE.md` have identical content (230 lines, 16,674 bytes each). The snapshot excerpt is truncated at 16k characters.
- **Spec-first pointer:** The file opens with *"Read `docs/SPEC.md` first… Where another doc disagrees, the spec wins."* `docs/` holds 40 entries (subsystem docs such as `swarms.md`, `sandbox-preservation.md`, `model-gateway.md`, `capability-tokens.md`), and there is an `adrs/` directory.
- **An incident-style review checklist in the instructions:** The "Wall of shame" lists 21 review lenses, including *Overengineering*, *Band-aid fixes*, *Config-matrix expansion*, *Regex*, *Over-testing* ("net test lines above the source lines added; CI counts it") and *Token performance*.
- **Strict house rules:** "Never leave comments in the repo" (no comments at all, including lint-suppression directives) and "Do not add AI authorship attribution to commits or pull requests… CI rejects AI coauthor trailers on new PR commits."
- **`.claude/`** holds `settings.json` and `skills/`. There is also a root `.codex/`, but no `.agents/` or `.cursor/`.

## 2. Mechanical Gates & Quality Control
- **9 YAML workflows** (in the 8–30 band): `cicd.yml`, `full-suite.yml`, `desk-native.yml`, `ios-native.yml`, `pgbouncer.yml`, `publish-cli.yml`, `release-package.yml`, `release.yml`, `wall-of-shame.yml`.
- **Change-scoped CI with tree reuse:** `cicd.yml` (585 lines) runs on `pull_request`, `merge_group` and `push`. It has a *"Resolve exact tested tree"* job (`scripts/reuse-ci.ts`) that reuses the PR run when `main` has not moved, and a *"Select the tests this change can reach"* job. Per `AGENTS.md`, merges go through a merge queue and `--admin` bypass is forbidden.
- **The review rubric is enforced in CI:** The `Wall of shame review` check fails until the PR description reports a verdict for every lens. Per `AGENTS.md`, the reviews are triaged by a cheap model, then run by a separate fresh-context reviewer per lens.
- **Lint and dead code:** `.oxlintrc.json` turns on `correctness`, `suspicious`, `perf` and `pedantic` as warnings and switches off a long list of pedantic rules one by one. `knip.json` sets `"treatConfigHintsAsErrors": true`. There is also `eslint.config.mjs`, Prettier and `.husky/`.
- **Tests:** `node scripts/run-pg-tests.mjs` (Postgres-backed), sharded root tests, `test:e2e`, a `live-e2e` Slack suite, and many `smoke:*` scripts for sandboxes and providers (AWS, local, managed agents, Pi, git CLI, OAuth). There is no `evals/` directory.

## 3. Architectural Bets & Craft
- **Multiplayer scopes:** Per the README, each person and each room gets its own scoped memory, files, keychain view, permissions, crons, web apps and durable sandbox, all shared across Slack and web.
- **Self-hosted and model-agnostic:** It runs in your own cloud, with deploy paths in the README for DigitalOcean, E2B, Render and Superserve. Pi provides multi-provider models.
- **State lives in Postgres:** "Non-durability: state … kept in process memory, not Postgres" is a named anti-pattern. The repo includes `db/`, PgBouncer docs and a workflow for it.
- **Plugin isolation:** Plugins are separate packages and may not import core. The one exception is `plugins/chassis`, the shared plumbing package.

## 4. Commit, PR & Maintenance Reality
- **Extreme velocity:** The last 50 commits span **about 2.3 days** (2026-12-04 21:41 → 2026-12-07 04:59 UTC). PR numbers are in the #4,4xx range.
- **0% conventional commits and 0% AI co-author signal** in the last 50. Subjects are plain-English outcomes (*"Reorder pinned sidebar apps by dragging (#4398)"*). This matches the no-attribution rule.
- **Concentrated authorship:** `ReganBell` wrote 26 of the last 50 commits (1,703 total). `16francej` has 593 and `garrytan` 199.
- **Frequent desktop releases:** `desktop-v0.1.9` → `v0.1.13` between 2026-12-02 and 2026-12-05.
- **Unusual intake:** In `CONTRIBUTING.md`, feature PRs must be *human-written* `.txt`/`.md` ADRs in `adrs/` ("we're happy to burn our tokens on the underlying implementation"). Bugs go to issues.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A Wall-of-shame lens list that CI checks against the PR description**, with an explicit, named human-waiver format. It turns review taste into a gate.
  2. **CI that selects reachable tests and reuses the exact tested tree** across PR → merge queue → `main`.
  3. **Ideas-as-ADRs contribution intake**, which keeps AI-padded proposals out of the queue.
- **Avoid:**
  1. **A 16.7 KB instruction file duplicated under two names.** It is near the collector's truncation limit and carries a heavy per-turn token cost, which works against its own *Token performance* lens.
  2. **A backlog of 1,197 open issues and PRs, with one author doing most of the work**, at a pace of about 22 commits a day.
