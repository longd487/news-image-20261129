#!/usr/bin/env python3
"""Render entry.png for news-image-20261129: six stories of Sunday 29 Nov 2026.

Fresh layout, written from scratch for this day. 1024x1024, Pillow only.
Run: python3 render.py  ->  writes entry.png next to this file.
Deterministic: same bytes every run (no timestamps, fixed fonts, fixed data).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (250, 247, 240)      # warm off-white
NAVY = (20, 33, 61)         # masthead
RED = (192, 57, 43)         # accent rule
INK = (26, 26, 26)
MUTED = (90, 90, 90)
RULE = (200, 192, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

# ---------------------------------------------------------------- stories
# Each: (tag, tag_colour, headline, summary, source)
STORIES = [
    ("SPAIN", (158, 31, 43),
     "Spain votes in snap election",
     "38.7m voters choose 350 Congress seats; PM Sánchez's eight years in power on the line.",
     "Reuters"),
    ("OPEC+", (30, 90, 60),
     "OPEC+ meets to set 2027 output",
     "Ministers gather Sunday; group expected to hold Q1 targets unchanged. Brent $95.44.",
     "Reuters / WSJ"),
    ("EARTHQUAKE", (150, 90, 20),
     "M5.0 quake rattles Los Angeles",
     "Biggest since 2014; 15.8m people felt it. A 4.5 aftershock followed; no major damage.",
     "USGS / CNN"),
    ("ISRAEL", (40, 70, 140),
     "Netanyahu offers rival the premiership",
     "PM says Eisenkot can serve first in a rotation deal; the two meet Sunday to negotiate.",
     "Reuters / CNN"),
    ("CHESS", (90, 60, 130),
     "Gukesh–Sindarov tied 2–2",
     "Game 4 drawn in the world championship; scores level after four games.",
     "The Hindu"),
    ("WAR IN UKRAINE", (120, 40, 40),
     "Brazilians duped into fighting for Russia",
     "Lured by high salaries, some Brazilians were tricked into front-line service, NYT reports.",
     "New York Times"),
]

# ---------------------------------------------------------------- helpers
def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines, each <= max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            assert cur, f"single word too wide: {w!r}"
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_icon(draw, kind, box, colour):
    """Simple geometric pictogram inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "ballot":
        draw.rectangle([x0 + 14, y0 + 34, x1 - 14, y1 - 14], outline=colour, width=5)
        draw.rectangle([x0 + 26, y0 + 14, x1 - 26, y0 + 34], fill=colour)
        draw.line([(x0 + 30, y0 + 66), (x0 + 44, y0 + 80), (x1 - 28, y0 + 44)],
                  fill=colour, width=6)
    elif kind == "drop":
        draw.polygon([(cx, y0 + 12), (x1 - 16, cy + 8), (x0 + 16, cy + 8)], fill=colour)
        draw.ellipse([x0 + 14, cy - 6, x1 - 14, y1 - 12], fill=colour)
    elif kind == "seismic":
        pts = [(x0 + 8, cy), (x0 + 26, cy - 26), (x0 + 40, cy + 22),
               (x0 + 54, cy - 34), (x0 + 68, cy + 26), (x0 + 82, cy - 10),
               (x1 - 8, cy)]
        draw.line(pts, fill=colour, width=5, joint="curve")
    elif kind == "rings":
        draw.ellipse([x0 + 12, y0 + 22, x0 + 62, y0 + 72], outline=colour, width=6)
        draw.ellipse([x1 - 62, y0 + 30, x1 - 12, y0 + 80], outline=colour, width=6)
    elif kind == "chess":
        s = 17
        ox, oy = cx - 2 * s, cy - 2 * s
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    draw.rectangle([ox + c * s, oy + r * s,
                                    ox + (c + 1) * s, oy + (r + 1) * s], fill=colour)
        draw.rectangle([ox, oy, ox + 4 * s, oy + 4 * s], outline=colour, width=3)
    elif kind == "doc":
        draw.rectangle([x0 + 24, y0 + 12, x1 - 24, y1 - 12], outline=colour, width=4)
        for i, yy in enumerate(range(y0 + 30, y0 + 66, 12)):
            draw.line([(x0 + 32, yy), (x1 - 32, yy)], fill=colour, width=4)
        draw.ellipse([cx - 9, y0 + 70, cx + 9, y0 + 88], fill=colour)

ICONS = ["ballot", "drop", "seismic", "rings", "chess", "doc"]

# ---------------------------------------------------------------- layout
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    f_title = font(F_BOLD, 54)
    f_date = font(F_BOLD, 30)
    title = "THE WORLD IN ONE IMAGE"
    date = "SUNDAY, 29 NOVEMBER 2026"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 22), title, font=f_title, fill=(250, 247, 240))
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 92), date, font=f_date, fill=(240, 200, 90))
    d.rectangle([0, 148, W, 154], fill=RED)

    # Story rows
    f_tag = font(F_BOLD, 16)
    f_head = font(F_BOLD, 26)
    f_sum = font(F_REG, 19)
    f_src = font(F_REG, 14)
    text_x = 164
    text_w = 988 - text_x
    row_y = 168
    row_h = 132
    gap = 6
    for i, (tag, colour, head, summ, src) in enumerate(STORIES):
        y = row_y + i * (row_h + gap)
        assert y + row_h <= 992, f"row {i} overflows page budget"
        # icon tile
        d.rounded_rectangle([36, y + 12, 140, y + 116], radius=10,
                            outline=colour, width=3)
        draw_icon(d, ICONS[i], (44, y + 20, 132, y + 108), colour)
        # tag
        d.text((text_x, y + 4), tag, font=f_tag, fill=colour)
        # headline (must fit one line)
        assert d.textlength(head, font=f_head) <= text_w, f"headline too wide: {head!r}"
        d.text((text_x, y + 26), head, font=f_head, fill=INK)
        # summary, max two lines
        lines = wrap(d, summ, f_sum, text_w)
        assert len(lines) <= 2, f"summary wraps to {len(lines)} lines: {summ!r}"
        for j, ln in enumerate(lines):
            d.text((text_x, y + 60 + j * 24), ln, font=f_sum, fill=INK)
        # source
        d.text((text_x, y + 110), "Source: " + src, font=f_src, fill=MUTED)
        # divider (not after last row)
        if i < len(STORIES) - 1:
            d.line([(36, y + row_h + 1), (988, y + row_h + 1)], fill=RULE, width=1)

    # Footer
    f_foot = font(F_REG, 15)
    foot = "Sources: Reuters · CNN · USGS · The Hindu · New York Times  —  Image: 29 November 2026"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 994), foot, font=f_foot, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    return OUT

if __name__ == "__main__":
    render()
    print("wrote", OUT)
