#!/usr/bin/env python3
"""Draw the news-image-20261128 front page from scratch with PIL.

A 1024x1024 newspaper front page, "The World in One Day", summing up
Saturday, 28 November 2026 in four panels: Afghanistan, Ukraine, Taiwan
and Victoria, Australia. Every shape and letter is drawn here; no photos,
no copied artwork.
"""

import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (16, 39, 63)
GOLD = (242, 193, 78)
PAPER = (244, 241, 234)
INK = (26, 26, 26)
BODY = (51, 51, 51)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def starburst(cx, cy, r_outer, r_inner, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 122], fill=NAVY)
title_f = font(SERIF_BOLD, 54)
title = "THE WORLD IN ONE DAY"
tw = title_f.getlength(title)
d.text(((W - tw) / 2, 12), title, font=title_f, fill=WHITE)
date_f = font(SANS_BOLD, 30)
date = "SATURDAY, 28 NOVEMBER 2026"
dw = date_f.getlength(date)
d.text(((W - dw) / 2, 72), date, font=date_f, fill=GOLD)
d.rectangle([40, 118, W - 40, 121], fill=GOLD)

# ---------------------------------------------------------------- panels
PANELS = [
    {
        "tag": "AFGHANISTAN",
        "color": (142, 47, 35),
        "headline": "Blast beside a school kills 10, most of them pupils",
        "summary": (
            "An explosion at a depot holding mining explosives next to a middle "
            "school in Asadabad, Kunar, killed 10 people and wounded about 110. "
            "Officials blamed negligence at the depot."
        ),
        "scene": "school",
    },
    {
        "tag": "UKRAINE WAR",
        "color": (31, 78, 121),
        "headline": "Russia claims record 1,246 drones downed in a night",
        "summary": (
            "Moscow said its air defences shot down 1,246 Ukrainian drones "
            "overnight, a record claim that could not be verified. At least nine "
            "civilians were killed. Kyiv has offered a Black Sea ceasefire; "
            "Moscow has not replied."
        ),
        "scene": "drones",
    },
    {
        "tag": "TAIWAN",
        "color": (30, 122, 76),
        "headline": "Taiwan votes as Chinese jets circle the island",
        "summary": (
            "Voters picked leaders in 22 cities and counties and voted on "
            "reversing the nuclear-free energy policy. The Kuomintang held "
            "Taipei and New Taipei. China sent 33 warplanes and 8 warships "
            "around the island."
        ),
        "scene": "ballot",
    },
    {
        "tag": "AUSTRALIA  ·  VICTORIA",
        "color": (15, 118, 110),
        "headline": "Coalition landslide ends 12 years of Labor in Victoria",
        "summary": (
            "The Liberal-National Coalition swept Victoria's state election, "
            "ending 12 years of Labor government. Jess Wilson is set to become "
            "premier."
        ),
        "scene": "parliament",
    },
]

MARGIN, GAP = 12, 12
PW, PH = 494, 430
TOP = 134


def draw_school(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(233, 222, 200))
    # ground
    d.rectangle([x0, y1 - 14, x1, y1], fill=(120, 100, 70))
    # school building with pitched roof
    bx0, by1 = x0 + 30, y1 - 14
    bx1, by0 = x0 + 250, by1 - 92
    d.polygon([(bx0 - 12, by0 + 26), (bx0 + 110, by0 - 22), (bx1 + 12, by0 + 26)], fill=(122, 52, 40))
    d.rectangle([bx0, by0 + 26, bx1, by1], fill=(250, 244, 226))
    d.rectangle([bx0 + 92, by1 - 46, bx0 + 128, by1], fill=(90, 60, 40))
    for wx in (bx0 + 18, bx0 + 150):
        d.rectangle([wx, by0 + 42, wx + 34, by0 + 76], fill=(140, 180, 210))
        d.line([wx + 17, by0 + 42, wx + 17, by0 + 76], fill=(250, 244, 226), width=3)
    # explosion burst and smoke over the depot, right of the school
    ex, ey = x0 + 380, y0 + 96
    starburst(ex, ey, 56, 27, 10, (240, 120, 30))
    starburst(ex, ey, 36, 18, 10, (250, 200, 60))
    starburst(ex, ey, 18, 9, 8, (255, 240, 160))
    for sx, sy, sr in ((ex - 52, ey - 52, 18), (ex - 24, ey - 64, 22), (ex + 10, ey - 56, 16)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 150, 150))
        d.ellipse([sx - sr + 7, sy - sr + 7, sx + sr - 4, sy + sr - 4], fill=(180, 180, 180))


def draw_drones(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(13, 27, 48))
    for sx, sy in ((x0 + 40, y0 + 24), (x0 + 130, y0 + 52), (x0 + 250, y0 + 18),
                   (x0 + 340, y0 + 44), (x0 + 420, y0 + 22), (x0 + 70, y0 + 78)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
    # city skyline with lit windows
    base = y1
    heights = [46, 70, 38, 84, 56, 66, 42]
    bw = (x1 - x0) // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + i * bw
        d.rectangle([bx + 3, base - hh, bx + bw - 3, base], fill=(8, 16, 30))
        for wy in range(base - hh + 8, base - 6, 14):
            for wx in range(bx + 8, bx + bw - 8, 14):
                if (wx + wy) % 28 < 14:
                    d.rectangle([wx, wy, wx + 5, wy + 6], fill=(250, 210, 90))
    # tracer arcs from the ground, kept inside the scene
    for ax0, ay0, ax1, ay1 in ((x0 + 30, y0 + 60, x0 + 190, y1 - 30),
                              (x0 + 180, y0 + 44, x0 + 330, y1 - 40),
                              (x0 + 320, y0 + 66, x1 - 20, y1 - 30)):
        d.arc([ax0, ay0, ax1, ay1], start=200, end=340, fill=(255, 150, 50), width=4)
    # drones: small dark crosses with red lights
    for dx, dy in ((x0 + 120, y0 + 40), (x0 + 300, y0 + 26), (x0 + 400, y0 + 62)):
        d.line([dx - 16, dy, dx + 16, dy], fill=(200, 200, 200), width=3)
        d.line([dx, dy - 6, dx, dy + 6], fill=(200, 200, 200), width=3)
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=(230, 60, 60))
    d.text((x0 + 14, y0 + 8), "1,246", font=font(SANS_BOLD, 30), fill=GOLD)


def draw_ballot(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(214, 232, 222))
    # island shape
    d.polygon([(x0 + 60, y1 - 20), (x0 + 90, y0 + 46), (x0 + 150, y0 + 30),
               (x0 + 185, y0 + 80), (x0 + 160, y1 - 40), (x0 + 100, y1 - 14)],
              fill=(46, 139, 87))
    # jets overhead
    for jx, jy in ((x0 + 290, y0 + 22), (x0 + 370, y0 + 26)):
        d.polygon([(jx, jy), (jx + 34, jy + 6), (jx, jy + 12)], fill=(90, 90, 100))
        d.polygon([(jx + 8, jy + 2), (jx + 20, jy - 8), (jx + 24, jy + 2)], fill=(90, 90, 100))
    # ballot box
    bx0, by1 = x0 + 280, y1 - 16
    bx1, by0 = bx0 + 130, by1 - 84
    d.rectangle([bx0, by0, bx1, by1], fill=(30, 122, 76))
    d.rectangle([bx0, by0, bx1, by0 + 16], fill=(20, 92, 56))
    d.rectangle([bx0 + 58, by0 + 6, bx0 + 92, by0 + 10], fill=(10, 50, 32))
    # ballot slip with a tick
    d.polygon([(bx0 + 62, by0 - 34), (bx0 + 88, by0 - 34), (bx0 + 88, by0 + 4), (bx0 + 62, by0 + 4)], fill=WHITE)
    d.line([bx0 + 68, by0 - 18, bx0 + 74, by0 - 10, bx0 + 84, by0 - 28], fill=(30, 122, 76), width=4)
    d.text((bx0 + 8, by1 + 2 - 14 + 16), "", font=font(SANS, 10), fill=INK)


def draw_parliament(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(222, 232, 232))
    # rising sun
    sx, sy = x0 + 90, y0 + 70
    d.ellipse([sx - 44, sy - 44, sx + 44, sy + 44], fill=(242, 176, 60))
    # flag pole and flag
    fx = x1 - 70
    d.line([fx, y0 + 18, fx, y1 - 120], fill=(60, 60, 60), width=4)
    d.polygon([(fx, y0 + 18), (fx + 52, y0 + 18), (fx + 52, y0 + 44), (fx, y0 + 44)], fill=(20, 60, 140))
    for stx, sty in ((fx + 13, y0 + 27), (fx + 28, y0 + 25), (fx + 40, y0 + 35)):
        d.ellipse([stx - 2, sty - 2, stx + 2, sty + 2], fill=WHITE)
    # parliament building: steps, columns, roof
    bx0, by1 = x0 + 60, y1 - 14
    bx1 = x0 + 330
    d.rectangle([bx0 - 14, by1 - 12, bx1 + 14, by1], fill=(150, 150, 140))
    d.rectangle([bx0, by1 - 96, bx1, by1 - 12], fill=(250, 246, 236))
    d.polygon([(bx0 - 10, by1 - 96), ((bx0 + bx1) // 2, by1 - 132), (bx1 + 10, by1 - 96)], fill=(15, 118, 110))
    for cx in range(bx0 + 22, bx1 - 10, 52):
        d.rectangle([cx, by1 - 88, cx + 16, by1 - 12], fill=(200, 195, 180))
    d.rectangle([bx0, by1 - 96, bx1, by1 - 88], fill=(200, 195, 180))
    # ballot box in front
    d.rectangle([x0 + 380, y1 - 64, x0 + 440, y1 - 14], fill=(15, 118, 110))
    d.rectangle([x0 + 396, y1 - 92, x0 + 424, y1 - 64], fill=WHITE)
    d.line([x0 + 402, y1 - 80, x0 + 407, y1 - 73, x0 + 418, y1 - 88], fill=(15, 118, 110), width=4)


SCENES = {
    "school": draw_school,
    "drones": draw_drones,
    "ballot": draw_ballot,
    "parliament": draw_parliament,
}

for i, p in enumerate(PANELS):
    px = MARGIN + (i % 2) * (PW + GAP)
    py = TOP + (i // 2) * (PH + GAP)
    # panel card
    d.rectangle([px, py, px + PW, py + PH], fill=WHITE, outline=(200, 196, 188), width=2)
    # tag band
    d.rectangle([px, py, px + PW, py + 44], fill=p["color"])
    d.text((px + 16, py + 8), p["tag"], font=font(SANS_BOLD, 24), fill=WHITE)
    # headline
    hf = font(SANS_BOLD, 29)
    hl = wrap(p["headline"], hf, PW - 32)
    hy = py + 56
    for line in hl[:2]:
        d.text((px + 16, hy), line, font=hf, fill=INK)
        hy += 36
    # illustration
    ix0, iy0 = px + 16, py + 132
    ix1, iy1 = px + PW - 16, py + 282
    SCENES[p["scene"]](ix0, iy0, ix1, iy1)
    d.rectangle([ix0, iy0, ix1, iy1], outline=(200, 196, 188), width=1)
    # summary
    bf = font(SANS, 20)
    bl = wrap(p["summary"], bf, PW - 32)
    by = py + 294
    for line in bl[:5]:
        d.text((px + 16, by), line, font=bf, fill=BODY)
        by += 25

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
