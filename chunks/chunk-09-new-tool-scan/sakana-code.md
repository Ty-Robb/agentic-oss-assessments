# Sakana Code (`SakanaAI/SakanaCode`)

- **Snapshot:** `320★` · `36` forks · `29` open issues (GitHub's count includes open PRs) · `Apache-2.0` · Very active (created 2026-12-10; pushed 2026-12-21). Marked *"experimental software"*.
- **Primary Stack:** **~2.8 MB Rust** plus small amounts of TypeScript (generated bindings), Go (protocol SDK), Shell and Assembly. Separate Cargo projects for `core/` and `cli/` with no root workspace. Plugins compile to WebAssembly components.
- **Data source:** [`data/chunk-09/SakanaAI__SakanaCode.json`](../../data/chunk-09/SakanaAI__SakanaCode.json) (collected 2026-12-21 with `scripts/collect_chunk.py`)
- **Why it is here:** Sakana AI released it on 2026-12-10 as *"An open-source, extensible coding agent"*, with the `sakana` CLI, a frontend-agnostic Rust core and plugin SDKs. HN had four small posts about it on 2026-12-15 and 2026-12-16 ([release post, 3 pts](https://news.ycombinator.com/item?id=50903181)). It is a lab-owned terminal coding agent like `mistralai/mistral-vibe` and `google-gemini/gemini-cli`, so it is a Chunk 2 peer. It is small (320★), but it is a new lab release with outside contributors already landing changes.

## 1. Agent Instruction & Docs Hygiene
- **A compact, layout-first `AGENTS.md`** (109 lines, 4,297 bytes). It starts with the project layout and the job of each directory, for example *"/cli/ — `sakana` TUI/headless frontend over `core`; no agent logic"* and *"/sdk/rust compiles for Wasm targets only"*.
- **A clear open-core boundary:** *"/core is used to build the closed-source GUI product, so keep it frontend-agnostic and preserve public APIs and wire formats."*
- **Extension rule:** *"Add features as standalone modules/plugins, not by changing `core` or `cli`."* It also says to preserve v0 protocol compatibility and not to hand-edit generated files.
- **A Rust style guide inside `AGENTS.md`:** rustdoc format, *"Do not include decision rationales or implementation details in rustdoc comments"*, centralised constants, and rules on deriving `Clone`, `Debug` and `Copy`.
- **`REVIEW.md`** (added 2026-12-17) asks reviewers to check that each commit is focused, to suggest reusing existing functions or types, and to check that preparatory commits explain their motivation.
- **Decision records:** `docs/decisions/` holds `2026-12-18-versions-of-rust-crates.md`. User guides are in English and Japanese, as are `CONTRIBUTING`, `SECURITY` and the privacy policy.

## 2. Mechanical Gates & Quality Control
- **3 YAML workflows:** `rust_codehealth.yml`, `dco.yml` and `install_script.yml`.
- **`rust_codehealth.yml`** checks protocol contracts with `jsonschema-cli`, regenerates the Go protocol and fails on a diff, and runs `gofmt`, `go vet` and `go test` on the Go SDK. It builds the `std_modules/` Wasm components once and shares them, then builds and tests `core` and `cli` (with bubblewrap set up for sandbox tests), checks the TypeScript bindings are up to date, and runs `cargo fmt --check` and `cargo clippy … -- -D warnings`. A separate `windows` job runs fmt, clippy with `-D warnings`, and the Windows sandbox tests.
- **DCO enforcement:** `dco.yml` requires a `Signed-off-by` matching the author on every non-merge commit of fork PRs. Its comment notes that maintainers must check other external contributors by hand.
- **Sandboxes per platform:** The README says `sakana doctor` reports whether the machine can enforce the sandbox (*"on Linux, Landlock on kernel 6.2+; bubblewrap is used for extra protection when available"*). Recent commits add a Microsoft MXC sandbox backend for Windows.

## 3. Architectural Bets & Craft
- **A frontend-agnostic core:** `core/` is the agent library used by the CLI and by the closed-source desktop app; `cli/` holds no agent logic.
- **Wasm plugins:** `sdk/` has Rust and Go plugin SDKs, `protocol/` holds v0 JSON Schema contracts, and WIT definitions live in `core/wit/`. Built-in plugins in `std_modules/` are embedded into `core` at compile time.
- **Account-bound install:** The CLI signs in with `sakana login`, and recent commits mention prepaid balance and quota, so the open-source client is tied to Sakana's service.

## 4. Commit, PR & Maintenance Reality
- **Active since launch:** The collector found **30 commits** on the default branch, and the last 30 span **about 7 days** (2026-12-14 06:41 → 2026-12-21 07:31 UTC), through PR #67. There are no GitHub releases; the CLI is published on crates.io and through an install script.
- **20% conventional commits, 6.7% fix/revert** by prefix. Most subjects use an area prefix instead, such as *"core(sandbox): add the Microsoft MXC backend for Windows (#39)"*. **0% AI co-author signal.**
- **Spread across a team, with outside contributors:** Eight authors appear in the recent commits: `yotarok` (11), `jinhyunchun` (8), `mateuszwesta` (4), and five others. Outside contributors have merged fixes such as *"fix(session): do not index a headless event log as a session (#52)"*.
- **CODEOWNERS by directory:** `.github/CODEOWNERS` assigns owners per subdirectory (for example `/core/ @yotarok @jinhyunchun @MUCZ`), and recent commits add *"tentative assignments to all sub-directories"*.
- **Gated intake:** `CONTRIBUTING.md` asks contributors to *"open an issue and wait for a maintainer to confirm it is in scope"*, says Sakana makes *"no commitment to review, respond to, or merge any contribution"*, and auto-closes issues waiting 7 days for a reply.

## 5. Steal vs. Avoid
- **Steal:**
  1. **A layout-first `AGENTS.md`** that says what each directory is for and what must not go there.
  2. **Generated-contract checks in CI** (JSON Schema contracts, regenerated Go protocol, TypeScript bindings up to date), which stop generated files from drifting.
  3. **A short `REVIEW.md`** focused on commit scope, reuse and motivation, and directory-level CODEOWNERS.
- **Avoid:**
  1. **Only 3 workflows and no release automation in the repo**, for a project that ships binaries on several platforms.
  2. **An open-source CLI tied to one vendor's login and billing**, which limits use with other model providers.
