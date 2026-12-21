# Open Factory Spec (`warpdotdev/open-factory-spec`)

- **Snapshot:** `1,732★` · `131` forks · `8` open issues (GitHub's count includes open PRs) · `MIT` · Active (created 2026-12-09; pushed 2026-12-18)
- **Primary Stack:** Specification documents only. The GitHub API reports no language bytes. The repo holds `SPEC.md` (28,022 bytes), `README.md` (15,212 bytes), 8 component guides in `docs/`, and **12 JSON Schema 2020-12 files** in `schemas/`. There is no code and no CI.
- **Data source:** [`data/chunk-09/warpdotdev__open-factory-spec.json`](../../data/chunk-09/warpdotdev__open-factory-spec.json) (collected 2026-12-21 with `scripts/collect_chunk.py`)
- **Why it is here:** Warp published it on 2026-12-09 as *"an open, declarative specification for building software factories"*, and it was posted on HN on 2026-12-11 ([2 pts](https://news.ycombinator.com/item?id=50854230)). It defines a factory as version-controlled Markdown and YAML: workers, skills, blueprints, automations, runners, webhooks, scorers and benchmarks. It is a spec and workflow stack rather than a harness, so it sits beside `github/spec-kit`, `Fission-AI/OpenSpec` and `bmad-code-org/BMAD-METHOD` in the Chunk 6 theme.

## 1. Agent Instruction & Docs Hygiene
- **No agent instruction file:** There is no `AGENTS.md` or `CLAUDE.md`, and no `.agents/`, `.claude/` or `.cursor/` directory. For a spec repo this matters less, because the spec itself is the instruction.
- **A normative spec separate from the guides:** `SPEC.md` (v0.2.0) covers versioning, directory layout and identity, file formats, inheritance and overrides, and resources and cross-file invariants, with about 41 `MUST` statements. `README.md` explains the motivation, and `docs/` has one short guide per component (`workers.md`, `runners.md`, `scorers.md`, `benchmarks.md` and others).
- **Strict core, open extensions:** *"Core schema objects reject unknown keys (`additionalProperties: false`) except extension fields prefixed with `x-`"*, and platform-specific settings should go under a namespaced key such as `x-warp`.
- **Versioned from the start:** Every factory tree must declare `schemaVersion`, and v0.1 is kept at a pinned commit for reference.

## 2. Mechanical Gates & Quality Control
- **0 YAML workflows.** Nothing in the repo checks that the schemas are valid, that the docs match the schemas, or that examples conform. A commit on 2026-12-14 removed a *"shared component schema test and tooling"*.
- **Evaluation is part of the spec, not the repo:** The spec defines `scorers/` (LLM-as-a-judge evaluators) and `benchmarks/` (suites that replay past runs, with tasks *"pinned to exact Git commit SHAs"*), but those are features of factories built with the spec.

## 3. Architectural Bets & Craft
- **Factories as code:** The README argues that *"The systems that build software should be engineered with the same rigor as the software they produce"*, and compares the idea to infrastructure as code.
- **Path-derived identity:** Workers, automations, runners, webhooks and imports *"derive their canonical identity from their directory or file name, never from a field inside the file."*
- **A fixed directory contract:** `factory.yaml` is required; `workers/` (with a `foreman`), `stages/`, `automations/`, `runners/`, `webhooks/`, `skills/`, `scorers/` and `benchmarks/` are optional. Shared components can be imported from other Git repositories through `imports/<alias>.yaml`.
- **Runtime-neutral on paper:** The spec is *"independent of the infrastructure that runs it"*, but the shared-component features added after v0.1 describe Warp-hosted and self-hosted components, so how neutral other runtimes find it is not verified.

## 4. Commit, PR & Maintenance Reality
- **Very young:** The repo has **5 commits** in total, from 2026-12-09 22:27 to 2026-12-18 17:43 UTC, through PR #13. There are no releases.
- **0% conventional commits, 0% fix/revert** by prefix. Subjects are plain descriptions such as *"Define portable hooks in Open Factory Spec v0.2.0 (#6)"*.
- **Agent co-authorship on every commit:** The collector counts **60% AI co-author signal** (3 of 5, the commits carrying `warp-agent-staging[bot]`). The other two carry `Co-Authored-By: Warp <agent@warp.dev>`, which the collector's pattern does not match, so all 5 commits have an agent co-author.
- **Small team:** Three human authors: `bholmesdev` (2 contributions), `harryalbert` (2) and `danielpeng2` (1).

## 5. Steal vs. Avoid
- **Steal:**
  1. **Strict core schemas with namespaced `x-` extensions**, which keeps a shared format stable while vendors add their own settings.
  2. **Path-derived identity for configuration objects**, so names cannot disagree with file locations.
  3. **Benchmarks pinned to exact commit SHAs and scorers defined next to the workflow**, so changes to an agent setup can be measured.
- **Avoid:**
  1. **Publishing a schema-based spec with no CI** to validate the schemas or check the docs and examples against them.
  2. **Judging maturity from 5 commits** by three authors over nine days; the spec is at v0.2.0 and still changing shape.
