# OpenCode (`anomalyco/opencode`)

- **Snapshot (refreshed 2026-12-07):** `231,474★` · `31,653` forks · `4,254` open issues · `MIT` · Active (default branch `dev`; pushed 2026-12-07)
- **Primary Stack:** TypeScript monorepo (67.8 MB TS + 12.9 MB Rust: process daemon + `packages/cli-rs` Rust client; MDX docs grew from 7.5 MB to 24.6 MB), Bun + Turborepo, Effect-TS v4.1, SolidJS + OpenTUI, Electron desktop, Drizzle SQLite, Hono, Nix flake.
- **Data source:** [`data/chunk-02/anomalyco__opencode.json`](../../data/chunk-02/anomalyco__opencode.json)
- **Monthly refresh (2026-12-07):** CI went from `21` to `24` YAML workflows. Two new workflows gate the Rust client `packages/cli-rs`: `check-cli-rs.yml` and `release-cli-rs.yml`. The third is `backfill-blockmaps.yml`. `AGENTS.md` grew from 221 to 230 lines (19.6 KB). Over the last 50 commits, fix/revert fell from 60% to 26% and explicit AI trailers from 4% to 0%.

## 1. Agent Instruction & Docs Hygiene
- **High-signal, opinionated `AGENTS.md` (230 lines / 19.6 KB at 2026-12-07; 221 lines / 18.2 KB on 2026-11-25):** Packs dense architectural invariants (dependency DAG: `Schema → Core/Protocol → Server`, event-sourced `Session Core` inbox admission, async non-blocking plugin loading, experimental API graduation, feature-flag deletion) plus a strict TypeScript style guide tailored to stop LLM bloat (no speculative defensive checks, no single-use helpers, no `import *`, no `else`, inline single-use bindings).
- **Guard against accidental root test runs:** `"test": "echo 'do not run tests from root' && exit 1"` — forces agents to run package-scoped tests and consult `.opencode/skills/{unit-tests,tui-tests,app-e2e-tests,component-tests}`.
- **TUI Storybook for agents:** Fixture-driven TUI stories run via `OPENCODE_STORY=<id> bun run dev:live` with keybindings in `StoryFooter` so agents can inspect real components safely.
- **Live-window CDP pitfall documented:** Explicitly requires `chromium.connectOverCDP(endpoint, { noDefaults: true })` because Playwright otherwise flashes the user's live desktop window into light mode.

## 2. Mechanical Gates & Quality Control
- **Purpose-built `anti-slop` + `anti-slop-effect` `oxlint` plugins + tested `ast-grep` rules:**
  - `.oxlintrc.json` loads `./script/oxlint/anti-slop/index.ts` and `./script/oxlint/anti-slop/effect/index.ts` with 24 custom rules targeting exact LLM bad habits: `no-chained-type-assertions`, `no-widen-then-assert`, `no-known-value-widening`, `no-shape-in-symbol-names`, `no-module-mocking`, `no-runtime-typeof`, `no-unsafe-dictionary-type`, `require-safety-comment-for-type-assertion`, `no-manual-effect-error-tag`, `prefer-effect-match`.
  - Uses `ast-grep` for Effect pattern simplification, GUI plugin boundaries, and dialog sizes — with dedicated unit tests for the lint rules themselves (`test:lint-rules`, `test:effect-simplification-rules`)!
  - Bans raw `fetch` and `HttpClient` in `packages/ai/src/**` so every HTTP request goes through `RequestExecutor` middleware; bans `createEffect`/`createRenderEffect`/`createComputed` in GUI plugins in favor of SDK primitives (`createKeyed`, `createLatest`, `createVisitState`).
- **7 automated PR/issue triage workflows:** `triage-slop.yml`, `triage-pr-standards.yml`, `triage-contributor.yml`, `triage-compliance-close.yml`, `triage-close-issues.yml`, `triage-close-linked.yml`, `triage-close-prs.yml`.
- **Bot blast-radius containment (`check-bot-scope.yml`):** Auto-merged bot branches (`bot/nix-hashes`) are mechanically verified to touch *only* `nix/hashes.json` and pass a validator from the base branch.
- **Rust client gate (`check-cli-rs.yml`, new by 2026-12-07):** Runs `cargo fmt --check`, `cargo clippy --locked --workspace --all-targets -- -D warnings`, `cargo test --workspace --no-fail-fast`, and a `check:drift` parity check against the TypeScript packages. It runs on PRs that touch `packages/cli-rs/**`, and on `dev` pushes that touch the TS packages the client mirrors, so *"a TypeScript change that breaks the client shows on dev, not on other teams' pull requests."*
- **Rust Miri verification (`check-process-daemon.yml`):** Runs **both Stacked Borrows and Tree Borrows** under Miri on the Rust process daemon, plus Zig/Ghostty cross-compilation tests on Linux, macOS, and Windows ARM64.
- **Dual typecheck strategy:** Local `bun typecheck` uses fast `bun check`; CI uses official `@typescript/native` (`tsc -b`) via Turborepo `transit` hashes.

## 3. Architectural Bets & Craft
- **Event-sourced Session Core + durable inbox:** Separates prompt admission (`session.inbox.enqueued` → `session_inbox`) from model execution (`SessionExecution.wake`), making ID reuse idempotent and projections minimal.
- **Async non-blocking plugins by contract:** Server handlers never await plugin activation or retry; they return current state while long-lived clients react to `*.updated` events — eliminating startup deadlocks.
- **Feature-flag lifecycle:** New user-visible or risky changes land behind `packages/schema/src/config/flag.ts` (default on in dev, off in release) and ship by *deleting* the flag.
- **Generated SDK aliases on breaking moves:** `compile(..., { aliases: true })` preserves `@deprecated` aliases for one minor automatically.

## 4. Commit, PR & Maintenance Reality
- **Extreme shipping velocity:** Last 50 commits landed in **23.0 hours** (`2026-12-06 06:57Z` → `2026-12-07 05:54Z`, PR `#68,831`; it was 12.3 hours on 2026-11-25). **100% conventional commits**, **26% fix/revert** (60% on 2026-11-25), **0% explicit AI co-author trailers**. Even so, **`opencode-agent[bot]` is the #3 all-time contributor (2,826 commits)**, alongside `rekram1-node` (3,157), `thdxr` (3,102), `kitlangton` (2,576) and `adamdotdevin` (2,215).
- **Massive open-source gravity:** 231k stars, 31.7k forks, 4,254 open issues, 22 translated `README.*.md` files.

## 5. Steal vs. Avoid
- **Steal:**
  1. **`anti-slop` custom oxlint plugin + tested `ast-grep` rules** encoding recurring LLM TypeScript mistakes (`no-widen-then-assert`, `no-runtime-typeof`, `no-module-mocking`, `require-safety-comment-for-type-assertion`).
  2. **Blocking root `test` (`do-not-run-tests-from-root`)** + `lint:changed` so agents iterate at package scope instead of burning minutes on full monorepo runs.
  3. **`check-bot-scope.yml`** path-pinning any auto-merged bot branch to its exact allowed file(s).
  4. **Explicit "validate once at trust boundary" + "ship by deleting the feature flag"** policies in `AGENTS.md`.
  5. **Turborepo `transit` virtual dependency task** so source-exported packages invalidate dependents' caches without requiring full build steps before tests.
- **Avoid:**
  1. **Keeping all `anti-slop` rules at `"warn"` and turning off all built-in oxlint categories (`correctness: "off"`)** — warnings erode over time unless promoted to `"error"` or checked on changed files only.
  2. **22 manually mirrored root `README.*.md` files** polluting the repo root.
