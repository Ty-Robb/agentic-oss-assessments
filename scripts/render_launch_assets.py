#!/usr/bin/env python3
"""Render the X and article PNGs with Python 3 and Pillow 11.3.0.

On macOS it uses Arial, Arial Black and Menlo. On Linux it falls back to Liberation Sans,
Archivo Black and DejaVu Sans Mono, so output differs slightly from a Mac render.

Install Pillow in a virtual environment, then run:
    python scripts/render_launch_assets.py
Use --output-dir to render into a scratch directory for comparison.
"""

import argparse
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "distribution" / "assets"
PROMPT = ROOT / "distribution" / "upgrade-prompt.txt"
FONTS = Path("/System/Library/Fonts")
LINUX = Path("/usr/share/fonts/truetype")
# macOS fonts come first, so a Mac render is unchanged. On Linux the script falls back to
# metric-compatible fonts: Liberation Sans for Arial, Archivo Black for Arial Black and
# DejaVu Sans Mono for Menlo (which is derived from it).
FONT_CANDIDATES = {
    "sans": [FONTS / "Supplemental/Arial.ttf", LINUX / "liberation/LiberationSans-Regular.ttf"],
    "bold": [FONTS / "Supplemental/Arial Bold.ttf", LINUX / "liberation/LiberationSans-Bold.ttf"],
    "heavy": [FONTS / "Supplemental/Arial Black.ttf",
              LINUX / "sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf"],
    "mono": [FONTS / "Menlo.ttc", LINUX / "dejavu/DejaVuSansMono.ttf"],
    "code": [FONTS / "Menlo.ttc", LINUX / "dejavu/DejaVuSansMono-Bold.ttf"],
}
FONT_FILES = {face: next((f for f in files if f.exists()), files[0])
              for face, files in FONT_CANDIDATES.items()}

INK, MUTED, FAINT = "#0f172a", "#475d78", "#617590"
WHITE, SOFT, DIM = "#f3f6fd", "#a3b4ca", "#8397af"
BORDER, PANEL, TRACK = "#253246", "#141b27", "#1a2230"
PAPER, RULE, WASH = "#ffffff", "#dce5ef", "#f5f8fb"
GREEN, SKY, VIOLET, AMBER = "#14c194", "#37bff4", "#ae93ff", "#ffad25"
RED, ORANGE = "#f94a4e", "#fb7823"
LGREEN, LBLUE, LPURPLE, LAMBER = "#007f64", "#006fa8", "#6a32c9", "#985100"
LRED, LORANGE = "#c52026", "#b54406"

PUBLIC = "38 PUBLIC REPOS"
STARS = "3,062,987"
DATE = "Nov 25–Dec 7, 2026"
SOURCE = "agentic-oss-assessments"

OPEN_ITEMS = [
    ("openai/codex", 28619, "136.4k stars · Open tracker", RED, LRED),
    ("manaflow-ai/cmux", 14323, "29.0k stars · Autonomous agent factory", ORANGE, LORANGE),
    ("stablyai/orca", 11471, "137.8k stars · Fixes # gate for outsiders", "#f48b25", "#a65a04"),
    ("openclaw/openclaw", 9571, "395.2k stars · 20-PR author cap + sweepers", AMBER, LAMBER),
    ("pingdotgg/t3code", 3681, "78.8k stars · VOUCHED.td + PR caps", SKY, LBLUE),
    ("aaif-goose/goose", 512, "57.0k stars · Ready-board gate", GREEN, LGREEN),
    ("obra/superpowers", 372, "326.5k stars · 94% PR rejection reported", GREEN, LGREEN),
    ("earendil-works/pi", 307, "123.8k stars · Auto-close gate", GREEN, LGREEN),
]

LEAN_CI = [
    ("mattpocock/sandcastle", 8), ("qm", 9), ("paseo", 12), ("pi", 16),
    ("spec-kit", 19), ("Paradev", 22), ("opencode", 24),
    ("OpenHands", 25), ("codex", 28), ("t3code", 29),
]
HEAVY_CI = [("gstack", 36), ("gemini-cli", 47), ("orca", 57), ("openclaw", 134), ("cmux", 247)]


@lru_cache(maxsize=None)
def font(face, pixels):
    path = FONT_FILES[face]
    index = int(face == "code") if path.suffix == ".ttc" else 0
    return ImageFont.truetype(str(path), pixels, index=index)


def gradient(size, start, end):
    ramp = ImageOps.colorize(Image.linear_gradient("L"), start, end)
    return ramp.rotate(90).resize(size, Image.Resampling.BICUBIC)


class Canvas:
    def __init__(self, *, portrait=False, dark=False, cover=False):
        self.width = 920 if portrait else 1150
        self.height = self.width * (5 / 4 if portrait else 9 / 16)
        self.size = (2400, 3000) if portrait else (3200, 1800)
        self.scale = self.size[0] / self.width
        if dark:
            self.image = gradient(self.size, "#0e131b", "#121826")
        elif cover:
            self.image = gradient(self.size, "#fcfdfd", "#f1f5f9")
        else:
            self.image = Image.new("RGB", self.size, PAPER)
        self.draw = ImageDraw.Draw(self.image)
        if dark or cover:
            for y in range(28, 642, 26):
                for x in range(532 if cover else 28, 1150, 26):
                    self.circle(x, y, 0.57, "#e4ebf3" if cover else "#1b2433")
        if dark:
            half = (self.size[0] // 2, self.px(4.5))
            self.image.paste(gradient(half, GREEN, SKY), (0, 0))
            self.image.paste(gradient(half, SKY, VIOLET), (half[0], 0))

    def px(self, n):
        return round(n * self.scale)

    def rect(self, x, y, w, h, fill, radius=0, outline=None):
        box = tuple(map(self.px, (x, y, x + w, y + h)))
        self.draw.rounded_rectangle(box, self.px(radius), fill, outline, self.px(1))

    def circle(self, x, y, radius, fill, outline=None):
        box = tuple(map(self.px, (x - radius, y - radius, x + radius, y + radius)))
        self.draw.ellipse(box, fill, outline, self.px(1))

    def line(self, points, fill, width=1):
        self.draw.line([(self.px(x), self.px(y)) for x, y in points], fill, self.px(width))

    def measure(self, value, size, face):
        return self.draw.textlength(value, font(face, self.px(size))) / self.scale

    def text(self, x, y, value, size, color=INK, face="sans", anchor="lt", width=None):
        f = font(face, self.px(size))
        point = (self.px(x), self.px(y))
        box = self.draw.textbbox(point, value, font=f, anchor=anchor)
        if min(box[:2]) < 0 or box[2] > self.size[0] or box[3] > self.size[1]:
            raise ValueError(f"Text outside canvas: {value!r}")
        if width is not None and self.measure(value, size, face) > width:
            raise ValueError(f"Text exceeds its {width}px column: {value!r}")
        self.draw.text(point, value, color, font=f, anchor=anchor)

    def lines(self, x, y, values, size, leading, color=INK, face="sans", width=None):
        for value in values:
            self.text(x, y, value, size, color, face, width=width)
            y += leading

    def pill(self, x, y, label, color, fill, border=None, size=10.5):
        width = self.measure(label, size, "code") + 20
        self.rect(x, y, width, 24, fill, 12, border)
        self.text(x + 10, y + 7, label, size, color, "code")

    def dark_header(self, label, title, subtitle, color=SKY, fill="#102e42"):
        self.pill(52, 39, label, color, fill)
        self.text(52, 84, title, 37, WHITE, "bold")
        self.text(52, 129, subtitle, 16.5, SOFT, width=1046)

    def dark_footer(self, left, right=SOURCE):
        self.line([(52, 606), (1098, 606)], BORDER)
        self.text(52, 620, left, 10.6, DIM, "mono", width=850)
        self.text(1098, 620, right, 10.6, DIM, "mono", anchor="rt")

    def save(self, path):
        self.image.save(path, compress_level=6)
        if path.stat().st_size >= 5_000_000:
            raise ValueError(f"{path.name} exceeds the 5 MB upload limit")


def article_cover():
    c = Canvas(cover=True)
    c.text(60, 53, f"PRIMARY-SOURCE GITHUB AUDIT  ·  {PUBLIC}  ·  3.06M STARS",
           11, MUTED, "code")
    c.rect(60, 106, 164, 164, INK, 32)
    c.text(142, 140, "38", 79, WHITE, "heavy", anchor="mt")
    c.text(142, 224, "PUBLIC REPOS", 13, "#adbdd1", "code", anchor="mt")
    layers = [
        ("Lean AGENTS.md + REVIEW.md", "openclaw · orca · paseo · BMAD", LGREEN, "#daf2e9", "#96d8c3"),
        ("Lint Ratchets + Cooldowns", "sandcastle · opencode · emdash · codex", LBLUE, "#def0fa", "#9ad0eb"),
        ("Skill Isolation + Token Caps", "OpenHands · gstack · Pocock · pstack", LPURPLE, "#eee4fa", "#d4b9f4"),
        ("Contributor Gates + Bots", "pi · superpowers · beads · t3code", LAMBER, "#faebd7", "#efcc9b"),
    ]
    for i, (title, detail, color, tint, outline) in enumerate(layers):
        y = 106 + 119 * i
        end = y + 41
        # Four dashed cubic paths tie the audit badge to the four topic cards.
        points = []
        for step in range(81):
            t = step / 80
            u = 1 - t
            x = u**3 * 224 + 3 * u**2 * t * 670 + 3 * u * t**2 * 600 + t**3 * 618
            cy = u**3 * 188 + 3 * u**2 * t * 188 + 3 * u * t**2 * end + t**3 * end
            points.append((x, cy))
        for j in range(0, 80, 2):
            c.line(points[j:j + 2], "#bdcbdd", 1.35)
        c.rect(618, y + 3, 471, 82, "#e6ecf2", 18)
        c.rect(618, y, 471, 82, PAPER, 18, RULE)
        c.text(637, y + 34, f"LAYER {i + 1}", 10, FAINT, "code")
        c.circle(723, end, 15, tint, outline)
        c.circle(723, end, 5.8, color)
        c.text(750, y + 22, title, 18, INK, "bold", width=325)
        c.text(750, y + 48, detail, 10.9, MUTED, "mono", width=325)
    c.lines(60, 339, ["Agentic engineering.", "What actually works."], 44, 59, INK, "heavy", width=540)
    c.lines(60, 477, [
        "Inside the AGENTS.md files, lint rules, skill stacks, CI gates,",
        "and postmortems of 38 public AI coding projects.",
    ], 17, 24, MUTED, width=530)
    c.lines(60, 535, [
        "3.06M stars from 37 standalone repos",
        "36 OSI open-source · 2 source-available",
    ], 12.5, 18, MUTED, "mono")
    c.text(60, 596, f"{SOURCE}  ·  Snapshot {DATE}", 10.6, FAINT, "mono")
    return c


def hero():
    c = Canvas(dark=True)
    c.pill(52, 49, f"PRIMARY-SOURCE GITHUB AUDIT  ·  {PUBLIC}  ·  NOV 2026",
           GREEN, "#103530", "#155349")
    c.lines(52, 101, [
        "I Audited 38 Public",
        "AI Coding Repos (3.06M Stars).",
    ], 49, 60, WHITE, "bold", width=1045)
    c.text(52, 237, "How AI coding harnesses, orchestrators, and skill stacks handle CI, reviews, and maintenance.",
           19, SOFT, width=1045)
    metrics = [
        ("93.2×", "Open items, codex vs pi", ["codex had 28,619 open items.", "pi had 307 and auto-closes", "unapproved intake."], GREEN),
        ("58 vs 61", "gstack self-benchmark", ["Opus 5.5 solved 58/100 tasks with", "gstack and 61/99 without it."], RED),
        ("8–30", "YAML workflow range", ["sandcastle, paseo, pi, spec-kit,", "opencode, Paradev, OpenHands,", "codex, and t3code fit this range."], SKY),
        ("4 / 37", "Archived or sunsetting", ["Standalone repos: 1code,", "vibe-kanban, Roo-Code,", "and get-shit-done."], AMBER),
    ]
    for i, (number, label, detail, color) in enumerate(metrics):
        x = 52 + i * 265.5
        c.rect(x, 314, 246, 210, PANEL, 14, BORDER)
        c.rect(x + 18, 332, 34, 3.3, color, 1.5)
        c.text(x + 18, 352, number, 35, color, "code", width=210)
        c.text(x + 18, 407, label, 16, WHITE, "bold", width=210)
        c.lines(x + 18, 436, detail, 13.1, 19, SOFT, width=210)
    c.lines(52, 548, [
        "Standalone: orca · openclaw · opencode · pi · codex · OpenHands · t3code · cmux · sandcastle · gstack · qm · mistral-vibe",
        "Path-scoped #36: cursor/plugins/pstack",
    ], 10.6, 16, DIM, "mono", width=1045)
    c.dark_footer(
        f"{PUBLIC}  ·  {STARS} combined stars from 37 standalone repos  ·  #36 is path-scoped and excluded",
        right=DATE,
    )
    return c


def prompt_fragments(value, width):
    # Retain every source character. A space at a wrap stays with the previous fragment.
    fragments = []
    while len(value) > width:
        split = value.rfind(" ", 0, width) + 1
        split = split if split > len(value) - len(value.lstrip()) else width
        fragments.append(value[:split])
        value = value[split:]
    return [*fragments, value]


def prompt_card():
    c = Canvas(portrait=True)
    c.text(41, 29, f"RESEARCH NOTE  ·  REPO UPGRADE PROMPT  ·  {PUBLIC}  ·  3.06M STARS",
           10.2, MUTED, "code")
    c.rect(41, 57, 50, 50, INK, 12)
    c.text(66, 70, "38", 25, WHITE, "heavy", anchor="mt")
    c.text(105, 62, "Agentic Repo Playbook", 27, INK, "bold")
    c.text(105, 95, "A Week 1 prompt for coding agents", 12, MUTED, "bold")
    c.line([(41, 126), (879, 126)], RULE)
    c.line([(460, 143), (460, 943)], RULE)

    raw = PROMPT.read_text(encoding="utf-8")
    lines = raw.splitlines(keepends=True)
    size, leading, width = 10.45, 14.15, 404
    char_width = int(width / c.measure("M", size, "mono"))
    rows = [prompt_fragments(line.removesuffix("\n"), char_width) for line in lines]
    restored = "".join("".join(parts) + "\n" * line.endswith("\n") for parts, line in zip(rows, lines))
    if restored != raw:
        raise ValueError("Prompt wrapping changed source text")
    # Break before a numbered guardrail so readers can follow the prompt down each column.
    split = next(i for i, line in enumerate(lines) if line.startswith("2. One cached diff-scoped"))
    for x, start, stop in ((41, 0, split), (475, split, len(lines))):
        y = 146
        for parts in rows[start:stop]:
            for line in parts:
                if line:
                    tag = line.startswith("<")
                    color = LBLUE if line in ("<prompt>", "</prompt>") else LGREEN if tag else INK
                    c.text(x, y, line, size, color, "code" if tag else "mono", width=width)
                y += leading
        if y > 942:
            raise ValueError("Prompt text overlaps the receipts")

    c.rect(41, 957, 838, 107, "#f0faf6", 12, "#b2dfd0")
    c.text(55, 971, "38-REPO RECEIPTS", 10.5, LGREEN, "code")
    c.lines(55, 995, [
        'Orca calls tests the exception. Sandcastle’s lint-shrink.yml lowers lint and typecheck baselines.',
        "gstack’s self-eval found 58/100 solved with gstack and 61/99 without it.",
        f"{STARS} stars from 37 standalone repos. Path-scoped cursor/plugins/pstack is excluded.",
    ], 11.6, 18, MUTED, width=810)
    c.line([(41, 1090), (879, 1090)], RULE)
    c.text(41, 1106, "Plain-text prompt in distribution/upgrade-prompt.txt", 10, MUTED, "mono")
    c.text(879, 1106, DATE, 10, MUTED, "mono", anchor="rt")
    return c


def open_issue_chart():
    c = Canvas(dark=True)
    c.dark_header("FINDING 03  ·  CONTRIBUTOR GATING", "The Open-Issue Stress Test",
                  "GitHub’s open_issues_count covers open issues and open PRs. pi auto-closes unapproved intake on arrival.")
    x, width = 403, 560
    maximum = OPEN_ITEMS[0][1]
    for tick in range(0, 28001, 7000):
        gx = x + width * tick / maximum
        c.line([(gx, 164), (gx, 550)], "#1c2634")
        c.text(gx, 563, f"{tick // 1000}k" if tick else "0", 10, DIM, "mono", anchor="mt")
    for i, (name, count, detail, color, _) in enumerate(OPEN_ITEMS):
        y = 174 + i * 47
        if name == "earendil-works/pi":
            c.rect(40, y - 5, 1069, 43, "#102620", 10, "#1a6652")
        c.text(52, y, name, 16.6, WHITE, "code", width=335)
        c.text(52, y + 21, detail, 11.7, SOFT, width=335)
        c.rect(x, y + 3, width, 19, PANEL, 5, TRACK)
        bar = width * count / maximum
        c.rect(x, y + 3, bar, 19, color, min(5, bar / 2))
        c.text(x + bar + 10, y + 4, f"{count:,}", 16.3, color, "code")
        if name == "earendil-works/pi":
            c.pill(480, y + 0.5, "CODEX HAD 93.2× PI’S COUNT", GREEN, "#134333", size=9.7)
    c.dark_footer("Source: GitHub API open_issues_count (open issues + open PRs)  ·  Snapshot Nov 25, 2026 (cmux, orca, openclaw: Dec 7)")
    return c


def ci_chart():
    c = Canvas(dark=True)
    c.dark_header("FINDING 05  ·  CI ARCHITECTURE", "The CI Goldilocks Zone",
                  "GitHub Actions workflow counts across 38 public repos. Team size and CI scope vary.",
                  AMBER, "#3c290e")
    for x, y, height, fill, border in (
        (52, 177, 399, PANEL, BORDER),
        (409, 170, 414, "#10241e", "#1caa83"),
        (766, 177, 399, PANEL, BORDER),
    ):
        c.rect(x, y, 332, height, fill, 16, border)
    c.pill(70, 196, "0–1 YAML WORKFLOWS", RED, "#3b1c23")
    c.pill(428, 190, "8–30 YAML WORKFLOWS", GREEN, "#133d32")
    c.pill(785, 196, "36–247 WORKFLOWS", AMBER, "#3e2b13")
    c.text(70, 236, "Little or no public CI", 23, WHITE, "bold")
    c.text(428, 230, "Lean CI examples", 23, WHITE, "bold")
    c.text(785, 236, "Heavy CI stacks", 23, WHITE, "bold")
    examples = [
        ("21st-dev/1code", "0", ["One-way public mirror with no linter or tests.", "Seven weeks from creation to last push."]),
        ("obra/superpowers", "0", ["Runs an external CLI evaluation lab."]),
        ("slopus/happy", "1", ["A two-person core ships directly to main."]),
    ]
    for i, (repo, count, detail) in enumerate(examples):
        y = 275 + i * 91
        c.rect(69, y, 298, 78, "#0e141d", 9, BORDER)
        c.text(82, y + 12, repo, 14, WHITE, "code")
        c.text(353, y + 12, count, 14, RED, "code", anchor="rt")
        c.lines(82, y + 37, detail, 12.6, 17, SOFT, width=272)
    for i, (repo, count) in enumerate(LEAN_CI):
        y = 262 + i * 26
        c.rect(426, y, 298, 22, "#0f191b", 6, "#21453b")
        c.text(438, y + 4, repo, 12.6, WHITE, "code")
        c.text(712, y + 3, str(count), 14, GREEN, "code", anchor="rt")
    c.lines(428, 536, [
        "Path filters, one CI required aggregator,",
        "and one cached local check.",
    ], 12, 17, GREEN, "bold", width=298)
    for i, (repo, count) in enumerate(HEAVY_CI):
        y = 275 + i * 33
        c.rect(783, y, 298, 28, "#0e141d", 6, BORDER)
        c.text(796, y + 7, repo, 13.5, WHITE, "code")
        c.text(1068, y + 6, str(count), 14, AMBER, "code", anchor="rt")
    c.lines(785, 455, [
        "17 of 20 Nov 25 cmux commits touched",
        "CI, runner, or release infra (about",
        "12 of 20 on Dec 7). One maintainer",
        "authored 19 of the 20 on Nov 25.",
    ], 13.3, 19, SOFT, width=295)
    c.dark_footer("Source: .github/workflows/ YAML file counts and stored cmux commit subjects  ·  " + DATE)
    return c


def rollout():
    c = Canvas(dark=True)
    c.dark_header("ADOPTION PLAYBOOK  ·  WEEKS 1–3", "The Week 1 Patch and What Follows",
                  "Six changes from the audit of 38 public repos. Start with four in Week 1.",
                  GREEN, "#12392f")
    steps = [
        ("WEEK 1", "Keep AGENTS.md lean", [
            "Open with the check command and add one line",
            "(@AGENTS.md) in CLAUDE.md. Cite the PR.",
            'Include Orca’s “Tests are the exception” rule,',
            "Doc voice, good compromises, and Git safety.",
        ], "orca · openclaw · paseo · pi", GREEN),
        ("WEEK 1", "Run one cached check", [
            "Run your diff-scoped local check once.",
            "A cached pass is enough. Skip the full suite.",
            "Flag brittle mock/UI tests for removal",
            "in the PR plan.",
        ], "orca · t3code · paperclip", SKY),
        ("WEEK 1", "Show what ran in the PR", [
            "Add ## Observed / Not Run and ## Performance",
            'to the PR template. Allow “None, because ...”.',
            "Keep QA captures local and guard against",
            "tracked QA files where CI supports it.",
        ], "cmux · orca · oh-my-openagent", VIOLET),
        ("WEEK 1", "Seed REVIEW.md", [
            "Pull recurring review catches from real PRs.",
            "Skip the file when review history is unavailable.",
        ], "cmux", SKY),
        ("WEEK 2", "Baseline lint and typecheck", [
            "Baseline first. Enforce 3–5 real lint catches",
            "with per-file allowlists. Shrink only lint and",
            "typecheck counts. Skip rising coverage floors.",
            "Add a CI required aggregator for path-filtered",
            "CI. Consider zero-checkout pr-test-loc.",
        ], "sandcastle · codex · orca", AMBER),
        ("WEEK 3", "Add controls when triggered", [
            "Consider a 7-day npm cooldown for a shared",
            "lockfile with frequent dependency bumps.",
            "Add DB restore, prefix stability, verification",
            "isolation, or Claude + Codex skill checks only",
            "when the repo has the corresponding need.",
        ], "codex · paperclip · openclaw · OpenHands", VIOLET),
    ]
    for i, (week, label, lines, source, color) in enumerate(steps):
        x = 52 + (i % 3) * 355.5
        y = 178 + (i // 3) * 204
        c.rect(x, y, 335, 184, PANEL, 15, BORDER)
        c.rect(x + 17, y + 17, 58, 24, "#1b2938", 6, BORDER)
        c.text(x + 46, y + 24, week, 9.5, color, "code", anchor="mt")
        c.text(x + 86, y + 22, label, 16, WHITE, "bold", width=232)
        c.lines(x + 17, y + 54, lines, 13.2, 18, SOFT, width=301)
        c.text(x + 17, y + 158, source, 10.2, color, "mono", width=301)
    c.dark_footer(f"Week 1–3 rollout  ·  38 public repos  ·  Snapshot {DATE}")
    return c


def infographic():
    c = Canvas(portrait=True)
    c.circle(60, 45, 19, "#eafaf4", "#a6e1cc")
    star = [(0, -10), (3, -3), (10, -3), (5, 2), (7, 9),
            (0, 5), (-7, 9), (-5, 2), (-10, -3), (-3, -3)]
    c.draw.polygon([(c.px(60 + x), c.px(45 + y)) for x, y in star], LGREEN)
    c.text(89, 28, "How Top Agentic Coding Repos Stay Fast", 24, INK, "bold")
    c.text(89, 57, f"Primary-source GitHub API audit  ·  38 public repos  ·  {DATE}",
           10.2, MUTED, "mono")
    c.line([(40, 80), (880, 80)], RULE)

    c.text(40, 94, "1  Skill stacks, validation, and evaluation", 15, INK, "bold")
    skill_cards = [
        ("gstack · 100-task self-eval", "58/100 vs 61/99 solved", [
            "Opus 5.5 solved 58/100 with gstack",
            "and 61/99 without it. gstack also caps",
            "skill catalog tokens and logs egress.",
        ], LAMBER, "#fcf5e5"),
        ("mattpocock · skills & sandcastle", "Fresh context + lint shrink bot", [
            "Skills use fresh subagent context and",
            "validate YAML with the installer parser.",
            "Sandcastle lowers lint and typecheck",
            "baselines in lint-shrink.yml.",
        ], LGREEN, "#e9f7f1"),
        ("superpowers & pstack", "PR rejection and verification", [
            "superpowers reports 94% PR rejection",
            "in AGENTS.md, line 7. Upstream pstack",
            "ships TLA+ (30.6 KB) and, since Nov 29,",
            "Lean 4 proofs (60.8 KB). The mirror has",
            "them too. pstack-claude adds WatchPoll.lean.",
        ], LPURPLE, "#f0eafc"),
    ]
    for i, (tag, title, detail, color, tint) in enumerate(skill_cards):
        x = 40 + i * 283
        c.rect(x, 117, 274, 132, WASH, 11, RULE)
        c.rect(x + 11, 126, 252, 19, tint, 5)
        c.text(x + 17, 131, tag, 9.9, color, "code", width=240)
        c.text(x + 11, 155, title, 13.4, INK, "bold", width=252)
        c.lines(x + 11, 175, detail, 11.4, 13.5, MUTED, width=252)

    c.text(40, 267, "2  Lint rules, CI, and cited instructions", 15, INK, "bold")
    evidence = [
        ("openclaw · PR-cited AGENTS.md rules", [
            "openclaw caps its instructions at 20,000 characters. New rules",
            "cite their PR, issue or commit in the PR body. paseo: Doc voice.",
        ], LGREEN),
        ("opencode · Custom lint rules", [
            "oxlint and ast-grep catch repeat mistakes. emdash configures",
            "its linter to ignore inline eslint-disable directives.",
        ], LBLUE),
        ("OpenHands · Independent verification", [
            "verify-skill-isolation.yml blocks mixed app and QA-skill edits.",
            "stryker-diff.mjs targets changed production TS files.",
        ], LPURPLE),
        ("oh-my-openagent & OpenSpec · Evidence", [
            "oh-my-openagent gitignores .omo/evidence/ and audits it in CI.",
            "OpenSpec checks the number of modules loaded at CLI startup.",
        ], LAMBER),
    ]
    for i, (title, detail, color) in enumerate(evidence):
        x, y = 40 + (i % 2) * 425, 290 + (i // 2) * 71
        c.rect(x, y, 415, 64, WASH, 10, RULE)
        c.rect(x, y + 11, 3, 42, color, 1.5)
        c.text(x + 13, y + 10, title, 12.8, INK, "bold", width=390)
        c.lines(x + 13, y + 29, detail, 11.6, 15, MUTED, width=390)

    c.text(40, 447, "3  The Open-Issue Stress Test", 15, INK, "bold")
    c.text(40, 469, "GitHub’s open_issues_count includes open issues and open PRs. pi auto-closes unapproved intake.",
           11.8, MUTED, width=840)
    c.rect(40, 490, 840, 235, WASH, 12, RULE)
    for i, (name, count, detail, _, color) in enumerate(OPEN_ITEMS):
        y = 501 + i * 27
        if name == "earendil-works/pi":
            c.rect(48, y - 2, 824, 24, "#e9f8f3", 6, "#b2dfd0")
        c.text(55, y + 3, name, 11.1, INK, "code", width=145)
        c.text(202, y + 3, detail, 10.4, MUTED, width=210)
        c.rect(419, y + 3, 375, 12, "#e4eaf1", 4)
        bar = 375 * count / OPEN_ITEMS[0][1]
        c.rect(419, y + 3, bar, 12, color, min(4, bar / 2))
        c.text(427 + bar, y + 3, f"{count:,}", 11.1, color, "code")

    c.text(40, 747, "4  CI workflow ranges and standalone repo status", 15, INK, "bold")
    c.rect(40, 770, 491, 216, WASH, 11, RULE)
    c.text(52, 784, "YAML FILES IN .github/workflows/", 9.9, MUTED, "code")
    ranges = [
        ("0–1", ["1code 0 · superpowers 0 · happy 1",
                 "superpowers runs an external CLI evaluation lab."], LRED, "#fbefee", "#f0cbcc"),
        ("8–30", ["sandcastle 8 · qm 9 · paseo 12 · pi 16 · spec-kit 19",
                  "Paradev 22 · opencode 24 · OpenHands 25 · codex 28 · t3code 29"],
         LGREEN, "#eaf8f2", "#b8ded3"),
        ("36–247", ["gstack 36 · gemini-cli 47 · orca 57 · openclaw 134 · cmux 247",
                    "17 of 20 sampled Nov 25 cmux commits touched CI, runners,",
                    "or releases (about 12 of 20 on Dec 7)."],
         LAMBER, "#fcf5e6", "#ead6b2"),
    ]
    for y, (label, detail, color, tint, outline) in zip((806, 856, 906), ranges):
        c.rect(52, y, 467, 45 if len(detail) == 2 else 67, tint, 8, outline)
        c.text(61, y + 13, label, 15, color, "code", width=70)
        c.lines(132, y + 9, detail, 10.9, 15, INK, width=377)
    c.rect(544, 770, 336, 216, "#fcf5f5", 11, "#ecc7c9")
    c.text(558, 784, "4 STANDALONE REPOS ARCHIVED OR SUNSETTING", 9.7, LRED, "code", width=307)
    archived = [
        ("21st-dev/1code · Archived", "One-way mirror. No public CI, linter, or tests."),
        ("BloopAI/vibe-kanban · Sunsetting", "30 Rust crates, ElectricSQL, WebRTC, and Tauri."),
        ("RooCodeInc/Roo-Code · Archived", "Stayed coupled to its VS Code extension."),
        ("gsd-build/get-shit-done · Archived", "README points to open-gsd after a compromise warning."),
    ]
    for i, (title, detail) in enumerate(archived):
        y = 809 + i * 42
        c.text(558, y, title, 11.8, INK, "bold", width=309)
        c.text(558, y + 15, detail, 10.7, MUTED, width=309)

    c.line([(40, 1009), (880, 1009)], INK, 1.25)
    metrics = [
        ("38", "public repos", "37 standalone + 1 path-scoped"),
        (STARS, "combined stars", "From 37 standalone repos"),
        ("93.2×", "open item ratio", "codex 28,619 vs pi 307"),
        ("58 vs 61", "gstack self-eval", "58/100 with · 61/99 without"),
        ("4 / 37", "archived or sunsetting", "Standalone repos"),
    ]
    for i, (number, label, detail) in enumerate(metrics):
        x = 40 + 168 * i
        c.text(x, 1026, number, 24, INK, "heavy", width=162)
        c.text(x, 1058, label, 11.8, LGREEN, "bold", width=162)
        c.text(x, 1076, detail, 10.3, MUTED, width=162)
    c.line([(40, 1101), (880, 1101)], RULE)
    c.text(40, 1116, "Path-scoped cursor/plugins/pstack is excluded from the star total.", 10.3, MUTED, "mono")
    c.text(880, 1116, SOURCE, 10.3, MUTED, "mono", anchor="rt")
    return c


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ASSETS)
    output = parser.parse_args().output_dir
    output.mkdir(parents=True, exist_ok=True)
    renders = (
        ("x-article-cover-light", article_cover),
        ("00-cover-hero", hero),
        ("x-card-1-prompt", prompt_card),
        ("x-card-2-infographic", infographic),
        ("01-open-issue-stress-test", open_issue_chart),
        ("02-ci-goldilocks-zone", ci_chart),
        ("03-six-changes-this-week", rollout),
    )
    with TemporaryDirectory(dir=output) as scratch:
        for name, render in renders:
            target = Path(scratch) / f"{name}.png"
            asset = render()
            asset.save(target)
            print(f"{target.name}: {asset.size[0]} × {asset.size[1]}, {target.stat().st_size:,} bytes")
        for target in Path(scratch).glob("*.png"):
            target.replace(output / target.name)


if __name__ == "__main__":
    main()
