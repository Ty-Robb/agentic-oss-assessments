# HarnessRouter (`HarnessRouter/harnessrouter`)

- **Snapshot:** `4,712★` · `531` forks · `62` open issues (GitHub's count includes open PRs) · `Apache-2.0` · Very active (created 2026-08-09; pushed 2026-12-21)
- **Primary Stack:** **~11.6 MB Python** (gateway and runner) plus ~4.0 MB TypeScript (console UI), with CSS, HTML, JavaScript, Shell and Dockerfiles. Ships as one Docker image (`harnessrouter/harnessrouter`).
- **Data source:** [`data/chunk-09/HarnessRouter__harnessrouter.json`](../../data/chunk-09/HarnessRouter__harnessrouter.json) (collected 2026-12-21 with `scripts/collect_chunk.py`)
- **Why it is here:** It is the self-hosted Community Edition of *"the unified interface for agent harnesses"*: one OpenAI Responses-compatible API in front of *"35 harness bases today"*, including Codex, Claude Code, Hermes, Pi, OpenCode, Gemini CLI, Mistral Vibe and fx. It implements the Unified Harness Protocol (UHP), which it calls an open standard. It is infrastructure around harnesses rather than a harness, closest to the Chunk 4 orchestration theme, and it is a way to compare the harnesses already in the study.

## 1. Agent Instruction & Docs Hygiene
- **No agent instruction file:** There is no root `AGENTS.md` or `CLAUDE.md`, and no `.agents/`, `.claude/` or `.cursor/` directory.
- **Contributor rules in `CONTRIBUTING.md`** (129 lines, 5,074 bytes). For harness support it says: *"A harness that answers is not a harness that works."* A change is measured with *"five scenarios per harness and model, plus a custom harness carrying its own skill and tool policy, judged by rules that are enforced in code rather than by eye."* Substantial changes need an issue first (*"describe before you build"*).
- **A fixed bug-fix PR template:** Bug-fix PRs must use four headings (*The bug*, *Expected behavior*, *The fix*, *Verification*), and *"A reviewer reads this before the diff and repeats the verification before merging."*
- **Protocol governance:** Changes to UHP go through a UHP Enhancement Proposal (issue labelled `uep`), and *"An accepted UEP ships as one pull request that updates the specification, the schema, the reference implementation, a conformance test, and the changelog together."*
- **Docs as measurement records:** `docs/` has **19 entries**, including `harness-verification.md`, `support-matrix.md` with `support-matrix-results.json`, `benchmark.md` with `benchmark-results.json`, and `memories-matrix.md`. The README itself is 433 lines and 24,684 bytes, mostly screenshots, quickstart and calls to star the repo.

## 2. Mechanical Gates & Quality Control
- **9 YAML workflows:** `tests.yml`, `conformance-measure.yml`, `conformance-remeasure.yml`, `oss-scanner.yml`, `open-pr.yml`, `release.yml`, `retag-latest.yml`, `readme-stars.yml` and `hub-cleanup.yml`.
- **`tests.yml` was added because nothing ran the tests on PRs:** Its header says *"until now nothing did: `release.yml` gates what ships, but the tests… only ran when someone remembered to run them."* It runs one job per suite (gateway, runner, console, conformance, and more) so a contributor can see which area broke.
- **Gates that check the gates:** The install-pin check runs its own self-test first, *"so a check that can no longer fail fails here."* It rejects `releases/latest`, unpinned npm or pip installs and `curl | sh` in what a fresh volume installs. The media tests install ffmpeg because without it they *"silently skip"*. A licence check keeps what ships under permissive licences.
- **Secret handling checks:** A *"secret-canary gate"* test, and the README explains that values passed by `vault:` or header reference are *"redacted from everything that leaves the sandbox"*, while warning that *"The redaction protects the record, not the agent."*
- **Release pointer discipline:** `retag-latest.yml` moves the `latest` Docker tag without rebuilding and then reads both digests back from the registry to *"Prove the two tags are one image."*

## 3. Architectural Bets & Craft
- **Three services in one container:** Console on :3000 (the only published port), Gateway on :8080 (Responses API and harness lifecycle) and Runner on :8081, with Gateway and Runner on loopback. State lives in a `/data` volume.
- **Isolation by OS user, not container:** *"Sessions use separate workspaces and operating-system users, not separate containers."* The entrypoint and Runner need root to manage per-session users. The hosted Cloud instead runs tasks in *"serverless, isolated sandboxes"*.
- **A protocol-first boundary:** UHP's task surface is *"deliberately compatible with the OpenAI Responses API"*, and the repo holds the reference implementation, schemas and a conformance suite under `protocol/`. Harness CLIs are installed on first launch and keep their own licences.
- **Open core:** Community Edition is Apache-2.0; the README points to HarnessRouter Cloud and notes that Starter Kits use different terms.

## 4. Commit, PR & Maintenance Reality
- **Steady pace:** The last 50 commits span **about 13.3 days** (2026-12-06 20:24 → 2026-12-20 03:35 UTC), with PR numbers around #920–#946.
- **20% conventional commits, 4% fix/revert** by prefix. Subjects are sentence-style and area-prefixed, such as *"Served model: Muse Glimmer 1.5 answered under its weights' repo id is the asked model, not a substitution"*.
- **62% AI co-author signal** in the last 50, the highest of this scan's entries. The trailers name `Claude Opus 5.5` (33 trailer lines across the last 50 commits).
- **Bot-opened PRs by design:** `open-pr.yml` lets an agent open a PR under a bot or GitHub App identity, because *"Main requires a pull request, one approval, and green checks, with no bypass for anyone"* and *"A pull request cannot be approved by its own author."*
- **Concentration:** `github-actions[bot]` has the most contributions (471), then `richard-epsilla` (362), who authored 21 of the last 50 commits.
- **Frequent release candidates:** The five latest releases are `v0.46.0-rc.17` to `v0.46.0-rc.21`, published between 2026-12-20 and 2026-12-21.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A four-heading bug-fix PR format** (bug, expected, fix, verification) that the reviewer repeats before merging.
  2. **Checks with self-tests**, so a gate that can no longer fail is caught, and CI that installs the tools tests need so they cannot silently skip.
  3. **Moving a release pointer without rebuilding, then proving both tags share one digest.**
  4. **Bot-identity PRs so a solo operator or their agent can still get an independent approval.**
- **Avoid:**
  1. **No agent instruction file** in a repo whose main job is running other agents' harnesses.
  2. **Session isolation by OS user inside one root-running container**, which is weaker than separate containers or sandboxes for untrusted tasks.
  3. **A README dominated by star prompts and marketing images**, which buries the architecture section near the end.
