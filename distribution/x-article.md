# Stop Lecturing Agents in `AGENTS.md`. Make the Linter Reject Them.

*Primary-source engineering teardown of **38 public AI coding, harness, orchestration, and skill-stack entries**. The **3,062,987 combined stars** come from 37 standalone repos: the original 35 captured on **2026-11-25** (3,040,947) plus `qm` and `mistral-vibe` captured on **2026-12-07** (22,040). Codex (`gpt-6.2-astra`), Claude (`claude-opus-5-5`), and Grok (`grok-4.7`) cross-checked the original 35 entries before the path-scoped `cursor/plugins/pstack` assessment was added on 2026-11-26. `qm` and `mistral-vibe` were added later and did not get that review. Ten entries were re-checked on 2026-12-07 because their evidence changed; those figures are marked below.*

*Cohort: `t3code`, `stablyai/orca`, `openclaw`, `opencode`, `pi`, `codex`, `gemini-cli`, `OpenHands`, `cline`, `goose`, `paperclip`, `paseo`, `happy`, `cmux`, `Paradev`, `emdash`, `oh-my-openagent`, `beads`, `symphony`, `bolt.diy`, `claude-squad`, `costrict`, `1code`, `vibe-kanban`, `Roo-Code`, `mattpocock/skills`, `mattpocock/sandcastle`, `obra/superpowers`, `github/spec-kit`, `garrytan/gstack`, `Fission-AI/OpenSpec`, `gsd-build/get-shit-done`, `bmad-code-org/BMAD-METHOD`, `backnotprop/pstack`, `michael-denyer/pstack-claude`, `cursor/plugins/pstack` (path-scoped #36, stars excluded), `yc-software/qm`, and `mistralai/mistral-vibe`.*

---

Most advice on running AI coding agents comes from toy demos or vendor blogs.

I pulled GitHub API snapshots for **38 public entries** and inspected their `AGENTS.md` and `CLAUDE.md` files, custom lint plugins, YAML workflows, `pnpm-workspace.yaml` settings, PR templates, and commit histories. Of those entries, 36 are OSI open-source. `oh-my-openagent` is source-available, and `cmux` uses BSL for some server directories.

Four of the 37 standalone repos have archived or begun sunsetting. Meanwhile, repos like `openclaw` (50 commits in 2.3 hrs), `stablyai/orca` (50 commits in 1.4 hrs on 2026-12-07; 3.2 hrs on Nov 25), and `t3code` (50 commits in 7.0 hrs) are moving at extreme commit volume — and dealing with the real maintenance trade-offs that come with it (`orca`'s last 50 commits are 84% fix/revert with 11,471 open items on 2026-12-07; 70% and 9,918 on Nov 25).

Here are the patterns that held up under primary-source inspection — along with the counter-examples and caveats.

---

## 1. Four Repos Archived or Sunset — For Four Distinct Reasons

Launch stars did not insulate a single one of them:

- **`21st-dev/1code` (5.6k★ — archived; 7 weeks creation-to-last-push):** Operated as a one-way public mirror (`sync-to-public.sh`) with zero public CI workflows, zero linter, zero tests, dual lockfiles (`bun.lock` + `bun.lockb`), and a `CLAUDE.md` still listing shipped features as "Planned WIP."
- **`BloopAI/vibe-kanban` (28.8k★ — sunsetting per README):** Genuine systems craft (`ts-rs` codegen checks, `sqlx` offline verification, `clippy -D warnings`), carrying 30 Rust crates, ElectricSQL, a WebRTC relay, Tauri, and Rust nightly on a small core team.
- **`RooCodeInc/Roo-Code` (24.2k★ — archived May 2026):** Stayed coupled to a VS Code extension while surviving peers (`Cline`, `OpenHands`, `Goose`) decoupled into standalone SDKs and multi-surface ACP control planes.
- **`gsd-build/get-shit-done` (64.1k★ — archived May 2026):** A security and governance event, not feature sprawl — commit `126b6b9e` warned the repository *"appears compromised"* and README redirected users to `open-gsd/gsd-core`. Prompt and skill repos carry the exact same supply-chain blast radius as code packages.

---

## 2. Keep `AGENTS.md` Short and Incident-Cited — Move Repeated Bugs Into the Linter

Large instruction files don't automatically stall a team (`oh-my-openagent` has a 70.8 KB `AGENTS.md` with a 3-month-stale header and still landed 50 commits in 19.2 hrs; `gstack` splits 54 KB across `AGENTS.md` and `CLAUDE.md`), and Rust-first `codex` ships with no root `AGENTS.md` at all.

Still, the cleanest TypeScript codebases treat `AGENTS.md` as a **check command, trap list, and router**:

- **`openclaw/openclaw` (395.2k★):** Hard-caps `AGENTS.md` under **20,000 characters** with one strict governance rule. It read ***"A new rule cites an incident"*** on Nov 25; by 2026-12-07 it reads ***"Cite a new rule's motivating PR, issue or commit in the PR body, not the rule."*** Adds *"Choose good compromises"* (prefer an idempotency key, one check, and retry over speculative machinery).
- **`bmad-code-org/BMAD-METHOD` (55.7k★):** Keeps a crisp `AGENTS.md` (42 lines on 2026-12-07): ***"Length and ambiguity are paid on every run... Prefer deleting an instruction to hedging it."***
- **`getpaseo/paseo` (25.3k★):** Enforces a **`Doc voice`** rule banning LLM prose clichés (`"It's not X, it's Y"`, `"robust"`, `"seamless"`, `"and that matters"`) and requiring agents to integrate doc edits rather than appending paragraphs.
- **`manaflow-ai/cmux` (29.0k★) & `paperclipai/paperclip` (116.9k★):** `cmux` keeps a compact **`REVIEW.md`** of real recurring PR catches; `paperclip` stores domain rules in `grep`-indexed `rules/*.mdc`; `orca` puts deep reference docs under `docs/agents-md-refs/`.
- **Single source of truth:** Put a **1-line `@AGENTS.md` include** in `CLAUDE.md` (`t3code`, `Paradev`, `emdash`, `beads`). It avoids symlink breakage on Windows and stops copy-pasted duplicates from drifting.

Once an agent makes the same mistake twice, the strongest teams **turn it into a hard lint error with baselines:**

- **`mattpocock/sandcastle` (9.3k★, 2.6 MB TS):** Enables 5 `oxlint` categories (`correctness`, `suspicious`, `pedantic`, `perf`, `style` = `"error"`, leaving `restriction`/`nursery` off) with type-aware `oxlint-tsgolint`, bans `Effect.run*` outside entry points, tests `GLOSSARY.md` ↔ `docs/guide/` ↔ `README.md` in Vitest (`tests/docs-guide.test.ts`), and runs an **automated shrink-only ratchet PR bot (`lint-shrink.yml`)** on every push to `main` that lowers lint/typecheck baselines automatically.
- **`stablyai/orca` (137.8k★, 143.7 MB TS):** Ships 5 surgical `oxlint` plugins (`quadratic-buffer-concat.mjs`, `ime-enter-guard.mjs`, `app-store-performance.mjs`, `anti-slop-prefilter.mjs`, `renderer-scrollbar-style.mjs`), bans eager value-imports of `@linear/sdk` (~2.6 MB CJS), and runs `main-blocking-work.yml` to ratchet Electron main-process sync spawns.
- **`anomalyco/opencode` (229.1k★):** Custom `anti-slop` `oxlint` plugins + unit-tested `ast-grep` rules (`no-widen-then-assert`, `no-module-mocking`).
- **`Paradev` / `emdash` / `paseo`:** Domain `noRestrictedImports` (banning sync subprocesses and cross-tenant queries), `respectEslintDisableDirectives: false` (no silent `eslint-disable` escapes), sole-writer DB table bans, and per-file, per-API allowlists (`paseo/no-sync-io`).

---

## 3. The Open-Issue Stress Test (And Its Caveats)

When anyone can prompt an agent to open a PR in 90 seconds, open-by-default trackers accumulate massive backlogs. Note two important caveats on the numbers below: GitHub's `open_issues_count` combines **open issues and open PRs**, and company backing/user base varies hugely across these projects:

*[Embed Image: `01-open-issue-stress-test.png`]*

- **`openai/codex`** (136.4k★, open tracker + large paid user base): **28,619** open issues + PRs
- **`manaflow-ai/cmux`** (29.0k★, autonomous agent factory): **11,218**
- **`stablyai/orca`** (137.8k★, `Fixes #` gate for outsiders): **9,918**
- **`openclaw/openclaw`** (395.2k★, 20-PR author cap + bot sweepers): **9,182**
- **`pingdotgg/t3code`** (78.8k★, `VOUCHED.td` + PR limits): **3,681**
- **`aaif-goose/goose`** (57.0k★, `Ready`-board gate): **512**
- **`obra/superpowers`** (326.5k★, maintainer-reported *"94% PR rejection rate"* near the top of `AGENTS.md`, line 7): **372**
- **`earendil-works/pi`** (123.8k★, default-closed `lgtmi`/`lgtm` auto-close): **307**

*2026-12-07 re-check:* the top four kept their order (`codex` 29,669, `cmux` 14,323, `orca` 11,471, `openclaw` 9,571). `cmux` grew fastest, by 28% in 12 days. The list above and the chart use the Nov 25 figures.

`codex` had **93.2×** as many open items as `pi` at collection — though `pi`'s 307 is partly true by construction because unapproved items are auto-closed on arrival (which trades away public bug discoverability). Counter-example inside our own cohort: `paseo` (`25.3k★`, `2,203` open) runs *"PRs closed by default"* yet carries more open items per star than open-tracker `opencode`.

Still, `paseo`'s `CONTRIBUTING.md` nails the modern maintainer constraint:

> *"I can prompt an agent to write code just as you can. The bottlenecks are choosing what to build, shaping it, verifying its behavior, and taking responsibility for its maintenance."*

---

## 4. The Fastest Desktop Agent Repo Tells Agents to Stop Writing Tests

Left alone, coding agents fail verification in two opposite ways: they pad PRs with brittle mock/UI unit tests, or they weaken assertions and treat skipped CI jobs as green coverage.

Combining four repos resolves both:

1. **Test selectively (`stablyai/orca`).** Its `AGENTS.md` says **"Tests are the exception."** Prove behavior by running the real app or CLI. Commit automated tests for costly silent regressions such as parser, security, persistence, concurrency, or cross-platform failures. Delete low-value UI and mock tests you touch. The zero-checkout **`pr-test-loc.yml`** workflow uses free `ubuntu-slim` runners, fetches trusted scripts from `default_branch`, and posts a test-versus-production line count. Orca also requires a **`## Performance`** PR section (`"None, because ..."` allowed) and runs diff-based test selection in shadow mode (`unit-selection-evidence.yml`) against a 24-shard suite.
2. **Keep grading independent (`OpenHands`):** `verify-skill-isolation.yml` fails CI if a PR changes both production code and `.agents/skills/verify-*/`. `stryker-diff.mjs` runs mutation testing on changed production TypeScript files.
3. **Treat self-run QA as disclosure, not proof (`cmux`, `oh-my-openagent`, `beads`):** Require **`### Observed / Not run`** in PR bodies, keep local QA captures gitignored (`.omo/evidence/` + `sha256sum` + CI audit failing if tracked), verify filtered tests ran >0 subtests, and answer `NOT_ENOUGH_INFO` when evidence runs out.
4. **Ban fragile source-grep tests (`gstack`, `gsd`):** `gstack`'s `test-value-bar` and `gsd`'s `lint-no-source-grep.cjs` reject tests that merely regex source strings instead of executing behavior.

---

## 5. Match CI Workflow Count to Team Size

**16 of the 38 entries** have **8–30 YAML workflows**. The count includes `.yml` and `.yaml` files under `.github/workflows/`. The path-scoped `cursor/plugins/pstack` entry has zero path-local workflows.

*[Embed Image: `02-ci-goldilocks-zone.png`]*

- **Under-gated (`0–1` YAML workflows):** `1code` (`0`, one-way mirror) went quiet after 7 weeks. `slopus/happy` (`1`) bans extra Actions to control cost and works only because a tight 2-person core ships directly to `main`. `superpowers` (`0`) relies on an external CLI eval lab.
- **Lean high-signal range (`8–30` YAML workflows):** `sandcastle` (8), `qm` (9), `paseo` (12), `pi` (16), `spec-kit` (19), `Paradev` (22), `opencode` (24; it was 21 on Nov 25), `OpenHands` (25), `codex` (28), `t3code` (29); `emdash` runs 7 and `mistral-vibe` runs 4.
- **Heavy CI stacks (`38–231` YAML workflows):** Larger backed teams sustain more (`gstack` 38, `gemini-cli` 47, `orca` 67 with 6 cache-warmup/runner workflows, `openclaw` 133). At the extreme, `cmux` carried **231** YAML workflows on Nov 25 — and **17 of its 20 stored Nov 25 commits** (~85%, by a single author on one day) touched CI, runners, or release automation. *2026-12-07 re-check:* `cmux` is at **247**, `openclaw` 134, `orca` 57 (it cut 10, including its Windows crash and update survival suites) and `gstack` 36. About 12 of the 20 newest `cmux` commits are CI, runner or nightly work.

The winning CI formula for a small/mid team:
- **Path-filtered jobs** paired with **one `if: always()` `CI required` aggregator** (`codex`, `t3code`) that fails on `failure`/`cancelled` and treats `skipped` as pass *only* when path filters caused it.
- **One cached diff-scoped local check** (`pnpm check:changed` / `pnpm verify`) paired with `orca`'s rule: *"A pass is cached, so don't rerun it 'to be sure', and don't also run `pnpm tc`, `pnpm lint`, or the full suite."*

---

## 6. What 11 Agent Skill & Workflow Stacks Taught Us

Chunk 6 covers 11 skill, spec, and sandbox entries. The 10 standalone repos account for **1.17M stars**. The path-scoped `cursor/plugins/pstack` assessment adds no stars to that total.

**`garrytan/gstack` (142.6k★, 45.1 MB TS, 38 YAML workflows on Nov 25; 50.9 MB and 36 on 2026-12-07)** ran a 100-task GitHub bug/feature benchmark on Opus 5.5 and published it in its own `README.md`. Since 2026-12-01 the write-up lives in `docs/` and `gstack-evals`, not the README:
- **58% (58/100) solved with `gstack`** vs. **61.6% (61/99, one unscored) without it** (and **29/60 in each arm** on security fixes).
- Its own conclusion: ***"Use gstack for the workflow, the reviews, the shipping steps and the safety guards, not for a higher fix rate."***

That is one model and one vendor's benchmark — not proof for every skill stack — but the durable takeaways from Chunk 6 are mechanical:

- **`mattpocock/skills` (332.8k★):** Explicitly critiques heavy process-owning stacks (GSD, BMAD, Spec-Kit), organizes composable skills in a 5-bucket lifecycle, validates every `SKILL.md` with the installer's exact YAML parser, enforces **fresh context windows for subagent-dispatching skills** (Codex forks parent context by default), and sets **both** `disable-model-invocation: true` (Claude) and `agents/openai.yaml` `allow_implicit_invocation: false` (Codex).
- **`gstack` (142.6k★):** `.tmpl` → `SKILL.md` codegen, **`catalog-budget.test.ts` (`2,292`-token cap)**, **`test/egress-receipt-wiring.test.ts`** (mandatory local receipt before outbound fetch), and `$150/wk`-capped pre-registered eval sweeps.
- **`pstack` (Lauren Tan / `poteto` at Cursor):** Upstream `cursor/plugins/pstack` and its `backnotprop/pstack` mirror ship the TLA+ statechart corpus and `/create-formal-verification-skill`. Upstream added Lean 4 proof compilation to `/statechart` on 2026-11-29 (11 `.lean` files, about 61 KB), and the mirror inherited it, so Lean is no longer a `pstack-claude`-only feature. What stays port-only is the `WatchPoll.lean` model and `PiScheduler.tla` in `michael-denyer/pstack-claude`. That port also tracks declared forks in `tools/forks.json` and hardens `watch-pr` against prompt injection.
- **`github/spec-kit` (151.4k★, 19 YAML workflows):** Pioneers firewall-sandboxed **GitHub Agentic Workflows (`gh-aw`)** compiled `.md` → `.lock.yml`.
- **`Fission-AI/OpenSpec` (75.7k★, 4 YAML workflows):** Enforces CLI cold-start module budgets (`startup-modules.test.ts`) and npm OIDC trusted publishing.

---

## 7. Small Config Wins That Pay Off Immediately

1. **Supply-chain cooldown + dated sweeper (`codex`, `openclaw`, `orca`, `OpenSpec`, `paseo`):**
   ```yaml
   # pnpm-workspace.yaml
   minimumReleaseAge: 4320       # 3d (orca) or 10080 for 7d (codex/openclaw)
   minimumReleaseAgeStrict: true
   blockExoticSubdeps: true
   allowBuilds:
     esbuild: true               # comment every single true/false entry
   ```
   Pair with dated expiry comments + a sweeper workflow (`openclaw`), `lockfile-lint` (`paseo`), GHSA overrides in `pnpm-workspace.yaml` (`OpenSpec`), and `ignoredOptionalDependencies` if your dependencies bundle unused ~95 MB/platform CLIs (`orca`).
2. **Shrink-only lint/typecheck ratchet bot (`mattpocock/sandcastle`):** `lint-shrink.yml` tightens committed lint/typecheck baselines on `main` automatically — keep it off coverage floors so it never fights deleting low-value tests.
3. **Trigger-gated infra proofs:** `lock_timeout = '5s'` migrations (`Paradev`), real Postgres CI `pg_dump`/restore (`paperclip`), prod Docker `curl` smoke test (`bolt.diy`), real `bwrap` sandbox CI (`sandcastle`), `prefix-stability.test.ts` (`openclaw`), and `eval-gate` environment-approved behavioral evals (`gemini-cli`: 38 `*.eval.ts` files).
4. **Multi-agent machine safety (`pi`, `paseo`, `orca`, `oh-my-openagent`, `happy`):** Ban `git add -A`/`stash`/`reset --hard`, isolate checkout `.dev/` homes, run hidden-window Electron CDP (`ORCA_BACKGROUND_LAUNCH=1`), guard `$HOME` in meta-tests, and release only from clean `main == origin/main` (`happy` learned this after a stale-worktree preview OTA rolled back 4 fixes on preview phones).

---

## Added 2026-12-07: Two New Entries (Chunk 7)

The weekly scan added two repos that did not get the three-model review:

- **`yc-software/qm` (16.5k★, MIT, 9 YAML workflows):** A Slack-and-web team harness. Its `wall-of-shame.yml` fails a PR until the description reports a verdict for each of 21 review lenses, and its CI selects the tests a change can reach and reuses the exact tested tree. Caveat: a 16.7 KB instruction file duplicated as `AGENTS.md` and `CLAUDE.md`, and 1,197 open issues and PRs.
- **`mistralai/mistral-vibe` (5.6k★, Apache-2.0, 4 YAML workflows):** A lab-owned terminal agent whose 74-line `AGENTS.md` is mainly an ADR routing table, with domain rules pushed into `.agents/skills/`. Caveat: the public history is release-squashed and it takes no community PRs.

---

## 8. The Week 1 Patch (Harmonized So Gates Never Fight Each Other)

*[Embed Image: `03-six-changes-this-week.png`]*

1. **Open `AGENTS.md` with one cached diff-scoped check command**, add a 1-line `@AGENTS.md` include in `CLAUDE.md`, and include `Doc voice`, *"Choose good compromises"*, multi-agent Git safety, and `orca`'s **`"Tests are the exception"`** rule.
2. **Tell agents not to re-run the full suite** once the cached diff-scoped check passes.
3. **Add `### Observed / Not run` + `## Performance` (`"None, because ..."` allowed)** to your PR template, plus a CI guard rejecting tracked QA/scratch files.
4. **Seed `REVIEW.md` from real PR history** (skip if you don't have history yet).
5. **In Week 2, commit baselines first**, turn 3–5 real review catches into hard lint errors with per-file allowlists, add a lint/typecheck-only shrink bot, and wire one explicit `if: always()` `CI required` aggregator + zero-checkout `pr-test-loc`.
6. **Keep Week 3 strictly trigger-gated:** add dependency cooldowns, DB dump/restore, `prefix-stability`, `verify-skill-isolation` (`.agents/skills/verify-*/`), or dual Claude+Codex skill checks only when your repo actually triggers them.

---

*Not covered in this 38-repo study (candidates for a future chunk): Aider, Zed (originator of ACP), Kilo Code, Continue, SWE-bench/SWE-agent, and non-agent AI-governance pioneers (Ghostty, curl). All 38 raw JSON snapshots, assessments, and the 3-model review log live in `Ty-Robb/agentic-oss-assessments` (MIT) and at `https://agentic-oss-site.vercel.app`.*
