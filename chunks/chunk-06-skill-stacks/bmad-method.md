# BMAD-METHOD (`bmad-code-org/BMAD-METHOD`)

- **Snapshot (refreshed 2026-12-07):** `56,294★` · `6,235` forks · **`18` open issues** (116 on 2026-11-25) · `MIT` (GitHub meta `NOASSERTION`) · Active (created Apr 13, 2025; pushed 2026-12-07)
- **Primary Stack:** **3.8 MB Python** tooling (`uv`, Jinja2, PyYAML, `ruamel.yaml`, Ruff, `rumdl`, `yamlfix`, pytest-xdist, tree-sitter) + modular Markdown skills + Astro docs site (`docs-site/`). **v7 is now the released line** (`v7.0.0` → `v7.2.1` on 2026-12-07, installed with `npx skills add` and plugin marketplaces). The legacy npm installer is kept on the `V6.12` branch.
- **Data source:** [`data/chunk-06/bmad-code-org__BMAD-METHOD.json`](../../data/chunk-06/bmad-code-org__BMAD-METHOD.json)
- **Monthly refresh (2026-12-07):** This is the biggest rubric move in Chunk 6. The repo added a root **`evals/`** tree (`core-tools/`, `creative/`, `founder/`, `method/`, `toolsmith/`, `suites/full-install/`) that mirrors `skills/`, and a root **`tests/`** tree for skill scripts. It also added **cross-platform agent lifecycle hooks** in `.agents/hooks.json`, `.claude/settings.json`, `.cursor/hooks.json` and `.codex/` (`#3391`), shared through `tools/hooks/`. A `tools/quality.py` gate now runs before work is reported done. `AGENTS.md` grew from 35 lines / 2.2 KB to 42 lines / 4.5 KB and dropped its SHA-stamped `Verified … against <sha>` managed header. CI has `6` workflows (`auto-label.yaml` added). Open issues fell from `116` to `18`.

## 1. Agent Instruction & Docs Hygiene
- **One of the sharpest `AGENTS.md` files in the entire 36-repo study (35 lines / 2.2 KB on 2026-11-25; 42 lines / 4.5 KB on 2026-12-07):**
  - **Self-verifying managed block (2026-11-25 only):** The file opened with `<!-- Verified 2026-10-04 against 3cae711e. Managed by bmad-project-context; ... Keep anything you want preserved outside the markers. -->` so freshness was auditable against a real commit SHA. The 2026-12-07 version has no managed block. It opens with a repo map, a `## Policy` list and a `## Running and verifying` section (`uv run --frozen tools/quality.py` before reporting done).
  - **Best prompt-economics rule in Chunk 6:**
    > *"Skills, workflows, tasks, and agent definitions are prompt text an agent reads in full on every run. Length and ambiguity are paid on every run; a corner case is paid only when it occurs. So do not add instructions for exotic cases — the model usually handles them from context, and the reviewing human can correct it when it does not."*
  - **Three more gems:**
    - *"Prefer deleting an instruction to hedging it."*
    - *"Automated tests assert outcomes produced by deterministic code. Do not write automated tests for LLM output or skill prompt prose; repo-wide structural and hygiene invariants live in `tools/tests/`."* (2026-12-07 wording)
    - **New eval duty (2026-12-07):** after substantive prompt or trigger changes, agents must *"inspect `evals/<module>/<skill>/` and explicitly propose creating, expanding, or running evals (trigger tests at a minimum, via `bmad-eval` against multiple models)"*.
    - **New hook-parity rule (2026-12-07):** *"Any agent hooks added to this repo must support all four platforms (Claude Code, Antigravity, Codex, Cursor) via shared scripts in `tools/hooks/`."*
    - *"No tool or model attribution, anywhere."*
- **Pragmatic PR governance (`CONTRIBUTING.md`):** PRs must target `dev` (auto-retargeted by `retarget-pr.yaml`), ideal PR size 200–400 lines (hard cap **800 lines**), PR description under **200 words**, and *"Using AI to write code is normal here; using AI as a substitute for thinking is not."*

## 2. Mechanical Gates & Quality Control
- **Lean 6-workflow CI (5 on 2026-11-25; `auto-label.yaml` added):** `quality.yaml`, `coderabbit-review.yaml` (triggers `@coderabbitai review` only on `ready_for_review` — avoiding wasted reviews on drafts!), `retarget-pr.yaml` (auto-retargets `main` PRs to `dev`), `docs.yaml`, `discord.yaml`.
- **Clean Python & skill validation (`pyproject.toml`):**
  - `uv run tools/validate_skills.py --strict` validates `SKILL.md` frontmatter with real **PyYAML** (explicitly migrated away from hand-rolled frontmatter parsers in `#3169` and `#3182`!).
  - **PEP 723 inline script dependencies:** Every shipped Python script under `skills/<module>/<skill>/scripts/` declares its own inline dependencies + Python `>=3.11` floor (verified by `test_python_floor.py`), so `uv run` executes any skill script with zero project install!
  - Ruff + `rumdl` (curated 5 markdown rules) + `yamlfix` (`whitelines = 1` so embedded workflow shell scripts keep blank lines) + `pytest -n auto` over `tools/tests` and the new root `tests/`.
- **Model-facing eval suites (new by 2026-12-07):** A root `evals/` tree mirrors each skill's path under `skills/`, with a `suites/full-install` suite. Under rubric axis 2 ("Testing & evals … model-facing eval suites"), BMAD moves from "has a `bmad-eval` measurement skill" to "ships per-skill eval suites in the repo".

## 3. Architectural Bets & Craft
- **Right-sized Agile AI-Driven Development (v7 modularization, released as `v7.0.0`–`v7.2.1` by 2026-12-07):** Moved away from a monolithic npm installer (frozen on `V6.12`) toward modular `npx skills add` packs (`core-tools`, `method`, `toolsmith`, `founder`) with a dedicated `bmad-eval` measurement skill and explicit human-in-the-loop philosophy (*"Human Amplification, Not Replacement"*).
- **Clean Jinja2 template discipline:** Mandates block-level `{% if %}` on their own lines (never inline inside sentences) and keeps runtime LLM choices in prose rather than over-templating them.

## 4. Commit, PR & Maintenance Reality
- **Velocity up sharply:** **50 commits in 7.8 days** (`2026-11-29` to `2026-12-07`; it was 27 days on 2026-11-12). **100% conventional commits**, **42% fix/revert**, **14% AI signal**, even though `AGENTS.md` still says *"No tool or model attribution, anywhere."*
- `bmadcode` leads (32/50 recent; 1,242 all-time in GitHub's contributor list, up from 272 on 2026-11-25. This pass did not establish why it jumped so far), then `alexeyv` (726 all-time) and newer contributors (`CloneOfAlex` 7/50, `SamuelPSantiago` 3/50). They maintain 56.3k★ with only **`18` open issues**.

## 5. Steal vs. Avoid
- **Steal:**
  1. **Prompt-economics invariant:** *"Length and ambiguity are paid on every run; a corner case is paid only when it occurs. Prefer deleting an instruction to hedging it."*
  2. **PEP 723 inline script metadata** for shipped Python skill scripts so `uv run` executes them with zero virtual-env setup.
  3. **Triggering AI PR reviewers (`@coderabbitai review`) only on `ready_for_review`** (`coderabbit-review.yaml`) instead of burning noise on every draft push.
  4. **Auto-retargeting `main` PRs to `dev` (`retarget-pr.yaml`)** + **800-line PR cap** + **<200-word PR summary cap**.
  5. **SHA-stamped `AGENTS.md` freshness header** (`Verified YYYY-MM-DD against <sha>`). The idea still holds, but BMAD itself dropped the header by 2026-12-07.
  6. **Per-skill `evals/` mirroring `skills/` + a written duty to propose evals after prompt changes** (new by 2026-12-07).
- **Avoid:**
  1. **Heavy multi-persona Agile roleplay (Mary, John, Nadia, epics, shards)** on small, clear code changes — even BMAD v7 had to add a *"small changes go straight to build"* bypass to combat process drag.
