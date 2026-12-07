#!/usr/bin/env python3
"""
uxelle slop_scan — static scanner for AI-slop patterns and CSS validation rules.

Scans CSS/SCSS/LESS/HTML/JSX/TSX/JS/TS/Vue/Svelte/Astro/MDX files and reports
findings with rule ids matching references/06-anti-slop.md. Produces a 0–100
score. Exit code 1 when any error is found or the score is below --fail-under.

Usage:
  python3 slop_scan.py src/ app/ --tokens src/styles/tokens.css --fail-under 85
  python3 slop_scan.py index.html styles.css --json > slop.json

Suppress a finding (with a reason) on the same line or the line above:
  /* uxelle-ignore SLOP-RADIUS: pill buttons are part of the brand */
Suppress a rule for a whole file:
  /* uxelle-ignore-file TOKEN-COLOR: chart palette file */

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, asdict, field

EXTS = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".jsx", ".tsx", ".js",
        ".ts", ".mjs", ".vue", ".svelte", ".astro", ".mdx"}
STYLE_EXTS = {".css", ".scss", ".sass", ".less"}
MARKUP_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", ".output",
             "out", "coverage", "vendor", ".turbo", ".vercel", "uxelle-audit", "__pycache__"}
TOKEN_NAME_HINTS = ("token", "theme", "variables", "vars", "palette", "tailwind.config", "design-system")

SEVERITY_WEIGHT = {"error": 8, "warn": 3, "info": 1}
RULE_CAP = {"error": 24, "warn": 9, "info": 3}  # max penalty one rule can cost

# ---------------------------------------------------------------- patterns
PURPLE_HEX = r"#(?:6366f1|8b5cf6|a855f7|7c3aed|667eea|764ba2|9333ea|4f46e5|c084fc|a78bfa|818cf8|6d28d9|5b21b6|7e22ce|d946ef|c026d3)\b"
RE_TW_PURPLE_GRAD = re.compile(r"\b(?:from|via)-(?:indigo|violet|purple|fuchsia)-\d{2,3}\b.*\bto-(?:blue|purple|pink|indigo|violet|fuchsia|cyan|sky)-\d{2,3}\b"
                               r"|\bfrom-(?:blue|sky|cyan|pink)-\d{2,3}\b.*\bto-(?:indigo|violet|purple|fuchsia)-\d{2,3}\b")
RE_CSS_PURPLE_GRAD = re.compile(r"gradient\([^;]*" + PURPLE_HEX, re.I)
RE_GRADTEXT = re.compile(r"\bbg-clip-text\b|background-clip:\s*text|-webkit-background-clip:\s*text", re.I)
RE_GLOW = re.compile(r"\bblur-3xl\b|\bblur-\[(?:[4-9]\d|\d{3,})px\]|filter:\s*blur\(\s*(?:[4-9]\d|\d{3,})px", re.I)
RE_TW_DEFAULT = re.compile(r"\b(?:bg|text|border|ring|from|to|via|fill|stroke)-(?:indigo|violet|purple)-(?:400|500|600|700)\b")
RE_CENTER = re.compile(r"\btext-center\b|text-align:\s*center", re.I)
RE_BIG_RADIUS = re.compile(r"\brounded-(?:2xl|3xl)\b")
RE_BIG_SHADOW = re.compile(r"\bshadow-(?:xl|2xl)\b")
RE_GLASS = re.compile(r"\bbackdrop-blur(?:-\w+)?\b|backdrop-filter:\s*blur", re.I)
RE_HOVER_SCALE = re.compile(r"\bhover:scale-(?:105|110|\[1\.0[5-9]\]|\[1\.1\d?\])\b|:hover[^{]*\{[^}]*scale\(\s*1\.(?:0[5-9]|1)", re.I)
RE_SCALE_DECL = re.compile(r"(?:transform:\s*scale|scale:)\s*\(?\s*1\.(?:0[5-9]|1)\b", re.I)
RE_EMOJI = re.compile("[\U0001F300-\U0001FAFF✨⚡⭐✅❌❤]")
RE_SPARKLE = re.compile(r"✨|\bSparkles?\b(?=[\s,}/>])")
RE_LOREM = re.compile(r"\blorem ipsum\b|\bdolor sit amet\b", re.I)
RE_PLACEHOLDER = re.compile(r"placehold\.co|via\.placeholder\.com|placeholder\.com/|picsum\.photos|source\.unsplash\.com|placekitten\.com|dummyimage\.com|loremflickr\.com", re.I)
RE_FAKE = re.compile(r"\b\d{1,3}(?:,\d{3})+\+|\b\d+(?:\.\d+)?\s?[kKmM]\+\s+(?:users|customers|teams|companies|developers|creators|businesses|downloads)"
                     r"|\b99\.9+\s?%|\b4\.[6-9]\s?(?:/\s?5|★|stars?|rating)|\btrusted by\b", re.I)
SLOP_PHRASES = [
    "unlock", "unleash", "elevate", "empower", "supercharge", "revolutioni[sz]e", "transform your",
    "seamless(?:ly)?", "effortless(?:ly)?", "cutting[- ]edge", "state[- ]of[- ]the[- ]art", "game[- ]chang(?:er|ing)",
    "next[- ]level", "harness the power", "in today'?s fast[- ]paced", "all[- ]in[- ]one solution", "blazing(?:ly)? fast",
    "leverage", "streamline", "delve", "tapestry", "embark", "realm", "world[- ]class", "best[- ]in[- ]class",
    "innovative solution", "reimagined", "built for the future", "designed for you", "skyrocket", "10x your",
]
RE_COPY = re.compile(r"\b(?:" + "|".join(SLOP_PHRASES) + r")\b", re.I)

RE_COLOR_LIT = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch)\(\s*[\d.]+[^)]*\)")
RE_CUSTOM_PROP_DEF = re.compile(r"^\s*--[\w-]+\s*:")
RE_TW_ARBITRARY_COLOR = re.compile(r"\b(?:bg|text|border|from|to|via|fill|stroke|ring|shadow|outline|decoration)-\[(?:#|rgb|hsl|oklch)")
RE_SPACING_DECL = re.compile(r"\b(?:margin|padding|gap|row-gap|column-gap|inset|margin-(?:top|right|bottom|left|inline|block)(?:-start|-end)?|padding-(?:top|right|bottom|left|inline|block)(?:-start|-end)?)\s*:\s*([^;{}]+)", re.I)
RE_TW_SPACING_ARB = re.compile(r"\b-?(?:p|px|py|pt|pr|pb|pl|m|mx|my|mt|mr|mb|ml|gap|gap-x|gap-y|space-x|space-y|inset|top|left|right|bottom)-\[(-?\d+(?:\.\d+)?)px\]")
RE_PX = re.compile(r"(-?\d+(?:\.\d+)?)px")
RE_FONT_SIZE_DECL = re.compile(r"font-size\s*:\s*([^;{}]+)", re.I)
RE_TW_TEXT_SIZE = re.compile(r"\btext-(xs|sm|base|lg|xl|[2-9]xl|\[[^\]]+\])(?=[\s\"'`}])")
RE_RADIUS_DECL = re.compile(r"border-(?:[a-z-]*-)?radius\s*:\s*([^;{}]+)", re.I)
RE_TW_RADIUS = re.compile(r"\brounded(?:-(?:t|r|b|l|tl|tr|bl|br|s|e|ss|se|es|ee))?(?:-(none|sm|md|lg|xl|2xl|3xl|full|\[[^\]]+\]))?(?=[\s\"'`}])")
RE_SHADOW_DECL = re.compile(r"box-shadow\s*:\s*([^;{}]+)", re.I)
RE_TW_SHADOW = re.compile(r"\bshadow(?:-(sm|md|lg|xl|2xl|inner|none|\[[^\]]+\]))?(?=[\s\"'`}])")
RE_TRANSITION_ALL = re.compile(r"transition(?:-property)?\s*:\s*all\b|\btransition-all\b|transition\s*=\s*\{?\s*[\"']all", re.I)
RE_ANIM_LAYOUT = re.compile(r"transition(?:-property)?\s*:[^;{}]*\b(?:width|height|top|left|right|bottom|margin|padding|max-height)\b|\btransition-\[(?:width|height|top|left|margin|padding|max-height)", re.I)
RE_MOTION_PRESENT = re.compile(r"@keyframes|\banimation\s*:|\btransition\s*:|\btransition(?:-\w+)?\b(?=[\s\"'`])|\banimate-\w+|from\s+[\"'](?:motion/react|framer-motion|gsap|@react-spring|lenis|animejs)|\bgsap\.", re.I)
RE_MOTION_REDUCE = re.compile(r"prefers-reduced-motion|\bmotion-(?:reduce|safe):|useReducedMotion|reducedMotion\s*=|matchMedia\([^)]*reduce", re.I)
RE_OUTLINE_NONE = re.compile(r"outline\s*:\s*(?:none|0)\b|\boutline-(?:none|0)\b", re.I)
RE_FOCUS_VISIBLE = re.compile(r"focus-visible", re.I)
RE_IMPORTANT = re.compile(r"!important")
RE_ZINDEX = re.compile(r"z-index\s*:\s*(\d+)|\bz-\[(\d+)\]")
RE_PX_FONT = re.compile(r"font-size\s*:\s*\d+(?:\.\d+)?px", re.I)
RE_VH = re.compile(r"\b100vh\b|\bh-screen\b|\bmin-h-screen\b")
RE_IMG_TAG = re.compile(r"<(img|Image)\b([^>]*?)/?>", re.S)
RE_DURATION_TW = re.compile(r"\bduration-(\d+)\b")
RE_DURATION_CSS = re.compile(r"transition(?:-duration)?\s*:[^;{}]*?(?<![\d.\w-])(\d*\.?\d+)(ms|s)\b", re.I)
RE_FONT_FAMILY = re.compile(r"font-family\s*:\s*([^;{}]+)|fontFamily\s*[:=]\s*\{?\s*[\[\"']?([^\]\"'}]+)|family=([A-Za-z+]+)|import\s*\{\s*([\w\s,]+)\}\s*from\s*[\"']next/font/google", re.I)
RE_SUPPRESS = re.compile(r"uxelle-ignore\s+([A-Z0-9_,\s-]+?)(?::|\*/|\}|-->|$)")
RE_SUPPRESS_FILE = re.compile(r"uxelle-ignore-file\s+([A-Z0-9_,\s-]+?)(?::|\*/|\}|-->|$)")

DEFAULT_FONTS = {"inter", "roboto", "arial", "helvetica", "helvetica neue", "poppins", "open sans", "montserrat",
                 "system-ui", "-apple-system", "blinkmacsystemfont", "segoe ui", "ui-sans-serif", "sans-serif",
                 "lato", "noto sans", "ubuntu", "cantarell", "oxygen", "apple color emoji", "segoe ui emoji",
                 "segoe ui symbol", "noto color emoji", "serif", "monospace", "ui-monospace", "var", "inherit",
                 "initial", "unset", "geist_fallback", "sfmono-regular", "menlo", "consolas", "courier new"}
OVERUSED_FONTS = {"space grotesk", "poppins", "montserrat", "clash display", "playfair display"}

SPACING_ALLOWED_SMALL = {0.0, 0.5, 1.0, 2.0, 3.0}  # hairlines, borders, optical nudges


@dataclass
class Finding:
    rule: str
    severity: str
    file: str
    line: int
    message: str
    fix: str
    snippet: str = ""


@dataclass
class Project:
    findings: list = field(default_factory=list)
    font_sizes: set = field(default_factory=set)
    radii: set = field(default_factory=set)
    shadows: set = field(default_factory=set)
    colors: set = field(default_factory=set)
    token_colors: set = field(default_factory=set)
    fonts: set = field(default_factory=set)
    counts: dict = field(default_factory=lambda: defaultdict(list))  # rule -> [(file, line, snippet)]
    motion_present: tuple | None = None
    motion_reduce: bool = False
    files_scanned: int = 0


# ---------------------------------------------------------------- helpers
def iter_files(paths, excludes):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".") and not any(x in os.path.join(root, d) for x in excludes)]
            for f in files:
                full = os.path.join(root, f)
                ext = os.path.splitext(f)[1].lower()
                if ext in EXTS and ".min." not in f and not any(x in full for x in excludes):
                    yield full


def is_token_file(path, token_paths):
    ap = os.path.abspath(path)
    if ap in token_paths:
        return True
    base = os.path.basename(path).lower()
    return any(h in base for h in TOKEN_NAME_HINTS)


def suppressed(rule, lines, idx, file_suppress):
    if rule in file_suppress or "ALL" in file_suppress:
        return True
    for j in (idx, idx - 1):
        if 0 <= j < len(lines):
            m = RE_SUPPRESS.search(lines[j])
            if m:
                rules = {r.strip() for r in re.split(r"[,\s]+", m.group(1)) if r.strip()}
                if rule in rules or "ALL" in rules:
                    return True
    return False


def norm(v: str) -> str:
    return re.sub(r"\s+", " ", v.strip().lower().replace("!important", "").strip())


def snippet(line: str) -> str:
    s = line.strip()
    return s if len(s) <= 140 else s[:137] + "..."


# ---------------------------------------------------------------- scan
def scan_file(path, proj: Project, token_paths, root_for_display):
    ext = os.path.splitext(path)[1].lower()
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError as e:
        print(f"warning: cannot read {path}: {e}", file=sys.stderr)
        return
    proj.files_scanned += 1
    disp = os.path.relpath(path, root_for_display) if root_for_display else path
    lines = text.splitlines()
    token_file = is_token_file(path, token_paths)
    is_style = ext in STYLE_EXTS
    is_markup = ext in MARKUP_EXTS or ext in {".js", ".ts", ".mjs"}
    file_suppress = set()
    for m in RE_SUPPRESS_FILE.finditer(text):
        file_suppress |= {r.strip() for r in re.split(r"[,\s]+", m.group(1)) if r.strip()}

    def add(rule, sev, i, msg, fix, line_text=""):
        if suppressed(rule, lines, i, file_suppress):
            return
        proj.findings.append(Finding(rule, sev, disp, i + 1, msg, fix, snippet(line_text)))

    def count(rule, i, line_text):
        if not suppressed(rule, lines, i, file_suppress):
            proj.counts[rule].append((disp, i + 1, snippet(line_text)))

    has_focus_visible = bool(RE_FOCUS_VISIBLE.search(text))
    outline_flagged = False
    important_count = 0
    depth = 0
    reduce_start = None
    reduce_opened = False

    for i, line in enumerate(lines):
        low = line.lower()

        # ---- colour / gradient slop
        if RE_TW_PURPLE_GRAD.search(line) or RE_CSS_PURPLE_GRAD.search(line):
            add("SLOP-GRAD", "error", i, "Default AI purple/indigo/violet gradient.",
                "Use the brand's own colour tuned in OKLCH; if a gradient is needed, pair hues that are not the indigo→purple default and keep it subtle.", line)
        if RE_GRADTEXT.search(line):
            count("SLOP-GRADTEXT", i, line)
        if RE_GLOW.search(line):
            add("SLOP-GLOW", "warn", i, "Large blur glow/blob — classic decorative AI hero orb.",
                "Remove it, or replace with lighting that relates to the product (e.g. a soft radial light behind a real screenshot).", line)
        for _ in RE_TW_DEFAULT.finditer(line):
            count("SLOP-TWDEFAULT", i, line)
        if RE_CENTER.search(line):
            count("SLOP-CENTER", i, line)
        if RE_BIG_RADIUS.search(line):
            count("SLOP-RADIUS", i, line)
        if RE_BIG_SHADOW.search(line):
            count("SLOP-SHADOW", i, line)
        if RE_GLASS.search(line):
            count("SLOP-GLASS", i, line)
        if RE_HOVER_SCALE.search(line) or RE_SCALE_DECL.search(line):
            count("SLOP-SCALE", i, line)

        # ---- content / assets
        if is_markup:
            if RE_EMOJI.search(line) and not line.lstrip().startswith(("//", "/*", "*", "<!--")):
                add("SLOP-EMOJI", "warn", i, "Emoji used in UI markup (icons/headings).",
                    "Use one consistent icon set with stroke matched to the text weight, or custom marks.", line)
            if RE_SPARKLE.search(line):
                add("SLOP-SPARKLE", "warn", i, "Sparkle icon/emoji — the cliché symbol for 'AI'.",
                    "Show what the AI actually does (a before→after, a real output) instead of a sparkle.", line)
            for m in RE_COPY.finditer(line):
                # skip code identifiers like `leverageScore` — the \b match already avoids most; skip import lines
                if re.match(r"\s*(import|export|const|let|var|function)\b", line):
                    break
                add("SLOP-COPY", "warn", i, f"Generic marketing phrase: “{m.group(0)}”.",
                    "Say what it does, for whom, with a concrete noun or number. Make the headline falsifiable.", line)
            if RE_FAKE.search(line):
                add("SLOP-FAKE", "warn", i, "Social-proof claim — verify it is real.",
                    "Use only real, sourced numbers/logos/testimonials, or mark clearly as a placeholder for the client.", line)
        if RE_LOREM.search(line):
            add("SLOP-LOREM", "error", i, "Lorem ipsum / placeholder text.", "Write real, product-specific copy at realistic length.", line)
        if RE_PLACEHOLDER.search(line):
            add("SLOP-PLACEHOLDER", "error", i, "Placeholder image service.", "Use real, art-directed images (or a designed empty/illustration state).", line)

        # ---- token discipline
        if not token_file and not RE_CUSTOM_PROP_DEF.match(line):
            in_style_context = is_style or "style" in low or "class" in low or "css" in low or RE_TW_ARBITRARY_COLOR.search(line)
            if in_style_context:
                for m in RE_COLOR_LIT.finditer(line):
                    lit = m.group(0)
                    # var(--x, #fff) fallbacks are fine
                    pre = line[:m.start()]
                    if pre.rstrip().endswith(",") and "var(" in pre:
                        continue
                    add("TOKEN-COLOR", "warn", i, f"Hard-coded colour {lit} outside the token file.",
                        "Reference a role token (e.g. var(--color-text-muted)) defined in the token file.", line)
                    break
        for m in RE_COLOR_LIT.finditer(line):
            (proj.token_colors if token_file else proj.colors).add(m.group(0).lower())

        if is_style or "style" in low:
            for m in RE_SPACING_DECL.finditer(line):
                vals = [float(x) for x in RE_PX.findall(m.group(1))]
                bad = [v for v in vals if abs(v) not in SPACING_ALLOWED_SMALL and abs(v) % 4 != 0]
                if bad:
                    add("TOKEN-SPACE", "warn", i, f"Off-grid spacing {', '.join(f'{b:g}px' for b in bad)}.",
                        "Use the 4px scale (4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128) via spacing tokens.", line)
        for m in RE_TW_SPACING_ARB.finditer(line):
            v = abs(float(m.group(1)))
            if v not in SPACING_ALLOWED_SMALL and v % 4 != 0:
                add("TOKEN-SPACE", "warn", i, f"Off-grid arbitrary spacing {m.group(0)}.", "Use a scale step instead of an arbitrary value.", line)

        # ---- scale collection
        for m in RE_FONT_SIZE_DECL.finditer(line):
            v = norm(m.group(1))
            if not v.startswith(("inherit", "var(")):
                proj.font_sizes.add(v)
        for m in RE_TW_TEXT_SIZE.finditer(line):
            proj.font_sizes.add("tw:" + m.group(1))
        for m in RE_RADIUS_DECL.finditer(line):
            v = norm(m.group(1))
            if v not in {"0", "0px", "50%", "9999px", "999px", "100%", "inherit"} and not v.startswith("var("):
                proj.radii.add(v)
        if is_markup:
            for m in RE_TW_RADIUS.finditer(line):
                size = m.group(1) or "default"
                if size not in {"none", "full"}:
                    proj.radii.add("tw:" + size)
            for m in RE_TW_SHADOW.finditer(line):
                size = m.group(1) or "default"
                if size != "none":
                    proj.shadows.add("tw:" + size)
        for m in RE_SHADOW_DECL.finditer(line):
            v = norm(m.group(1))
            if v not in {"none", "inherit"} and not v.startswith("var("):
                proj.shadows.add(v)
        for m in RE_FONT_FAMILY.finditer(line):
            raw = next(g for g in m.groups() if g)
            for fam in re.split(r"[,+]| ", raw) if m.group(3) else re.split(r",", raw):
                f = fam.strip().strip("\"'` ").lower().replace("_", " ")
                if f and not f.startswith("var(") and not f.startswith("--"):
                    proj.fonts.add(f)

        # ---- CSS validation rules
        if RE_TRANSITION_ALL.search(line):
            add("TRANSITION-ALL", "warn", i, "transition: all animates every property (janky, surprising).",
                "List the properties: transition: opacity var(--dur-fast) var(--ease-out), transform var(--dur-fast) var(--ease-out).", line)
        if RE_ANIM_LAYOUT.search(line):
            add("ANIM-LAYOUT", "warn", i, "Animating a layout property (width/height/top/left/margin/padding).",
                "Animate transform/opacity instead (scale, translate, clip-path), or use grid-template-rows 0fr→1fr for accordions.", line)
        if RE_MOTION_PRESENT.search(line) and proj.motion_present is None:
            proj.motion_present = (disp, i + 1)
        if RE_MOTION_REDUCE.search(line):
            proj.motion_reduce = True
        if RE_OUTLINE_NONE.search(line) and not has_focus_visible and not outline_flagged:
            add("FOCUS-NONE", "error", i, "Focus outline removed with no :focus-visible replacement in this file.",
                "Add a designed :focus-visible style (2–3px outline in the accent, 2px offset) — never remove focus without replacing it.", line)
            outline_flagged = True
        # !important is legitimate inside a reduced-motion reset block, so don't count it there
        if "prefers-reduced-motion" in low and reduce_start is None:
            reduce_start = depth
        if reduce_start is None:
            important_count += len(RE_IMPORTANT.findall(line))
        depth += line.count("{") - line.count("}")
        if reduce_start is not None:
            if depth > reduce_start:
                reduce_opened = True
            elif reduce_opened:
                reduce_start, reduce_opened = None, False
        for m in RE_ZINDEX.finditer(line):
            v = int(m.group(1) or m.group(2))
            if v > 100:
                add("ZINDEX", "warn", i, f"z-index {v} — magic number outside a layering scale.",
                    "Define a z-index scale token set (e.g. --z-dropdown: 20; --z-modal: 50; --z-toast: 60).", line)
        if RE_PX_FONT.search(line):
            add("PX-FONT", "info", i, "Font size in px blocks user font scaling.", "Use rem, or clamp() with rem bounds for fluid type.", line)
        if RE_VH.search(line):
            add("VH-MOBILE", "info", i, "100vh / h-screen jumps on mobile browsers as the toolbar shows/hides.",
                "Use 100dvh / 100svh (Tailwind: h-dvh, min-h-dvh, min-h-svh).", line)
        for m in RE_DURATION_TW.finditer(line):
            if int(m.group(1)) > 1000:
                add("DURATION", "info", i, f"{m.group(0)} is slow for UI.", "UI transitions 100–500ms; reveals ≤ 1000ms.", line)
        for m in RE_DURATION_CSS.finditer(line):
            ms = float(m.group(1)) * (1000 if m.group(2).lower() == "s" else 1)
            if ms > 1000:
                add("DURATION", "info", i, f"Transition of {ms:g}ms is slow for UI.", "UI transitions 100–500ms; reveals ≤ 1000ms.", line)

    if important_count > 3 and is_style:
        add("IMPORTANT", "info", 0, f"{important_count} uses of !important in this file.", "Fix specificity instead; keep !important for utilities and reduced-motion resets.")

    # ---- image tags (multi-line aware)
    if ext in MARKUP_EXTS:
        for m in RE_IMG_TAG.finditer(text):
            attrs = m.group(2)
            ln = text.count("\n", 0, m.start())
            if not re.search(r"\balt\s*=", attrs):
                add("ALT", "error", ln, f"<{m.group(1)}> without alt.", 'Add descriptive alt text, or alt="" if purely decorative.', m.group(0))
            has_dims = (re.search(r"\bwidth\s*=", attrs) and re.search(r"\bheight\s*=", attrs)) or re.search(r"\bfill\b|aspect-|aspect-ratio|aspectRatio", attrs)
            if not has_dims:
                add("IMG-DIM", "warn", ln, f"<{m.group(1)}> without width/height or aspect-ratio (layout shift).",
                    "Set width and height attributes (or an aspect-ratio) so the browser reserves space.", m.group(0))


def finalize(proj: Project):
    F = proj.findings

    def agg(rule, sev, threshold, msg, fix):
        items = proj.counts.get(rule, [])
        if len(items) > threshold:
            f, ln, snip = items[threshold] if len(items) > threshold else items[0]
            F.append(Finding(rule, sev, f, ln, msg.format(n=len(items)), fix, snip))

    agg("SLOP-GRADTEXT", "warn", 1, "Gradient text used {n} times (allow 1, only if meaningful).", "Keep solid text; reserve one gradient for a single meaningful word, if any.")
    agg("SLOP-TWDEFAULT", "warn", 4, "Default Tailwind indigo/violet/purple used {n} times as the brand colour.", "Define a brand palette in the theme (OKLCH) and use role tokens (bg-primary, text-on-primary).")
    agg("SLOP-CENTER", "warn", 12, "Centred text used {n} times — centre-everything layout.", "Left-align most content; centre only short ceremonial blocks.")
    agg("SLOP-RADIUS", "warn", 15, "rounded-2xl/3xl used {n} times — same big radius on everything.", "Use a radius scale by component size (e.g. 6px controls, 12px cards, 20px media) defined as tokens.")
    agg("SLOP-SHADOW", "warn", 6, "Heavy shadows (xl/2xl) used {n} times.", "Use a 3–5 step elevation scale; prefer borders/background shifts for most separation.")
    agg("SLOP-GLASS", "warn", 3, "Backdrop blur used {n} times — glassmorphism overuse.", "Keep glass to 1–3 floating layers over real content, with contrast-checked text and a solid fallback.")
    agg("SLOP-SCALE", "warn", 3, "Hover scale-up used {n} times.", "Use subtler, more meaningful feedback (colour/border/shadow/content reveal); scale at most one hero element.")

    if len(proj.font_sizes) > 10:
        F.append(Finding("SCALE-FONT", "warn", "(project)", 0, f"{len(proj.font_sizes)} distinct font sizes (max 10).",
                         "Define a modular type scale as tokens and map every size to it.", ", ".join(sorted(proj.font_sizes))[:140]))
    if len(proj.radii) > 4:
        F.append(Finding("SCALE-RADIUS", "warn", "(project)", 0, f"{len(proj.radii)} distinct border radii (max 4 + 0 + pill).",
                         "Pick a radius scale tied to component size and use only those tokens.", ", ".join(sorted(proj.radii))[:140]))
    if len(proj.shadows) > 5:
        F.append(Finding("SCALE-SHADOW", "warn", "(project)", 0, f"{len(proj.shadows)} distinct shadows (max 5).",
                         "Define elevation tokens (--shadow-1 … --shadow-4) and use only those.", ""))
    strip_alpha = lambda cs: {re.sub(r"(#[0-9a-f]{6})[0-9a-f]{2}$", r"\1", c) for c in cs}
    distinct_colors, distinct_tokens = strip_alpha(proj.colors), strip_alpha(proj.token_colors)
    if len(distinct_colors) > 24 or len(distinct_tokens) > 48:  # token files hold light + dark themes
        F.append(Finding("SCALE-COLOR", "info", "(project)", 0, f"{len(distinct_colors)} colour literals in components, {len(distinct_tokens)} in token files (aim ≤ 24 / ≤ 48 incl. dark theme).",
                         "Consolidate into a role-based palette; derive variants with alpha or color-mix().", ""))

    fonts = {f for f in proj.fonts if f}
    custom = {f for f in fonts if f not in DEFAULT_FONTS}
    if fonts and not custom:
        F.append(Finding("SLOP-FONT", "warn", "(project)", 0, "Only default fonts in use (" + ", ".join(sorted(fonts))[:80] + ") — no typographic identity.",
                         "Choose a display face from the style library (e.g. Instrument Serif, Bricolage Grotesque, Geist) and pair it with a tuned UI face.", ""))
    over = custom & OVERUSED_FONTS
    if over:
        F.append(Finding("SLOP-FONT", "info", "(project)", 0, "Overused display font(s): " + ", ".join(sorted(over)) + ".",
                         "Fine if deliberate — otherwise pick a less ubiquitous face that fits the chosen style.", ""))

    if proj.motion_present and not proj.motion_reduce:
        f, ln = proj.motion_present
        F.append(Finding("MOTION-REDUCE", "error", f, ln, "Animations/transitions present but no prefers-reduced-motion handling anywhere.",
                         "Add @media (prefers-reduced-motion: reduce) overrides (or motion-reduce: variants / useReducedMotion / MotionConfig reducedMotion=\"user\").", ""))


def score(findings):
    per_rule = defaultdict(float)
    for f in findings:
        per_rule[(f.rule, f.severity)] += SEVERITY_WEIGHT[f.severity]
    penalty = sum(min(v, RULE_CAP[sev]) for (rule, sev), v in per_rule.items())
    return max(0, round(100 - penalty))


def main():
    ap = argparse.ArgumentParser(description="uxelle anti-AI-slop & CSS validation scanner")
    ap.add_argument("paths", nargs="+", help="files or directories to scan")
    ap.add_argument("--tokens", action="append", default=[], help="design token file(s); raw colours allowed there")
    ap.add_argument("--exclude", action="append", default=[], help="substring of paths to skip (repeatable)")
    ap.add_argument("--fail-under", type=int, default=None, help="exit 1 if score is below this (and on any error)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--max-per-rule", type=int, default=8, help="max findings shown per rule in text output")
    args = ap.parse_args()

    token_paths = {os.path.abspath(t) for t in args.tokens}
    proj = Project()
    root = os.path.commonpath([os.path.abspath(p) for p in args.paths]) if args.paths else None
    if root and os.path.isfile(root):
        root = os.path.dirname(root)
    for path in iter_files(args.paths, args.exclude):
        scan_file(path, proj, token_paths, root)
    finalize(proj)

    sev_order = {"error": 0, "warn": 1, "info": 2}
    proj.findings.sort(key=lambda f: (sev_order[f.severity], f.rule, f.file, f.line))
    s = score(proj.findings)
    totals = {k: sum(1 for f in proj.findings if f.severity == k) for k in ("error", "warn", "info")}

    if args.json:
        print(json.dumps({"score": s, "files_scanned": proj.files_scanned, "totals": totals,
                          "findings": [asdict(f) for f in proj.findings]}, indent=2, ensure_ascii=False))
    else:
        print(f"uxelle slop_scan — {proj.files_scanned} files")
        print("=" * 64)
        by_rule = defaultdict(list)
        for f in proj.findings:
            by_rule[(f.severity, f.rule)].append(f)
        for (sev, rule), items in sorted(by_rule.items(), key=lambda kv: (sev_order[kv[0][0]], kv[0][1])):
            print(f"\n[{sev.upper()}] {rule}  ×{len(items)}")
            print(f"  fix: {items[0].fix}")
            for f in items[: args.max_per_rule]:
                loc = f"{f.file}:{f.line}" if f.line else f.file
                print(f"  - {loc}  {f.message}")
                if f.snippet:
                    print(f"      {f.snippet}")
            if len(items) > args.max_per_rule:
                print(f"  … {len(items) - args.max_per_rule} more")
        print("\n" + "=" * 64)
        print(f"errors: {totals['error']}  warnings: {totals['warn']}  info: {totals['info']}")
        print(f"SCORE: {s}/100" + (f"  (target ≥ {args.fail_under})" if args.fail_under is not None else ""))
        if proj.files_scanned == 0:
            print("No scannable files found.", file=sys.stderr)

    if args.fail_under is not None and (s < args.fail_under or totals["error"] > 0):
        sys.exit(1)


if __name__ == "__main__":
    main()
