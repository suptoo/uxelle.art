#!/usr/bin/env python3
"""
uxelle contrast — WCAG 2.2 contrast ratios for colour pairs or a token palette.

Usage:
  python3 contrast.py "#6B635A" "#FAF7F2"
  python3 contrast.py "oklch(0.62 0.19 41)" white
  python3 contrast.py --palette src/styles/tokens.css
      (pairs every --*text*/--*fg*/--on-* token with every --*bg*/--*surface*/--*background* token)

Accepts: #rgb #rgba #rrggbb #rrggbbaa, rgb()/rgba(), hsl()/hsla(), oklch(), oklab(), and CSS named basics.
Standard library only.
"""
from __future__ import annotations

import argparse
import math
import re
import sys

NAMED = {"white": "#ffffff", "black": "#000000", "red": "#ff0000", "green": "#008000", "blue": "#0000ff",
         "gray": "#808080", "grey": "#808080", "silver": "#c0c0c0", "transparent": "#00000000"}


def _num(s, scale=1.0):
    s = s.strip()
    if s.endswith("%"):
        return float(s[:-1]) / 100 * scale
    if s in ("none",):
        return 0.0
    return float(s)


def _split(args):
    return [a for a in re.split(r"[\s,/]+", args.strip()) if a]


def oklab_to_srgb(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s

    def enc(x):
        x = min(max(x, 0.0), 1.0)
        return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
    return enc(r) * 255, enc(g) * 255, enc(bb) * 255


def parse(c: str):
    """Return (r, g, b, a) with r,g,b in 0..255 and a in 0..1."""
    c = c.strip().lower()
    c = NAMED.get(c, c)
    if c.startswith("#"):
        h = c[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        if len(h) == 6:
            h += "ff"
        if len(h) != 8:
            raise ValueError(f"bad hex {c}")
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16) / 255
    m = re.match(r"(rgba?|hsla?|oklch|oklab)\((.*)\)$", c)
    if not m:
        raise ValueError(f"unsupported colour: {c}")
    fn, parts = m.group(1), _split(m.group(2))
    alpha = _num(parts[3]) if len(parts) > 3 else 1.0
    if fn.startswith("rgb"):
        r, g, b = (_num(p, 255) for p in parts[:3])
        return r, g, b, alpha
    if fn.startswith("hsl"):
        h = float(parts[0].replace("deg", "")) % 360
        s, l = _num(parts[1], 1), _num(parts[2], 1)
        s = s / 100 if s > 1 else s
        l = l / 100 if l > 1 else l
        k = lambda n: (n + h / 30) % 12
        a_ = s * min(l, 1 - l)
        f = lambda n: l - a_ * max(-1, min(k(n) - 3, 9 - k(n), 1))
        return f(0) * 255, f(8) * 255, f(4) * 255, alpha
    if fn == "oklch":
        L = _num(parts[0], 1)
        L = L / 100 if L > 1 else L
        C = _num(parts[1], 0.4)
        H = math.radians(float(parts[2].replace("deg", "")) if parts[2] != "none" else 0)
        return (*oklab_to_srgb(L, C * math.cos(H), C * math.sin(H)), alpha)
    if fn == "oklab":
        L = _num(parts[0], 1)
        L = L / 100 if L > 1 else L
        return (*oklab_to_srgb(L, _num(parts[1], 0.4), _num(parts[2], 0.4)), alpha)
    raise ValueError(c)


def lum(r, g, b):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(fg, bg):
    br, bgg, bb, ba = parse(bg)
    if ba < 1:  # composite background over white
        br, bgg, bb = (x * ba + 255 * (1 - ba) for x in (br, bgg, bb))
    fr, fg_, fb, fa = parse(fg)
    fr, fg_, fb = (f * fa + b * (1 - fa) for f, b in zip((fr, fg_, fb), (br, bgg, bb)))
    a, b = lum(fr, fg_, fb), lum(br, bgg, bb)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def verdict(r):
    return {"AA text": r >= 4.5, "AA large/UI": r >= 3.0, "AAA text": r >= 7.0, "AAA large": r >= 4.5}


def fmt(fg, bg, r):
    v = verdict(r)
    marks = "  ".join(f"{k}:{'✓' if ok else '✗'}" for k, ok in v.items())
    return f"{r:5.2f}:1  {marks}   {fg} on {bg}"


def load_palette(path):
    text = open(path, encoding="utf-8").read()
    tokens = {}
    for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", text):
        val = m.group(2).strip()
        if m.group(1) in tokens:  # first definition wins (light/default theme); check dark tokens in a separate file
            continue
        try:
            parse(val)
            tokens[m.group(1)] = val
        except Exception:
            ref = re.match(r"var\((--[\w-]+)\)", val)
            if ref and ref.group(1) in tokens:
                tokens[m.group(1)] = tokens[ref.group(1)]
    return tokens


def main():
    ap = argparse.ArgumentParser(description="WCAG contrast checker")
    ap.add_argument("colors", nargs="*", help="foreground background")
    ap.add_argument("--palette", help="CSS file with custom-property colour tokens")
    ap.add_argument("--min", type=float, default=4.5, help="minimum ratio for --palette failures (default 4.5)")
    args = ap.parse_args()

    if args.palette:
        t = load_palette(args.palette)
        ons = {k: v for k, v in t.items() if re.search(r"(?:^--|-)on-", k)}
        fgs = {k: v for k, v in t.items() if k not in ons and re.search(r"text|fg|foreground|ink|heading|body|muted|link", k)}
        bgs = {k: v for k, v in t.items() if k not in ons and k not in fgs and re.search(r"bg|background|surface|paper|canvas|card|base", k)}
        pairs = [(fk, fv, bk, bv) for fk, fv in fgs.items() for bk, bv in bgs.items()]
        # --color-on-primary pairs with --color-primary (and its hover/active variants)
        for ok, ov in ons.items():
            target = re.sub(r"on-", "", ok, count=1)
            for bk, bv in t.items():
                if bk != ok and (bk == target or bk.startswith(target + "-")):
                    pairs.append((ok, ov, bk, bv))
        if not pairs:
            sys.exit("Could not find text (--*text*/--*fg*) + background (--*bg*/--*surface*) or --*on-X* + --*X* token pairs.")
        fails = 0
        for fk, fv, bk, bv in pairs:
            if True:
                r = ratio(fv, bv)
                flag = "" if r >= args.min else "   ← below min"
                fails += r < args.min
                print(f"{fk:28s} on {bk:28s} {fmt(fv, bv, r)}{flag}")
        print(f"\n{fails} pair(s) below {args.min}:1 (not every pair is used together — check the ones that are).")
        return
    if len(args.colors) != 2:
        ap.error("give two colours (foreground background) or --palette FILE")
    print(fmt(args.colors[0], args.colors[1], ratio(args.colors[0], args.colors[1])))


if __name__ == "__main__":
    main()
