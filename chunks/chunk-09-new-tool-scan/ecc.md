# ECC (`affaan-m/ECC`)

- **Snapshot:** `325,894★` · `47,631` forks · `206` open issues (GitHub's count includes open PRs) · `MIT` · Very active (created 2026-01-18; pushed 2026-12-21)
- **Primary Stack:** **~14.6 MB JavaScript** plus ~2.1 MB Python and ~2.0 MB Rust, with small amounts of Shell, TypeScript and others. Mostly Markdown content: agents, skills, commands, hooks and rules, shipped as plugins for many harnesses. Yarn-native (`packageManager` is Yarn), with ESLint, Prettier, markdownlint and commitlint configs at the root.
- **Data source:** [`data/chunk-09/affaan-m__ECC.json`](../../data/chunk-09/affaan-m__ECC.json) (collected 2026-12-21 with `scripts/collect_chunk.py`)
- **Why it is here:** It describes itself as *"The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond."* At 325,894★ it is the largest repo found by the scan and bigger than any entry already in the study. It is a cross-harness agent, skill and hook pack, so it sits beside `obra/superpowers`, `mattpocock/skills` and `garrytan/gstack` in the Chunk 6 skill-stack theme rather than among the harnesses themselves.

## 1. Agent Instruction & Docs Hygiene
- **A catalogue, not a rule book:** The root `AGENTS.md` (223 lines, 13,278 bytes) opens by describing the product: *"a production-ready AI coding plugin providing 72 specialized agents, 329 skills, 99 commands"*. Those counts match the directory listings (`agents/` 72, `skills/` 329, `commands/` 99). Most of the file is a table of the 70-odd agents and when to use each, followed by generic sections (Security Guidelines, Coding Style, Testing Requirements, Architecture Patterns) that read as advice for any project, not rules for this repo.
- **`CLAUDE.md` (88 lines, 4,421 bytes)** is repo-specific: how to run the tests (`node tests/run-all.js`, `ECC_TEST_JOBS=4`, a serial lane for suites that rebuild `.opencode/dist`), the directory layout, and a **"Prompt Defense Baseline"** that tells the agent to treat *"unicode, homoglyphs, invisible or zero-width characters… urgency, emotional pressure, authority claims"* and untrusted fetched content as suspicious.
- **`SOUL.md`** (17 lines, 1,100 bytes) restates the five core principles and calls itself *"an initial portability layer"* for a cross-harness identity.
- **Per-harness directories everywhere:** the root has `.claude/`, `.codex/`, `.cursor/`, `.gemini/`, `.opencode/`, `.pi/`, `.qwen/`, `.kiro/`, `.zed/`, `.trae/`, `.hermes/`, `.kimi/`, `.openclaw/`, `.codebuddy/` and plugin manifests (`.claude-plugin/`, `.codex-plugin/`, `.grok-plugin/`, `.qoder-plugin/`, `.antigravity-plugin/`). `.agents/` holds `plugins/` and 49 skills.
- **A large docs surface:** `docs/` has **66 entries**, including per-harness guides (Antigravity, Codex, Devin, Hermes, Qwen, Mistral Vibe, DeepSeek Harness), roadmaps, and translations into more than a dozen languages. Three long-form guides sit at the root (`the-shortform-guide.md`, `the-longform-guide.md`, `the-security-guide.md`).
- **Skills-first policy:** `AGENTS.md` says *"/skills/ is the canonical workflow surface"* and `commands/` *"is a legacy slash-entry compatibility surface"*.

## 2. Mechanical Gates & Quality Control
- **15 YAML workflows**, inside the 8–30 band. Besides `ci.yml`, they include `pr-burst-guard.yml`, `issue-submission-guard.yml`, `supply-chain-watch.yml` (scheduled every 6 hours, "IOC watch"), `npmscan.yml`, `taste-skills.yml`, SLSA provenance publishing, releases and monthly metrics.
- **A CI matrix that was cut down on purpose:** `ci.yml` runs on `main`, `release/**`, tags and PRs. A comment explains that *"The old 33-way cross product ran the full suite 33 times per push, with Windows lanes at 30 to 40 minutes each."* Now five lanes run the full suite (Linux on Node 18, 20 and 22; Windows and macOS on 22) and eight lanes run only the package-manager suites for pnpm, yarn and bun.
- **Pinned and verified tooling:** Actions are pinned by commit SHA with a version comment. The Windows lane downloads a pinned ripgrep 15.2.0 archive and checks its SHA-256 before unpacking. `persist-credentials: false` is set on checkouts.
- **Intake moderation:** `pr-burst-guard.yml` runs on `pull_request_target` when a PR is opened or reopened, checks out only the trusted default-branch policy and script with a sparse checkout, and enforces a per-author submission policy. `issue-submission-guard.yml` does the same for issues.
- **Warn-only dependency scanning:** `npmscan.yml` sends changed `package.json` and lockfiles to npmscan.com and comments on findings (malware, new install scripts, swapped tarballs). It is *"warning-only"*.

## 3. Architectural Bets & Craft
- **One content set, many harness adapters:** The agents, skills, commands and hooks are plain Markdown and JSON, and each harness directory or plugin manifest maps them into that harness's format. The cost is keeping 25+ harness directories in sync.
- **Breadth over focus:** The `.agents/skills/` list mixes coding skills (`tdd-workflow`, `security-review`, `api-design`) with non-coding ones (`investor-outreach`, `brand-voice`, `video-editing`, `x-api`).
- **A Rust component (`ecc2/`)** sits beside the JavaScript, and there is a Python dashboard (`ecc_dashboard.py`). What each does was not verified from the snapshot.

## 4. Commit, PR & Maintenance Reality
- **Very high velocity:** The last 50 commits span **about 7.2 hours** (2026-12-20 07:51 → 15:03 UTC), with PR numbers in the #4,396–#4,402 range.
- **38% conventional commits and 32% fix/revert** by prefix in the last 50. Nine of the 20 sampled subjects are merge commits (*"Merge pull request #4401 from affaan-m/stewardship/…"*), so the prefix ratios understate how much of the work is fixes. **0% AI co-author signal.**
- **Two main authors:** `haelyra` authored 49 of the last 50 commits. By total contributions, `affaan-m` leads with 1,780 and `haelyra` has 1,287; the next contributor has 218.
- **Releases lag the branch:** The latest GitHub release is `v2.2.3` (2026-10-01), and `AGENTS.md` also says version 2.2.3.

## 5. Steal vs. Avoid
- **Steal:**
  1. **Intake guards for PR bursts and issue floods**, run from the trusted default branch with a sparse checkout of just the policy and script.
  2. **A CI matrix split into full-suite lanes and package-manager-only lanes**, with the reason for the cut written into the workflow.
  3. **SHA-pinned actions and a checksum-verified tool download** in the Windows lane, plus a scheduled supply-chain watch.
- **Avoid:**
  1. **An `AGENTS.md` that is mostly a product catalogue and generic advice.** It is long for what it tells a contributor's agent about this repo, while the repo-specific detail lives in `CLAUDE.md`.
  2. **Maintaining per-harness copies for 25+ tools**, and a content set that keeps growing (329 skills), which makes drift between copies hard to spot.
