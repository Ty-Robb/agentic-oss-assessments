# oh-my-pi (`can1357/oh-my-pi`, `omp`)

- **Snapshot:** `41,113★` · `4,877` forks · **`1,492` open issues** (GitHub's count includes open PRs) · `MIT` · Very active (created 2025-12-31; pushed 2026-12-14)
- **Primary Stack:** **~83 MB TypeScript on Bun** plus **~33 MB Rust** (`crates/natives`, about 80k lines per the README), some Python (`python/robomp`). Bazel, Cargo and a Nix flake. Built by Stencil Labs.
- **Data source:** [`data/chunk-08/can1357__oh-my-pi.json`](../../data/chunk-08/can1357__oh-my-pi.json) (collected 2026-12-14 with `scripts/collect_chunk.py`)
- **Why it is here:** It is one of the seven launch apps in Google's AI Ultra third-party coding-agent pilot (as `omp`, announced 2026-12-09), next to the already-assessed `opencode`, `pi` and `openclaw`. The README calls it a *"Fork of Pi"*, so it is a direct Chunk 2 peer and a useful comparison with the assessed `earendil-works/pi`.

## 1. Agent Instruction & Docs Hygiene
- **A large, rule-heavy `AGENTS.md`:** 357 lines, 30,950 bytes (the snapshot excerpt is truncated at 16k characters). Sections cover package structure, GitHub etiquette, code quality, central utilities, *Bun over Node*, *Model/Provider Policy Lives in KDL* and generated files.
- **Hard rules agents must follow on GitHub:** *"Before posting a GitHub comment or creating an issue, MUST show the target and proposed text and obtain user confirmation."* Agents may not generate the contributor's own explanation sentence for a PR.
- **Strict TypeScript taste, written as rules:** *"NEVER use `ReturnType<>`"*, no inline or dynamic imports, ES `#private` fields instead of `private`, `Promise.withResolvers()`, and *"never build prompts in code"*: prompts live in static `.md` files rendered with Handlebars.
- **Incident history inside the rules:** The worker-entry rule records the issues it came from (#1011, #1027, #1150) and names `omp --smoke-test` as the live check of the contract.
- **86 files in `docs/`**, mostly subsystem architecture (`compaction.md`, `bash-tool-runtime.md`, `natives-architecture.md`, `mcp-runtime-lifecycle.md`). There is a project `.omp/` directory, but no `.agents/`, `.claude/` or `.cursor/`.

## 2. Mechanical Gates & Quality Control
- **4 YAML workflows** (below the 8–30 band): `ci.yml`, `nix.yml`, `bun-cache-warm.yml`, `stale.yml`. Nearly everything sits in one **1,396-line `ci.yml`** with path filters for push and PR, which also handles release signing modes (`best-effort`, `required`, `skip`).
- **Lint:** `.oxlintrc.json` turns on only the `correctness` category (as warnings), makes `prefer-const` an error, and switches off `no-explicit-any` even though `AGENTS.md` says *"No `any` unless absolutely necessary"*. There is also `oxfmt`, `rustfmt`, `cargo deny` (`deny.toml`) and a `.fallowrc.jsonc`.
- **Smoke tests across install routes:** `scripts/install-tests/run-ci.sh` runs `omp --smoke-test` against the binary, source-link and tarball installs.
- **Model judging in-tree:** Judge questions live as one JSON file per feature in `src/prompts/judge/`. There is no top-level `evals/` directory.

## 3. Architectural Bets & Craft
- **"A coding agent with the IDE wired in":** The README claims 60+ providers, 31 built-in tools, 14 LSP operations and 28 DAP (debugger) operations.
- **A Bun monorepo with a Rust core:** Packages include `ai` (multi-provider client), `catalog` (model catalog), `agent` (runtime), `coding-agent` (the CLI), `tui` (its own JSX renderer) and `natives` (Rust bindings for grep, text and image work).
- **Policy as data:** Model and provider policy is kept in KDL files rather than code.
- **One entry point for workers:** Workers re-enter the CLI entry module through hidden argv selectors, so compiled binaries need no extra entry points.

## 4. Commit, PR & Maintenance Reality
- **High velocity:** The last 50 commits span **about 9.5 hours** (2026-12-13 21:22 → 2026-12-14 06:54 UTC). Releases are close to daily (`v19.4.11` on 2026-12-10 through `v19.6.1` on 2026-12-14).
- **90% conventional commits, 38% fix/revert, 0% AI co-author signal** in the last 50.
- **A bot that picks up issues:** `roboomp` (with `Dockerfile.robomp`) has 4,937 commits in total. `CONTRIBUTING.md` warns: *"Do not open an issue for work you are about to submit… robomp treats actionable issues as work to pick up."*
- **Concentration:** `can1357` wrote 30 of the last 50 commits (16,273 total), then `H4vC` (5,814). `badlogic`, Pi's author, appears with 1,339 commits carried over from the fork.
- **Intake is on trial:** PRs are *"temporarily open to everyone as a trial"*; the previous vouch requirement *"may return"*. Every PR must include a sentence the contributor wrote in their own words.

## 5. Steal vs. Avoid
- **Steal:**
  1. **"One sentence in your own words" as a PR requirement**, with agents forbidden from writing it. It is a cheap test that the human read the diff.
  2. **Prompts as static Markdown files with Handlebars**, never strings in code, plus per-feature JSON judge questions.
  3. **Rules that cite the issues they came from**, together with a smoke test that proves the rule still holds.
- **Avoid:**
  1. **A 31 KB `AGENTS.md`**, about 2.6 times `hermes-agent`'s capped hub. It costs tokens on every turn.
  2. **A lint config weaker than the written rules** (`no-explicit-any` off against a "no `any`" rule). The rule depends on reviewers to enforce it.
