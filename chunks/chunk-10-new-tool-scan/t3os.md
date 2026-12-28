# t3os (`pingdotgg/t3os`)

- **Snapshot:** `1,673★` · `127` forks · `88` open issues (GitHub's count includes open PRs) · `MIT` · Very active (created 2026-12-21; pushed 2026-12-27)
- **Primary Stack:** **~384 KB Python** and **~143 KB Shell**, with small amounts of HTML and TypeScript. It is an installer and configuration layer on top of Ubuntu 26.04 Server: `stick/` holds the USB installer and first-boot scripts, `setup/` the agent-run setup playbook, plus `bin/`, `tests/` and `site/`. Python uses only the standard library.
- **Data source:** [`data/chunk-10/pingdotgg__t3os.json`](../../data/chunk-10/pingdotgg__t3os.json) (collected 2026-12-28 with `scripts/collect_chunk.py`)
- **Why it is here:** From `pingdotgg`, the same org as the study's reference baseline `pingdotgg/t3code`. It was created on 2026-12-21 and calls itself *"An OS for your agents. Pretty sloppy. Early alpha."* It installs Ubuntu 26.04 Server with Claude Code, Codex and T3 Code on a spare PC that agents then control. It is not a harness or a GUI, but it is the environment those agents run in, and its contribution rules and agent instructions are directly relevant to the study.

## 1. Agent Instruction & Docs Hygiene
- **A short, safety-first `AGENTS.md` (46 lines, 2,000 bytes).** It first routes other tasks elsewhere: setup goes to `setup/PLAYBOOK.md`, and it warns that `stick/root/etc/t3os/AGENTS.md` is part of the product, installed on the PC for the agents that work there. It says *"t3os is small on purpose, and its code runs as root on people's PCs. Make the smallest change that fixes the bug."*
- **Explicit "Never" rules:** never try a script on the computer you work on (*"`stick/flash.sh` erases a drive"*), never open a PR or issue unless the user asks, never commit private data, and do not raise `VERSION`.
- **Evidence in the PR:** agents must use a conventional-commit title and fill in the PR template with *"what you ran and what you saw, and what you could not check"*, ending with the model and harness that did the work.
- **`CLAUDE.md`** is one line, `@AGENTS.md`.
- **Docs:** `docs/` has 6 entries (`why.md`, `daily-use.md`, `security.md`, `setup-by-hand.md`, `guide.txt`, `header.svg`). The README marks a *"Slop Line"* below which *"Everything below this was written by my LLMs, not me."*

## 2. Mechanical Gates & Quality Control
- **6 YAML workflows:** `ci.yml`, `pr-limits.yml`, `pr-size.yml`, `release.yml`, `stale-needs-more-info.yml` and `vm-install.yml`.
- **CI on Linux and macOS:** unit tests on `ubuntu-24.04` and `macos-26`, plus a second run on macOS with Apple's own Python 3.9. Lint runs ShellCheck at `--severity=warning`, validates `stick/autoinstall.yaml` against a pinned subiquity schema, and runs `tests/private-check.sh`. Actions are pinned by commit SHA with `persist-credentials: false`.
- **A full install test in a VM:** `vm-install.yml` installs the newest release every night, *"the one job that notices when something outside this repo breaks"*, and releases publish the layer that passed it. `CONTRIBUTING.md` says the VM test needs 12 GB of RAM and 30 GB of disk and takes about 20 minutes.
- **Intake limits:** `pr-limits.yml` enforces *"3 open PRs per person"* from `CONTRIBUTING.md`. It runs on `pull_request_target` but *"never checks out or runs anything of the PR"*, and only logs what it would do until the repository variable `PR_LIMITS_ENFORCE` is `"true"`. `pr-size.yml` labels PRs by size, excluding `tests/`.
- **Review-capacity policy:** `CONTRIBUTING.md` says *"We are much more bottlenecked by review capacity than we are creativity, tokens or code"*, accepts bug fixes only from outside the team, and lists what will be closed (new features, a second way to do the same thing, anything that makes setup longer).

## 3. Architectural Bets & Craft
- **Not a new distribution:** the README says *"It's literally just a bunch of hacks on top of Ubuntu 26.04"* and *"It is not a new Linux distribution."*
- **Agents set it up:** the setup path is a prompt pasted into a coding agent, which follows `setup/PLAYBOOK.md`, shows a plan and waits for "go".
- **Agents get full control of the spare PC:** passwordless `sudo`, SSH by key only, and a firewall. The README also says *"The disk is not encrypted"* and points to `docs/security.md`.
- **Small on purpose:** standard-library Python, shell scripts and a `VERSION` file that only releases change.

## 4. Commit, PR & Maintenance Reality
- **Very young and busy:** created 2026-12-21, with about 130 commits in total. The last 50 span **about 6.2 hours** (2026-12-26 19:06 → 2026-12-27 01:20 UTC).
- **100% conventional commits and 88% fix/revert** by prefix in the last 50. **56% AI co-author signal**; sampled trailers read `Co-authored-by: Claude Opus 5.6`.
- **Many outside contributors:** the last 50 commits come from at least eight authors, led by `iamshadmantaqi` (9) and `t3dotgg` (8). By total contributions `t3dotgg` leads with 44.
- **Fast alpha releases:** five releases from `v0.0.4` (2026-12-25) to `v0.0.8` (2026-12-27).

## 5. Steal vs. Avoid
- **Steal:**
  1. **A contribution policy written around review capacity**, with a written list of what gets closed and a per-person open-PR limit enforced by a workflow that never runs PR code.
  2. **A nightly VM install of the newest release** to catch breakage caused outside the repo, with the release publishing only the artifact that passed.
  3. **A PR template that asks what was run, what was seen and what could not be checked**, plus the model and harness used.
- **Avoid:**
  1. **Judging an alpha from one week:** the repo is days old, calls itself *"Pretty sloppy"*, and 88 issues are open.
  2. **An environment that gives agents passwordless root on an unencrypted disk.** That is a deliberate trade-off for a spare PC, not a default to copy.
