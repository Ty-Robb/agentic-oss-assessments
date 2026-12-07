# Orca (`stablyai/orca`)

- **Snapshot (refreshed 2026-12-07):** `161,307★` · `10,384` forks · `11,471` open issues · `MIT` · Active (created Mar 17, 2026; pushed `2026-12-07T07:09:03Z`) · YC-backed (`https://orca.dev`)
- **Primary Stack:** **190.1 MB TypeScript** (plus small new Rust and Swift footprints, 0.6 MB and 0.5 MB) (`electron-vite`, `vite.web.config.ts`, `mobile/` iOS/Android, `native/` Windows addons & journal file lock, `cloud/`, Ghostty/xterm terminal, `orcad` daemon, `pnpm` global virtual store, `oxlint` + `oxfmt`, Vitest, Playwright CDP); BYOS fleet runner for Claude Code, Codex, Grok, Agy, OpenCode, Pi, and Hermes.
- **Data source:** [`data/chunk-01/stablyai__orca.json`](../../data/chunk-01/stablyai__orca.json)
- **Monthly refresh (2026-12-07):** CI fell from `67` to `57` YAML workflows. The removed files include three suites this page cited: `win-crash-survival-e2e.yml`, `win-update-survival-e2e.yml` and `linux-wayland-gpu-sandbox.yml`. `rust-native.yml`, `main-push-lint.yml` and `layout-owner-switch-on.yml` were added. `AGENTS.md` shrank from 60 to 52 lines (5.1 KB to 3.9 KB). It no longer carries the foreground `timeout 900`, `gh pr checks --watch` or banned-folder-name rules. Open items rose from `9,918` to `11,471`.

## 1. Agent Instruction & Docs Hygiene
- **High-signal, operational `AGENTS.md` (52 lines / 3.9 KB at the 2026-12-07 refresh) backed by `docs/agents-md-refs/` progressive disclosure:**
  - Opens with **`# Never steal focus`**, then **`# Checks`**: *"Gate: `pnpm check:changed` runs format, lint, typecheck and the tests your change affects. Run it once when done. Never `--no-verify`."* While iterating, agents run only the files they touched; *"Transitive tests and the full suite are CI's job."*
  - *(2026-11-25 version only, removed by 2026-12-07:)* the foreground `timeout 900` rule, the `gh pr checks --watch` / `gh run watch` CI-polling guidance, and the anti-dumping-ground naming rule below.
  - **Standout anti-test-slop policy (`"Tests are the exception."`):** Flips the usual AI over-testing default on its head: *"Prove a change by running it (app via CDP screenshot, CLI, script), not by committing a test. Commit one only for logic where a silent regression is costly: parsers/codecs/round-trips, security boundaries, persistence/migrations/data loss, concurrency or state-machine invariants, cross-platform paths... Never test UI behavior ('button does X'), wiring/IPC glue, mock calls, copy, constants, or timing. Delete low-value tests you touch instead of updating them."* Backed by `docs/agents-md-refs/test-antipatterns.md`. The 2026-12-07 version adds: *"Critical user flows belong in the golden E2E journeys (`tests/e2e/golden-journeys`), not unit tests."*
  - **Anti-dumping-ground naming rule (2026-11-25; not in the 2026-12-07 `AGENTS.md`):** Explicitly bans `helpers`, `utils`, `common`, `misc`, and `shared-stuff` for files/folders, forcing domain-specific names (`tab-group-state.ts`, `terminal-orphan-cleanup.ts`).
  - **Hidden-window Electron validation:** Mandates `ORCA_BACKGROUND_LAUNCH=1`, bans `show()`/`showInactive()`/`bringToFront()`/`app.focus()` so agents never steal the developer's monitor focus, uses CDP screenshots of hidden renderers, and offers `pnpm fixtures:shot <id>` to screenshot presentational components *without launching Electron*.
  - **Design-system guard:** Points all UI work to `docs/STYLEGUIDE.md`, `src/renderer/src/assets/main.css`, and `src/renderer/src/components/ui/`.

## 2. Mechanical Gates & Quality Control
One of the deepest **performance-first static analysis & CI verification** rigs in the entire 36-repo study:
- **6 surgical custom `oxlint` plugins (`config/oxlint-plugins/`; 5 at the 2026-11-25 snapshot, `zod-prefer-lazy-schema.mjs` added by 2026-12-07):**
  - `anti-slop-prefilter.mjs`
  - `app-store-performance.mjs`
  - `ime-enter-guard.mjs` (prevents CJK/IME composition Enter-key send bugs!)
  - `quadratic-buffer-concat.mjs` (catches O(n²) buffer concatenation in streaming/terminal hot paths!)
  - `renderer-scrollbar-style.mjs`
- **Strict `.oxlintrc.json` + lazy-load bundle guards:**
  - Enables `react/no-deriving-state-in-effects: "error"`, `react/set-state-in-render: "error"`, `typescript/no-explicit-any: "error"`, and `typescript/switch-exhaustiveness-check: ["error", { allowDefaultCaseForExhaustiveSwitch: false }]`.
  - Uses `no-restricted-imports` to ban value-importing `@linear/sdk` (*"hoists its ~2.6MB CJS bundle into the eager top-level require block and defeats the lazy loader. Use `import type` plus `loadLinearSdk()`"*).
- **Main-process blocking-work ratchets (`main-blocking-work.yml`):**
  - Runs `run-main-blocking-ratchets.mjs` + `check-main-sync-spawn-ratchet.mjs` over the full tree on every push to `main` so Electron main-process blocking calls and sync spawns cannot regress.
- **Cross-OS performance & survival CI (`57` workflows at 2026-12-07, down from `67`):**
  - `performance-contracts.yml`: Runs `*.performance.test.*` contracts across Linux, macOS, and Windows.
  - `pr-test-loc.yml` (on `ubuntu-slim`, **zero repo checkout**, fetching trusted scripts from `default_branch` via `gh api`!): Computes a **test LoC vs. non-test LoC breakdown** on PRs and posts a PR comment when the token has write access (gracefully skipping the write on read-only fork 403s so untrusted fork code never gets `pull-requests: write`).
  - `pr-description.yml`: Sparsely checks out `.github/scripts/check-pr-performance-section.mjs` and enforces that every PR body fills out a mandatory **`## Performance`** section (`"None, because ..."` or concrete measurements).
  - `unit-selection-evidence.yml`: Runs diff-based unit test selection in **shadow mode** alongside the full 24-shard unit test suite and compares recall against full results to empirically prove safety before trusting selective test runs.
  - Native Windows/OS suites still present at 2026-12-07: `win-orcad-serve-switch-e2e.yml`, `windows-wsl-e2e.yml`, `windows-typecheck-parity.yml`, `windows-signing-rehearsal.yml`, and 3-OS `journal-file-lock.yml`. `win-crash-survival-e2e.yml`, `win-update-survival-e2e.yml`, `win-update-e2e.yml` and `linux-wayland-gpu-sandbox.yml` were removed after 2026-11-25. Several benchmark and experiment workflows went too, such as `preflight-benchmark.yml` and `golden-e2e-experiment.yml`. New `rust-native.yml` checks the new native Rust code.
- **Supply-chain & dependency hygiene (`pnpm-workspace.yaml`):**
  - `minimumReleaseAge: 4320` (3-day npm cooldown), explicit `allowBuilds` with inline comments justifying every `true`/`false`, `supportedArchitectures: current` for fast local dev, and **`ignoredOptionalDependencies`** excluding all 8 platform `@anthropic-ai/claude-agent-sdk-*` (~95 MB/platform) bundled CLIs so the user's own CLI override stays mandatory.
  - Repo root allowlist discipline (`pnpmfile: config/pnpmfile.cjs` — *"under `config/` because the repo root only admits allowlisted entries"*).

## 3. Architecture & Runtime Boundaries
- **Largest direct T3 Code rival on GitHub (`161.3k★` vs. `t3code`'s `91.5k★` at 2026-12-07):** Full multi-surface ADE — Electron desktop (`electron-vite`), web client (`vite.web.config.ts`), native mobile (`mobile/`, desktop `v1.4.294` at the 2026-12-07 check), remote daemon (`orcad`), cloud runtime (`cloud/`), native OS addons (`native/windows-*`, `native/journal-file-lock`), and declarative plugin/ACP codegen (`generate:acp-protocol`, `verify:rpc-params-catalog`).
- **PR template (`pull_request_template.md`) enforces 7 disciplined checks:** `ELI5`, `What Changed`, `Why`, `Linked Issue` (*"outside contributor PR without an issue will be ignored"*), `Visual Proof` (before/after tabs, **never committed to git**), `Performance` (CI-enforced), `Risk` (`Low/Medium/High` + revertability), and external-only `AI Disclosure`.

## 4. Velocity, Governance & Scale Stress Signals
- **Blistering velocity:** **50 commits in 1.4 hours** (`2026-12-07 05:44Z` → `07:07Z`; it was 3.2 hours on 2026-11-25). PR and issue numbers reached about **59,000 in under 9 months** (`#59019`). `92%` of commits are conventional. A strong multi-maintainer team does the work (`nwparker` 9,370; `brennanb2025` 4,151; `AmethystLiang` 3,128; `OrcaWin` 3,085; `Jinwoo-H` 2,790; `AmoabaKelvin` 2,091). `nwparker` authored 28 of the last 50 commits, many of them batched multi-ticket fix commits (`STA-*` IDs).
- **Real scale stress signals to watch:**
  - **11,471 open issues at 2026-12-07** (`9,918` on 2026-11-25), even with the `Fixes #` outside-contributor gate. Fresh counts from the same day: `codex` 29,669, `cmux` 14,323, `openclaw` 9,571. That keeps `orca` 3rd highest among those repos.
  - **84% fix/revert commits** in the last 50 (70% on 2026-11-25): heavy, continuous bug-burn across bots, providers, mobile, the updater and Windows, at 1.4 hours per 50 commits.
  - **57 workflows** (down from 67). That is still above the 8–30 CI Goldilocks zone, with 7 dedicated CI cache and runner workflows (`ci-cache-warmup*`, `ci-branch-cache-sweep.yml`, `ci-closed-pr-caches.yml`, `ci-xterm-cache.yml`, `ci-runner-demand.yml`) needed to keep 24-shard unit tests + 3-OS E2E fast.

## 5. Stealable Patterns vs. Anti-Patterns
- **Steal immediately:**
  1. **`"Tests are the exception"` + `pr-test-loc.yml` (zero-checkout `ubuntu-slim` default-branch script):** Stops AI agents from flooding repos with brittle mock/UI unit tests while keeping PR reviewers informed of test-vs-prod LoC ratios safely.
  2. **Mandatory `## Performance` PR section (`pr-description.yml`) + `quadratic-buffer-concat` / `ime-enter-guard` `oxlint` plugins + `no-restricted-imports` for heavy lazy-loaded SDKs.**
  3. **Cached `pnpm check:changed` + hidden-window `ORCA_BACKGROUND_LAUNCH=1` + `pnpm fixtures:shot <id>`** (UI verification without stealing developer focus or booting Electron).
  4. **Shadow-mode diff test selection (`unit-selection-evidence.yml`)** to measure recall empirically before trusting selective CI.
  5. **`ignoredOptionalDependencies` + commented `allowBuilds`** in `pnpm-workspace.yaml` to strip ~95 MB/platform unused SDK CLIs.
- **Watch out for:**
  - At **50 commits / 1.4 hrs** across Desktop + Mobile + Windows native + Cloud, `57` workflows and `11,471` open issues require a full multi-engineer core team and dedicated CI cache/runner maintenance to stay upright.
