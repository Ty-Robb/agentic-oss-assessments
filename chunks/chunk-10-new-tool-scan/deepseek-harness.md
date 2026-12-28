# DeepSeek Harness (`deepseek-ai/deepseek-harness`)

- **Snapshot:** `301,401★` · `37,984` forks · `0` open issues (GitHub's count includes open PRs; the repo has issues disabled, see below) · `MIT` · Very active (created 2026-08-13; pushed 2026-12-26)
- **Primary Stack:** **~97.6 MB TypeScript** in a pnpm monorepo (`packages/<group>/<pkg>` published as `@deepseek-ai/dsh-<pkg>`), plus a vendored Cordis plugin framework in `vendor/`, a Python SDK (`python/`), native addons (`native/`), and CLI, Web and Electron desktop apps (`apps/`). Lint is type-aware oxlint; tests run on Vitest.
- **Data source:** [`data/chunk-10/deepseek-ai__deepseek-harness.json`](../../data/chunk-10/deepseek-ai__deepseek-harness.json) (collected 2026-12-28 with `scripts/collect_chunk.py`)
- **Why it is here:** DeepSeek AI's open-source agent harness (`dsh`), which describes itself as *"an all-plugin Cordis agent harness"* built on an *"everything-is-a-plugin"* architecture. It was created in August, but it drew a 229-point Ask HN discussion this week ([*Ask HN: What is your experience with DeepSeek harness?*](https://news.ycombinator.com/item?id=51021542), 2026-12-23). At 301,401★ it is larger than any entry already in the study. It is a lab-owned flagship harness, so it sits beside `openai/codex`, `google-gemini/gemini-cli` and `mistralai/mistral-vibe` in the Chunk 2 theme.

## 1. Agent Instruction & Docs Hygiene
- **A long root file that routes to deeper docs:** `AGENTS.md` (129 lines, 16,437 bytes) opens by pointing to `docs/architecture.md`, `docs/AGENTS.md`, the *DSH Core Guidelines* and `docs/defensive-patterns/`. It then gives a layout map, the main commands, and dense conventions (package naming, ESM rules, *"Registrations are effects"*, typed events, session-format versioning). The stored excerpt is cut at 12,000 characters, so the rest of the file was not read.
- **`CLAUDE.md` is identical to `AGENTS.md`:** the two stored excerpts match byte for byte, and `CLAUDE.md` even starts with the heading `# AGENTS.md`.
- **Progressive disclosure through skills:** `.agents/` holds `notes/` and `skills/`, with **23 skills** such as `dsh-pre-push-checks`, `dsh-code-review`, `dsh-pr-description`, `dsh-merging-stacked-prs` and `dsh-create-upgrade-guide`. `.claude/` holds `skills` too.
- **A very large docs surface:** `docs/` has **74 entries**, mostly triplicated in English, Chinese and an `.i18n.yaml` pairing file, plus `cookbook/`, `postmortem/`, `core-guidelines/` and `defensive-patterns/`. There is also a VitePress `website/`.
- **Evidence discipline for agents:** the file says *"report only commands run"*, *"Never default to the full suite"*, and, for sandbox failures, *"Require sandbox evidence; never bypass test failures or the product sandbox."*

## 2. Mechanical Gates & Quality Control
- **47 YAML workflows**, well above the 8–30 band the study tracks. They cover CI on Linux, Windows and Python, e2e, packaging for desktop platforms, releases, docs, plugin compatibility, PR checks on base and head branches, issue policy and lifecycle, stale PRs, and three `weighted-approval` workflows.
- **Type-aware lint with documented exceptions:** `.oxlintrc.json` (424 lines) turns on `typeAware` and `reportUnusedDisableDirectives: "warn"`, and switches the `correctness` category off in favour of explicit rule lists. Its ignore list explains each exclusion in a comment (vendored code, generated files, fixtures outside a TypeScript program).
- **Duplication and hygiene gates:** `pnpm run duplication` runs `jscpd` over `packages` and `scripts`, and `pnpm run hygiene` runs publint plus workspace and dependency checks.
- **Layered tests:** unit tests with a coverage gate (`test:coverage`, sharded), keyless recorded-session replay (`test:snapshot`), expected-output snapshots, e2e, web stress and performance configs, and benchmark gates (`benchmarks/`, `BENCHMARK.md`).
- **CI split by platform, with automatic retries:** `ci-python.yml` explains that Python lanes are separate *"so a slow runtime build does not keep the other CI runs in progress"*, and that branch protection requires each platform's verdict. `ci-master-retry.yml` reruns only the failed jobs of a failed `master` run, at most twice, and checks that no other rerun has started first. Actions are pinned by commit SHA.
- **PR policy from the trusted branch:** `issue-policy.yml` checks out the default branch's policy and validates pull requests with it.

## 3. Architectural Bets & Craft
- **Everything is a plugin:** the harness, CLI, Web UI and desktop app are composed from Cordis plugins, and the community is pointed at the `dsh-plugin` topic to publish its own.
- **Many packages, one workspace:** the workspace spans `vendor/*`, `packages/*/*`, `native/system`, `apps/*` and `website`. Separate TypeScript configs exist for host, client and Node.
- **Pre-stable by declaration:** the README says it is in *developer preview* and *"THERE WILL BE COMPATIBILITY-BREAKING CHANGES."* `AGENTS.md` requires an upgrade-guide entry for each externally visible breaking change and forbids moving or deleting committed session-format generations.

## 4. Commit, PR & Maintenance Reality
- **High velocity:** the last 50 commits span **about 3.2 days** (2026-12-23 11:25 → 2026-12-26 15:42 UTC), with PR numbers around #11,230–#11,262. The repository has about 32,900 commits in total.
- **60% conventional commits and 8% fix/revert** by prefix in the last 50. Seven of the 20 sampled subjects are merge commits. **0% AI co-author signal.**
- **Concentrated recently, broad overall:** `imccyu` authored 43 of the last 50 commits, many of them merges. By total contributions the top authors are `tianyicui` (7,108), `LegGasai` (4,329) and `imccyu` (3,033), with seven more above 700.
- **Closed to outside code:** `CONTRIBUTING.md` says *"We are sorry that we cannot accept external pull requests at the moment"* and sends feedback to GitHub Discussions. The API reports issues as disabled.
- **Frequent prereleases:** five releases between 2026-12-23 and 2026-12-26, from `dsh-v0.3.0-rc.5` to `dsh-v0.4.0-rc.1`.

## 5. Steal vs. Avoid
- **Steal:**
  1. **Procedural skills instead of a longer rule book**, with named skills for pre-push checks, PR descriptions and stacked-PR merges that the root file links to.
  2. **Retrying only the failed jobs of a `master` CI run**, with guards against racing a manual rerun.
  3. **Comments on every lint ignore entry** explaining why that path is excluded, and a rule that agents report only the checks they actually ran.
- **Avoid:**
  1. **47 workflows** plus a duplicated `CLAUDE.md`, which is a lot of CI and instruction surface to keep consistent.
  2. **Reading community health from stars alone:** outside pull requests are not accepted and issues are disabled, so contribution happens in Discussions and plugin repos.
