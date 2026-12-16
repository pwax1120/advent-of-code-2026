#!/usr/bin/env python3
"""
Advent of Code progress -> "badge case" SVG.

Pass a list of 12 numbers (one per day), each 0, 1 or 2 = stars earned:
    0 -> empty recessed slot (you can see the outline)
    1 -> silver badge (part 1 done)
    2 -> gold badge   (both parts done)

Usage:
    python make_badges.py                                   # uses STARS below
    python make_badges.py 2 2 2 1 0 0 0 0 0 0 0 0 --year 2026 -o progress.svg

Or from Python:
    from make_badges import build_svg
    svg = build_svg([2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], year=2026)
"""

import argparse
import math
from pathlib import Path
import requests


#gets the data update from the leaderboard on the website
base_url = 'https://adventofcode.com/2026/leaderboard/private/view/5790574.json?view_key=95dd6803'

resp = requests.get(base_url).json()
completion_count = [0] * 12

for key, value in resp["members"]["5790574"]["completion_day_level"].items():
    completion_count[int(key) - 1] = len(value)

# Edit this list as you go if you just want to run the script with no arguments.
STARS = completion_count
YEAR = 2026

NUM_DAYS = 12
COLS = 6
CELL_W, CELL_H = 124, 128
FRAME = 14          # width of the light outer frame
PAD = 22            # padding inside the dark panel
HEADER = 70         # space for the title row
BOTTOM = 8

PANEL = "#5e5e5e"
SLOT = "#4a4a4a"
TEXT = "#9b9b9b"
TEXT_SHADOW = "#3a3a3a"


# --------------------------------------------------------------------------
# Small SVG helpers
# --------------------------------------------------------------------------
def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _poly(points):
    return '<polygon points="' + " ".join(f"{_f(x)},{_f(y)}" for x, y in points) + '"/>'


def _circle(cx, cy, r):
    return f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}"/>'


def _star_points(n, outer, inner, rot=-90):
    pts = []
    for i in range(2 * n):
        r = outer if i % 2 == 0 else inner
        a = math.radians(rot + i * 180 / n)
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


# --------------------------------------------------------------------------
# Badge shapes: each returns a list of SVG elements centred on (0, 0),
# roughly fitting inside a 90 x 90 box. Overlapping pieces are fine.
# --------------------------------------------------------------------------
def snowflake():
    parts = [f'<rect x="-5" y="-42" width="10" height="84" rx="5" transform="rotate({a})"/>'
             for a in (0, 60, 120)]
    for a in range(0, 360, 60):
        for side in (-45, 45):
            parts.append(f'<rect x="-3.5" y="-15" width="7" height="17" rx="3.5" '
                         f'transform="rotate({a}) translate(0,-21) rotate({side})"/>')
    parts.append(_poly(_star_points(3, 12, 12)))  # hexagon centre
    return parts


def mitten():
    return [
        '<path d="M -12,24 L -12,-14 C -12,-42 28,-42 28,-14 L 28,24 Z"/>',
        '<ellipse cx="-18" cy="0" rx="8" ry="16" transform="rotate(-35 -18 0)"/>',
        '<rect x="-17" y="29" width="50" height="13" rx="4"/>',
    ]


def candle():
    return [
        '<path d="M 0,-44 C 11,-31 13,-22 0,-15 C -13,-22 -11,-31 0,-44 Z"/>',
        '<rect x="-15" y="-9" width="30" height="46" rx="3"/>',
        '<rect x="-26" y="33" width="52" height="9" rx="4.5"/>',
    ]


def bell():
    return [
        '<path d="M -8,-30 C -26,-30 -28,-8 -28,8 L -38,26 L 38,26 L 28,8 '
        'C 28,-8 26,-30 8,-30 Z"/>',
        _circle(0, -34, 6),
        _circle(0, 33, 8),
    ]


def holly():
    leaf = [(0, 0), (7, -12), (14, -8), (21, -15), (28, -10), (35, -14), (46, 0),
            (35, 14), (28, 10), (21, 15), (14, 8), (7, 12)]
    pts = " ".join(f"{_f(x * 1.15)},{_f(y * 1.3)}" for x, y in leaf)
    return [
        f'<polygon points="{pts}" transform="translate(2,0) rotate(-32)"/>',
        f'<polygon points="{pts}" transform="translate(-2,0) rotate(212)"/>',
        _circle(0, 14, 9),
        _circle(-11, 27, 8),
        _circle(11, 27, 8),
    ]


def stocking():
    return [
        '<rect x="-28" y="-43" width="36" height="14" rx="4"/>',
        '<path d="M -24,-25 L 4,-25 L 4,10 C 4,16 10,18 16,18 L 24,19 '
        'C 40,21 40,42 22,42 L -10,42 C -28,42 -32,26 -24,14 Z"/>',
    ]


def gift():
    return [
        '<ellipse cx="-11" cy="-36" rx="11" ry="7" transform="rotate(-25 -11 -36)"/>',
        '<ellipse cx="11" cy="-36" rx="11" ry="7" transform="rotate(25 11 -36)"/>',
        _circle(0, -31, 4.5),
        '<rect x="-38" y="-28" width="76" height="12" rx="2"/>',
        '<rect x="-32" y="-12" width="64" height="50" rx="2"/>',
    ]


def snowman():
    return [
        '<rect x="-10" y="-45" width="20" height="15" rx="1"/>',
        '<rect x="-17" y="-30" width="34" height="5" rx="2"/>',
        _circle(0, -12, 13),
        _circle(0, 20, 22),
    ]


def gingerbread():
    return [
        _circle(0, -29, 12),
        '<path d="M -10,-16 L 10,-16 L 33,-8 C 40,-6 38,7 31,5 L 14,-1 L 14,12 '
        'L 26,35 C 29,42 20,46 16,40 L 0,21 L -16,40 C -20,46 -29,42 -26,35 '
        'L -14,12 L -14,-1 L -31,5 C -38,7 -40,-6 -33,-8 Z"/>',
    ]


def wreath():
    n = 96
    outer = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 36 + 3 * math.cos(12 * t)
        outer.append(f"{_f(r * math.cos(t))},{_f(r * math.sin(t))}")
    d = ("M " + " L ".join(outer) + " Z "
         "M -21,0 a 21,21 0 1,0 42,0 a 21,21 0 1,0 -42,0 Z")
    return [
        f'<path fill-rule="evenodd" d="{d}"/>',
        _poly([(0, 34), (-16, 25), (-16, 43)]),
        _poly([(0, 34), (16, 25), (16, 43)]),
        _circle(0, 34, 5),
    ]


def tree():
    return [_poly([(0, -44), (20, -20), (11, -20), (28, 4), (16, 4), (35, 28), (8, 28),
                   (8, 42), (-8, 42), (-8, 28), (-35, 28), (-16, 4), (-28, 4),
                   (-11, -20), (-20, -20)])]


def star():
    return [_poly(_star_points(5, 44, 19))]


# Day 1 ... Day 12
SHAPES = [snowflake, mitten, candle, bell, holly, stocking,
          gift, snowman, gingerbread, wreath, tree, star]


# --------------------------------------------------------------------------
# Shared definitions: metal gradients and the lighting / shadow filters
# --------------------------------------------------------------------------
DEFS = f"""
<defs>
  <linearGradient id="frameGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#f6efed"/>
    <stop offset="1" stop-color="#d9cdc9"/>
  </linearGradient>

  <linearGradient id="gold" gradientUnits="userSpaceOnUse" x1="-42" y1="-42" x2="42" y2="42">
    <stop offset="0"    stop-color="#fff4c2"/>
    <stop offset="0.28" stop-color="#e9c55e"/>
    <stop offset="0.55" stop-color="#b9862c"/>
    <stop offset="0.8"  stop-color="#f0d27a"/>
    <stop offset="1"    stop-color="#9c6c1c"/>
  </linearGradient>

  <linearGradient id="silver" gradientUnits="userSpaceOnUse" x1="-42" y1="-42" x2="42" y2="42">
    <stop offset="0"    stop-color="#ffffff"/>
    <stop offset="0.28" stop-color="#d5d8e3"/>
    <stop offset="0.55" stop-color="#9599ad"/>
    <stop offset="0.8"  stop-color="#e4e6f0"/>
    <stop offset="1"    stop-color="#777b90"/>
  </linearGradient>

  <!-- Recessed / carved-in look: dark inner shadow top-left, light rim bottom-right -->
  <filter id="recess" x="-20%" y="-20%" width="140%" height="140%">
    <feFlood flood-color="#000" flood-opacity="0.75"/>
    <feComposite in2="SourceAlpha" operator="out"/>
    <feGaussianBlur stdDeviation="2.5"/>
    <feOffset dx="3" dy="4"/>
    <feComposite in2="SourceAlpha" operator="in" result="shadow"/>
    <feFlood flood-color="#fff" flood-opacity="0.35"/>
    <feComposite in2="SourceAlpha" operator="out"/>
    <feGaussianBlur stdDeviation="1"/>
    <feOffset dx="-1.5" dy="-2"/>
    <feComposite in2="SourceAlpha" operator="in" result="rim"/>
    <feMerge>
      <feMergeNode in="SourceGraphic"/>
      <feMergeNode in="rim"/>
      <feMergeNode in="shadow"/>
    </feMerge>
  </filter>

  <!-- Raised metal badge: bevel highlight from top-left plus a drop shadow -->
  <filter id="metal" x="-25%" y="-25%" width="150%" height="150%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="2.5" result="blur"/>
    <feSpecularLighting in="blur" surfaceScale="4" specularConstant="0.9"
                        specularExponent="20" lighting-color="#ffffff" result="spec">
      <feDistantLight azimuth="225" elevation="45"/>
    </feSpecularLighting>
    <feComposite in="spec" in2="SourceAlpha" operator="in" result="specIn"/>
    <feComposite in="SourceGraphic" in2="specIn" operator="arithmetic"
                 k1="0" k2="1" k3="1" k4="0" result="lit"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="2.5" result="sblur"/>
    <feOffset in="sblur" dx="3" dy="5" result="soff"/>
    <feFlood flood-color="#000" flood-opacity="0.55"/>
    <feComposite in2="soff" operator="in" result="drop"/>
    <feMerge>
      <feMergeNode in="drop"/>
      <feMergeNode in="lit"/>
    </feMerge>
  </filter>
</defs>
"""


def _title_star(cx, cy, r, fill):
    pts = " ".join(f"{_f(cx + x)},{_f(cy + y)}" for x, y in _star_points(5, r, r * 0.45))
    return f'<polygon points="{pts}" fill="{fill}"/>'


def _embossed_text(x, y, text, size, anchor="start", length=None):
    # textLength pins the width so layout is the same whatever font the viewer has
    fit = f' textLength="{_f(length)}" lengthAdjust="spacingAndGlyphs"' if length else ""
    common = (f'font-family="\'Arial Black\', \'Helvetica Neue\', Arial, sans-serif" '
              f'font-weight="900" font-size="{size}" text-anchor="{anchor}" letter-spacing="1"{fit}')
    return (f'<text x="{_f(x + 1.5)}" y="{_f(y + 1.5)}" fill="{TEXT_SHADOW}" {common}>{text}</text>'
            f'<text x="{_f(x)}" y="{_f(y)}" fill="{TEXT}" {common}>{text}</text>')


# --------------------------------------------------------------------------
# Main builder
# --------------------------------------------------------------------------
def build_svg(stars, year=None, title="ADVENT OF CODE"):
    stars = list(stars)
    if len(stars) != NUM_DAYS:
        raise ValueError(f"Expected {NUM_DAYS} values, got {len(stars)}")
    if any(s not in (0, 1, 2) for s in stars):
        raise ValueError("Each value must be 0, 1 or 2")

    rows = math.ceil(NUM_DAYS / COLS)
    inner_w = COLS * CELL_W + 2 * PAD
    inner_h = HEADER + rows * CELL_H + BOTTOM
    width = inner_w + 2 * FRAME
    height = inner_h + 2 * FRAME

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}">', DEFS]

    # Case: light outer frame and dark inset panel
    out.append(f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" '
               f'fill="url(#frameGrad)" stroke="#c4b7b3" stroke-width="2"/>')
    out.append(f'<rect x="{FRAME}" y="{FRAME}" width="{inner_w}" height="{inner_h}" rx="12" '
               f'fill="{PANEL}" filter="url(#recess)"/>')

    # Header: ★ ADVENT OF CODE 2026 ★            ★ 14 / 24
    label = f"{title} {year}" if year else title
    hx, hy = FRAME + PAD, FRAME + 42
    out.append(_title_star(hx + 12 + 1.5, hy - 10 + 1.5, 13, TEXT_SHADOW))
    out.append(_title_star(hx + 12, hy - 10, 13, TEXT))
    text_x = hx + 32
    approx_w = len(label) * 17
    out.append(_embossed_text(text_x, hy, label, 26, length=approx_w))
    out.append(_title_star(text_x + approx_w + 22 + 1.5, hy - 10 + 1.5, 13, TEXT_SHADOW))
    out.append(_title_star(text_x + approx_w + 22, hy - 10, 13, TEXT))

    total = sum(stars)
    rx = FRAME + inner_w - PAD
    count = f"{total} / {2 * NUM_DAYS}"
    count_w = len(count) * 13
    out.append(_embossed_text(rx, hy, count, 22, anchor="end", length=count_w))
    out.append(_title_star(rx - count_w - 18, hy - 8, 12, "#f0cf6a" if total else TEXT))

    # Badge grid
    for i, (s, shape) in enumerate(zip(stars, SHAPES)):
        col, row = i % COLS, i // COLS
        cx = FRAME + PAD + col * CELL_W + CELL_W / 2
        cy = FRAME + HEADER + row * CELL_H + 50
        parts = "".join(shape())

        # Always draw the carved-out slot so empty days show their outline
        out.append(f'<g transform="translate({_f(cx)},{_f(cy)})" fill="{SLOT}" '
                   f'filter="url(#recess)">{parts}</g>')

        if s:
            metal = "gold" if s == 2 else "silver"
            out.append(f'<g transform="translate({_f(cx)},{_f(cy)}) scale(1.04)" '
                       f'fill="url(#{metal})" filter="url(#metal)">{parts}</g>')

        # Day number under each slot
        out.append(f'<text x="{_f(cx)}" y="{_f(cy + 64)}" text-anchor="middle" '
                   f'font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="12" '
                   f'fill="{TEXT if s else "#7a7a7a"}">DAY {i + 1}</text>')

    out.append("</svg>")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Build an Advent of Code badge-case SVG.")
    p.add_argument("stars", nargs="*", type=int,
                   help=f"{NUM_DAYS} values (0, 1 or 2). Defaults to STARS in the script.")
    p.add_argument("--year", type=int, default=YEAR)
    p.add_argument("-o", "--output", default="graphics/progress.svg")
    args = p.parse_args()

    stars = args.stars or STARS
    Path(args.output).write_text(build_svg(stars, year=args.year), encoding="utf-8")
    print(f"Wrote {args.output}  ({sum(stars)}/{2 * NUM_DAYS} stars)")


if __name__ == "__main__":
    main()