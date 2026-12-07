# gstack (`garrytan/gstack`)

- **Snapshot (refreshed 2026-12-07):** `142,749★` · `21,250` forks · **`49` open issues** · `MIT` · Hyper-active (created Mar 11, 2026; pushed 2026-12-07)
- **Primary Stack:** **50.9 MB TypeScript** + 2.4 MB Shell + 1.5 MB Go Template + 0.6 MB JS + Swift/C; Bun `1.4.2+`, TypeScript 7 (`7.0.2`), Playwright + Aside browser integration, compiled standalone CLIs (`browse`, `make-pdf`), Chrome extension. The Docker CSO security scanners were removed with `/cso` after 2026-11-25.
- **Data source:** [`data/chunk-06/garrytan__gstack.json`](../../data/chunk-06/garrytan__gstack.json)
- **Monthly refresh (2026-12-07):** (1) The `/cso` security-audit skill was removed in `2fae1d78` on 2026-11-25 at 21:59 UK time, after the snapshot. The commit says *"since a plain audit request finds more"*. Its root `cso/` folder and four `cso-*` image/runtime workflows went with it, which takes CI from `38` to `36` YAML workflows. (2) On 2026-12-01 the README became a short 17 KB front door (it was 43 KB). Commit `d844e2b3` removed the *"No gain in fix rate"* bullet. The 58 vs. 61/99 result is still published in `docs/ON_THE_LOC_CONTROVERSY.md` and in `garrytan/gstack-evals`. The README now leads with a planted-bug review-panel result. (3) The repo description changed from *"Garry Tan's exact Claude Code setup: 23 opinionated tools"* to *"Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence"*. Default installs are now "Core-10" skill packs (`#4995`).

## 1. Agent Instruction & Docs Hygiene
- **The most honest empirical self-eval in the entire 36-repo study (quoted from `README.md` as of 2026-11-25; removed from the README on 2026-12-01, still in `docs/ON_THE_LOC_CONTROVERSY.md` and `gstack-evals`):**
  > *"What it doesn't do: make your agent fix more bugs. In a November 2026 test on 100 everyday GitHub bugs and features, Claude Opus 5.5 fixed 58 with gstack installed and 61 of 99 without it (one task didn't score). So gstack gave no gain, and the test rules out a gain bigger than about 2 points on those tasks. On 60 security fixes, both fixed 29. Use gstack for the workflow, the reviews, the shipping steps and the safety guards, not for a higher fix rate."*
- **Heavy, deeply battle-scarred agent instructions:** Separate `AGENTS.md` (**18.7 KB / 278 lines** listing 60+ skills + a massive 9-point `Validation discipline`) AND `CLAUDE.md` (**35.4 KB / 626 lines**!) plus an 88.5 KB `CONTRIBUTING.md` and **93 `docs/`** — powerful operational rigor, but heavy token weight and split across two large root instruction files.
- **Template-generated `SKILL.md` discipline:** `SKILL.md` files are compiled from `.tmpl` sources (`bun run gen:skill-docs`), never edited directly; merge conflicts must be resolved on `.tmpl` and regenerated.
- **Built-in operational self-learning:** Sessions log failures/quirks to `~/.gstack/projects/{slug}/learnings.jsonl` and surface them automatically (`/learn`).

## 2. Mechanical Gates & Quality Control
- **36 GitHub Actions workflows at 2026-12-07** (38 on 2026-11-25). That is far heavier than a "just Markdown" repo because gstack is actually a 51 MB TypeScript browser/PDF/eval platform. New since the snapshot: `ci-audit-weekly.yml`, a Monday runner-minute alarm and runtime diagnosis, and `receipt-count.yml`.
  1. **Strict prompt & catalog token budgets:** `test/catalog-budget.test.ts` caps the always-loaded skill catalog at `2,292` token-equivalents; `test/context-budget-ratchet.test.ts` pins per-skill token ceilings against `test/fixtures/context-budget.json`.
  2. **Egress receipts enforced in CI (`test/egress-receipt-wiring.test.ts`):** Every off-machine send (`curl`, `git`, TS network calls) must write a local receipt *before* sending — CI fails on any unreceipted new network sink!
  3. **Scientific paid-eval discipline (`eval-sweep.yml`, `evals.yml`, `evals-periodic.yml`):**
     - Pre-registered trial counts before running (`rule`: 1 trial; `behavior`: 3-trial panel, pass ≥2/3; `judge`: 3-sample median) — *"Never add trials, samples or dispatches after seeing a result."*
     - Hard **$150/week USD spend cap** shared across 7 days of sweeps, digest-pinned GHCR CI images, diff-selected paid PR probes (`touchfiles.ts`), and detached SIGTERM-proof runners (`eval:bg:pr`).
  4. **Strict security & hygiene checks:** `typecheck:test` shrink-only ratchet, `test/spawnsync-timeout-tripwire.test.ts`, `bun run slop:diff`, digest-pinned `actionlint` Docker image (no repointable tags), `osv-scanner.yml`, `dependency-review.yml`, and `mutation-report.yml`. The fail-closed attested CSO runtime promotions (`cso-runtime-promote.yml`) cited on 2026-11-25 were removed along with `/cso`.
  5. **Test-value bar (`docs/test-value-bar.md`):** Explicitly bans brittle prose-pinning tests on skill wording unless software parses the exact bytes or a recorded eval proves the wording matters. It is enforced in practice: `#5158` on 2026-12-07 removed *"292 brittle prose-pin and default-getter tests"*.

## 3. Architectural Bets & Craft
- **Role-based startup factory + real browser/PDF binaries:** Pairs 60+ specialist slash commands (`/office-hours`, `/plan-ceo-review`, `/plan-eng-review`, `/review`, `/qa`, `/gstack-ship`, `/careful`, `/freeze`, `/guard`; `/cso` was removed after 2026-11-25) with real compiled Bun binaries (`browse`, `make-pdf`), Aside browser automation with bundled headless fallback, and a Chrome extension.
- **Release channels (`stable` vs. `main`):** Defaults new installs to tagged `stable` releases (Mon/Thu) rather than raw `main`, while contributors and crew follow `main`.
- **Platform-agnostic project discovery:** Skills forbid hardcoding framework commands; they read project `CLAUDE.md`, ask once if missing, and persist the answer.

## 4. Commit, PR & Maintenance Reality
- **High-intensity solo-founder + AI factory:** **50 commits in 35.5 hours (~1.5 days)** (`2026-12-05` to `2026-12-07`, PR `#5,167`). **0% conventional** (plain descriptive sentences enforced by `plain-title.yml`), **100% AI signal**, 18% fix/revert. **`garrytan` authored 50 of the last 50 commits** (1,677 all-time; next highest contributor has 17).
- Remarkably clean tracker: only **`49` open issues** at **142.7k★** (about 2,900 stars per open issue).

## 5. Steal vs. Avoid
- **Steal:**
  1. **Radical benchmark honesty**: test your own skill pack head-to-head against bare models and publish when the fix rate shows zero lift (58 vs. 61/99). Since 2026-12-01 that result is in `docs/` and `gstack-evals`, not the README front page.
  2. **Prompt & catalog token-budget ratchets** (`catalog-budget.test.ts` + `context-budget-ratchet.test.ts`) so skills don't silently bloat context windows.
  3. **Pre-registered eval statistics + hard weekly USD spend caps** (`$150/wk`, 3-trial behavioral panels, median-of-3 judges, no p-hacking retries).
  4. **Mandatory egress receipts (`egress-receipt-wiring.test.ts`)** for any tool/agent making outbound network calls.
  5. **Digest-pinned third-party Docker images in CI** (`actionlint@sha256:...`) and **`test-value-bar`** banning fragile prose-pinning tests.
- **Avoid:**
  1. **Splitting 54 KB of instructions across separate `AGENTS.md` (18.6 KB) and `CLAUDE.md` (35.5 KB)** — consolidate into one lean router + focused reference docs.
  2. **Assuming 60+ skills improve raw coding accuracy** — use skills for review, QA, safety guards, and shipping workflows, not as a substitute for model capability or repo lint/test gates.
