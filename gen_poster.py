#!/usr/bin/env python3
"""Generate a 1024x1024 newspaper front-page poster summarising the world
news of Sunday 6 December 2026.

Every fact on the poster comes from real reporting found on 6 December 2026
(see the SOURCES list and README.md). All artwork is drawn in code with
Pillow shapes - no downloaded images, no external assets.
"""

import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_REG = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"

# Palette: classic newsprint
PAPER = (250, 247, 238)
INK = (18, 18, 18)
RED = (178, 34, 34)
DARK_BLUE = (24, 48, 89)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
SKY_TOP = (16, 24, 58)
SKY_BOT = (84, 96, 140)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real font metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_w, text, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline_block(draw, x, y, w, head, body, head_size=21, body_size=13):
    hf = font(SERIF, head_size)
    bf = font(SANS, body_size)
    y = draw_text_block(draw, x, y, w, head, hf, leading=int(head_size * 1.12))
    y += 2
    y = draw_text_block(draw, x, y, w, body, bf, leading=int(body_size * 1.35))
    return y


# ----------------------------------------------------------------------------
# Small drawn illustrations (all shapes, no images)
# ----------------------------------------------------------------------------

def art_skyline(draw, x, y, w, h):
    """Lead illustration: night sky, city skyline, interceptor arcs, burst."""
    # sky gradient
    for i in range(h):
        t = i / max(h - 1, 1)
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t)
        draw.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # stars
    for sx, sy, sr in [(0.08, 0.12, 1), (0.22, 0.07, 2), (0.35, 0.18, 1),
                       (0.52, 0.08, 1), (0.68, 0.15, 2), (0.82, 0.06, 1),
                       (0.93, 0.2, 1), (0.45, 0.22, 1)]:
        draw.ellipse([x + w * sx - sr, y + h * sy - sr,
                      x + w * sx + sr, y + h * sy + sr], fill=(235, 235, 220))
    # moon
    draw.ellipse([x + w * 0.86, y + h * 0.08, x + w * 0.94, y + h * 0.26],
                 fill=(240, 236, 210))
    # interceptor arcs (white dashed curves)
    for cx, cy, rad in [(0.30, 1.05, 0.62), (0.62, 1.05, 0.55)]:
        for a in range(200, 341, 6):
            px = x + w * cx + rad * w * math.cos(math.radians(a))
            py = y + h * cy - rad * h * 1.4 * math.sin(math.radians(a))
            draw.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5],
                         fill=(255, 255, 255))
    # explosion burst
    bx, by = x + w * 0.60, y + h * 0.30
    for ang in range(0, 360, 30):
        ex = bx + 26 * math.cos(math.radians(ang))
        ey = by + 26 * math.sin(math.radians(ang))
        draw.line([(bx, by), (ex, ey)], fill=(255, 176, 66), width=3)
    draw.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 214, 120))
    draw.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=(255, 255, 255))
    # skyline silhouette
    base = y + h
    buildings = [(0.00, 0.55), (0.08, 0.42), (0.16, 0.62), (0.24, 0.38),
                 (0.31, 0.58), (0.38, 0.30), (0.44, 0.52), (0.52, 0.44),
                 (0.60, 0.60), (0.66, 0.34), (0.72, 0.55), (0.80, 0.46),
                 (0.88, 0.58), (0.94, 0.42)]
    for i, (fx, fh) in enumerate(buildings):
        bw = w / len(buildings)
        draw.rectangle([x + fx * w, base - fh * h * 0.55,
                        x + fx * w + bw - 2, base], fill=(8, 10, 26))
        # lit windows
        for wy in range(int(base - fh * h * 0.55) + 6, int(base) - 6, 12):
            if (i + wy) % 3 == 0:
                draw.rectangle([x + fx * w + 3, wy, x + fx * w + 7, wy + 5],
                               fill=(255, 214, 120))


def art_flame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 28, 20))
    cx, cy = x + w / 2, y + h * 0.62
    for r, col in [(26, (255, 90, 20)), (18, (255, 150, 40)), (10, (255, 220, 90))]:
        pts = []
        for a in range(0, 361, 10):
            rr = r * (1 + 0.35 * math.sin(math.radians(a * 3)))
            pts.append((cx + rr * math.cos(math.radians(a - 90)),
                        cy + rr * math.sin(math.radians(a - 90)) * 1.25))
        draw.polygon(pts, fill=col)
    draw.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 16, 12))


def art_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(58, 48, 38))
    # tunnel arch
    draw.pieslice([x + w * 0.28, y + h * 0.12, x + w * 0.72, y + h * 0.95],
                  180, 360, fill=(20, 16, 12))
    draw.rectangle([x + w * 0.28, y + h * 0.5, x + w * 0.72, y + h * 0.95],
                   fill=(20, 16, 12))
    # rails
    draw.line([(x + w * 0.34, y + h * 0.92), (x + w * 0.66, y + h * 0.92)],
              fill=(200, 180, 120), width=3)
    # crossed pickaxes
    for sgn in (1, -1):
        draw.line([(x + w * 0.5 - sgn * 22, y + h * 0.30),
                   (x + w * 0.5 + sgn * 22, y + h * 0.78)],
                  fill=(220, 200, 150), width=4)
    draw.ellipse([x + w * 0.5 - 4, y + h * 0.52, x + w * 0.5 + 4, y + h * 0.60],
                 fill=(255, 220, 90))


def art_jet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 48, 89))
    for i in range(h):
        t = i / max(h - 1, 1)
        draw.line([(x, y + i), (x + w, y + i)],
                  fill=(int(24 + 40 * t), int(48 + 50 * t), int(89 + 60 * t)))
    # sea
    draw.rectangle([x, y + h * 0.72, x + w, y + h], fill=(16, 60, 90))
    for wx in range(4, w, 18):
        draw.line([(x + wx, y + h * 0.8), (x + wx + 10, y + h * 0.8)],
                  fill=(140, 190, 220), width=2)
    # jet silhouette
    cx, cy = x + w * 0.5, y + h * 0.42
    draw.polygon([(cx - 34, cy), (cx + 26, cy - 6), (cx + 34, cy),
                  (cx + 26, cy + 6)], fill=(20, 20, 24))
    draw.polygon([(cx - 6, cy - 4), (cx + 2, cy - 18), (cx + 10, cy - 4)],
                 fill=(20, 20, 24))
    draw.polygon([(cx - 6, cy + 4), (cx + 2, cy + 16), (cx + 10, cy + 4)],
                 fill=(20, 20, 24))
    # parachute / rescue marker
    draw.arc([x + w * 0.78, y + h * 0.18, x + w * 0.94, y + h * 0.44],
             180, 360, fill=(255, 255, 255), width=3)
    draw.line([(x + w * 0.86, y + h * 0.31), (x + w * 0.86, y + h * 0.55)],
              fill=(255, 255, 255), width=2)


def art_city_strike(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(70, 70, 78))
    # damaged building
    draw.rectangle([x + w * 0.18, y + h * 0.25, x + w * 0.82, y + h * 0.9],
                   fill=(40, 40, 48))
    for row in range(3):
        for col in range(5):
            wx = x + w * (0.24 + col * 0.12)
            wy = y + h * (0.32 + row * 0.18)
            draw.rectangle([wx, wy, wx + 10, wy + 12], fill=(255, 214, 120))
    # smoke
    for sx, sy, sr in [(0.30, 0.18, 12), (0.45, 0.12, 15), (0.62, 0.16, 11)]:
        draw.ellipse([x + w * sx - sr, y + h * sy - sr,
                      x + w * sx + sr, y + h * sy + sr], fill=(200, 200, 200))
    # rubble
    for rx, rw in [(0.15, 14), (0.35, 10), (0.60, 16), (0.80, 9)]:
        draw.polygon([(x + w * rx, y + h * 0.92),
                      (x + w * rx + rw, y + h * 0.92),
                      (x + w * rx + rw / 2, y + h * 0.92 - 10)],
                     fill=(110, 110, 115))


def art_jobs_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(245, 240, 225))
    draw.line([(x + 8, y + h - 10), (x + w - 8, y + h - 10)], fill=GREY, width=1)
    draw.line([(x + 8, y + 8), (x + 8, y + h - 10)], fill=GREY, width=1)
    pts = [(0.12, 0.55), (0.30, 0.48), (0.48, 0.58), (0.66, 0.45), (0.85, 0.78)]
    for i in range(len(pts) - 1):
        draw.line([(x + w * pts[i][0], y + h * pts[i][1]),
                   (x + w * pts[i + 1][0], y + h * pts[i + 1][1])],
                  fill=RED, width=3)
    for fx, fy in pts:
        draw.ellipse([x + w * fx - 3, y + h * fy - 3,
                      x + w * fx + 3, y + h * fy + 3], fill=RED)
    # down arrow
    ax, ay = x + w * 0.88, y + h * 0.30
    draw.polygon([(ax - 8, ay), (ax + 8, ay), (ax, ay + 14)], fill=RED)
    draw.rectangle([ax - 3, ay - 14, ax + 3, ay], fill=RED)


def art_stock_down(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 32, 32))
    pts = [(0.08, 0.30), (0.25, 0.42), (0.42, 0.36), (0.58, 0.55),
           (0.75, 0.48), (0.92, 0.80)]
    for i in range(len(pts) - 1):
        draw.line([(x + w * pts[i][0], y + h * pts[i][1]),
                   (x + w * pts[i + 1][0], y + h * pts[i + 1][1])],
                  fill=(255, 90, 70), width=3)
    draw.polygon([(x + w * 0.92 - 8, y + h * 0.80 - 10),
                  (x + w * 0.92 + 8, y + h * 0.80 - 10),
                  (x + w * 0.92, y + h * 0.80 + 6)], fill=(255, 90, 70))
    draw.text((x + 8, y + 6), "-1.47%", font=font(SANS_BOLD, 15),
              fill=(255, 220, 90))


def art_sun_waves(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 244, 214))
    cx, cy = x + w * 0.5, y + h * 0.34
    for ang in range(0, 360, 30):
        ex = cx + 24 * math.cos(math.radians(ang))
        ey = cy + 24 * math.sin(math.radians(ang))
        draw.line([(cx, cy), (ex, ey)], fill=(255, 176, 66), width=3)
    draw.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(255, 200, 60))
    for k, wy in enumerate([0.68, 0.80, 0.92]):
        for wx in range(0, w, 22):
            draw.arc([x + wx, y + h * wy - 5, x + wx + 20, y + h * wy + 5],
                     180, 360, fill=(24, 90, 140), width=2)


def art_football(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(34, 110, 52))
    for i in range(0, w, 26):
        draw.line([(x + i, y), (x + i - 12, y + h)], fill=(28, 96, 44), width=12)
    # goal
    draw.rectangle([x + w * 0.14, y + h * 0.18, x + w * 0.86, y + h * 0.72],
                   outline=(255, 255, 255), width=3)
    for gx in range(int(x + w * 0.14), int(x + w * 0.86), 14):
        draw.line([(gx, y + h * 0.18), (gx, y + h * 0.72)], fill=(255, 255, 255),
                  width=1)
    for gy in range(int(y + h * 0.18), int(y + h * 0.72), 12):
        draw.line([(x + w * 0.14, gy), (x + w * 0.86, gy)], fill=(255, 255, 255),
                  width=1)
    # ball
    bx, by = x + w * 0.5, y + h * 0.86
    draw.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 255, 255))
    draw.polygon([(bx, by - 6), (bx + 6, by), (bx, by + 6), (bx - 6, by)],
                 fill=INK)


def art_chip(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 28, 44))
    cx, cy = x + w * 0.5, y + h * 0.5
    # pins
    for k in range(4):
        px = x + 10 + k * 14
        draw.line([(px, y + 6), (px, y + h - 6)], fill=(200, 200, 220), width=2)
        draw.line([(x + 6, y + 10 + k * 12), (x + w - 6, y + 10 + k * 12)],
                  fill=(200, 200, 220), width=2)
    draw.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(70, 130, 200),
                   outline=(180, 220, 255), width=2)
    draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(40, 90, 160))
    draw.text((cx - 8, cy - 8), "AI", font=font(SANS_BOLD, 14),
              fill=(255, 255, 255))


# ----------------------------------------------------------------------------
# Stories: (kicker, headline, body, illustration)
# ----------------------------------------------------------------------------

LEAD = (
    "MIDDLE EAST",
    "MISSILES OVER RIYADH AS GULF WAR ESCALATES",
    "Saudi air defences intercepted and destroyed a Houthi ballistic "
    "missile aimed at the Riyadh region early on Saturday, the Saudi-led "
    "coalition said, while a second missile struck a pier at Farasan port "
    "on the Red Sea coast. The coalition vowed a \u201cdecisive\u201d response "
    "as cross-border strikes intensify. (Reuters)",
)

STORIES = [
    ("DISASTER  \u00b7  CHINA", "Tunnel fire kills 26 in Fujian",
     "A truck fire in an expressway tunnel in Fujian province killed 26 "
     "people, Chinese state media reported. (State media)",
     art_flame),
    ("CONFLICT  \u00b7  PAKISTAN", "Hostages seized at copper mine",
     "Militants attacked the Reko Diq copper-gold mine in Balochistan, "
     "killing five people and taking about two dozen hostages. (AFP)",
     art_mine),
    ("GULF  \u00b7  STRAIT OF HORMUZ", "F-16 down, pilot rescued",
     "A US F-16 crashed near the Strait of Hormuz and its pilot was "
     "rescued. Iran said the jet was hit by friendly fire; that claim "
     "is not confirmed by Washington. (One Turn)",
     art_jet),
    ("WAR IN UKRAINE", "Kyiv hit as strikes kill four",
     "Russian attacks on Kyiv and nearby Kaniv killed four people, "
     "President Volodymyr Zelenskyy said, as strikes on Ukraine "
     "continued. (Reuters)",
     art_city_strike),
    ("ECONOMY  \u00b7  USA", "US sheds 6,000 jobs in November",
     "US employers cut 6,000 jobs in November, against expectations of "
     "90,000 added, days before the Federal Reserve's rate decision. "
     "(One Turn)",
     art_jobs_chart),
    ("MARKETS", "Stocks slide on AI fears",
     "US stocks fell, the S&P 500 down 1.47%, as worries about AI "
     "companies hit Nvidia and the wider tech sector. (One Turn)",
     art_stock_down),
    ("CLIMATE", "Strongest El Ni\u00f1o on record",
     "The UN weather agency said this year's El Ni\u00f1o is the "
     "strongest since records began in 1950. (One Turn)",
     art_sun_waves),
    ("SPORT  \u00b7  PREMIER LEAGUE", "Chelsea rout Liverpool 3\u20130",
     "Chelsea beat Liverpool 3\u20130 at Stamford Bridge; Manchester "
     "United beat Coventry 3\u20131 at Old Trafford. (TNT Sports)",
     art_football),
    ("TECHNOLOGY", "900,000 AI chips cleared for China",
     "The US approved nearly 900,000 advanced AI chips from Nvidia and "
     "AMD for export to Chinese firms between Dec 2025 and May 2026, a "
     "House committee disclosed. (Munich Eye)",
     art_chip),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    x0, x1 = M, W - M

    # --- top dateline bar ---
    d.text((x0, 12), "SUNDAY, 6 DECEMBER 2026", font=font(SANS_BOLD, 13), fill=INK)
    d.text((x1, 12), "No. 340  \u00b7  PRICE: FREE", font=font(SANS, 13), fill=INK,
           anchor="ra")
    d.line([(x0, 34), (x1, 34)], fill=RULE, width=2)

    # --- masthead ---
    mast = font(SERIF, 64)
    d.text((W // 2, 44), "THE SUNDAY LEDGER", font=mast, fill=INK, anchor="ma")
    tag = font(SANS, 13)
    d.text((W // 2, 116), "THE WORLD IN ONE PAGE  \u00b7  ALL THE NEWS THAT FITS",
           font=tag, fill=GREY, anchor="ma")
    d.line([(x0, 140), (x1, 140)], fill=INK, width=3)
    d.line([(x0, 145), (x1, 145)], fill=INK, width=1)

    # --- lead story ---
    ly = 156
    d.text((x0, ly), LEAD[0], font=font(SANS_BOLD, 13), fill=RED)
    ly += 20
    ly = draw_text_block(d, x0, ly, x1 - x0, LEAD[1], font(SERIF, 30),
                         leading=34)
    ly += 4
    # lead illustration (left) + lead text (right)
    art_w, art_h = 430, 150
    art_skyline(d, x0, ly, art_w, art_h)
    d.rectangle([x0, ly, x0 + art_w, ly + art_h], outline=RULE, width=1)
    tx = x0 + art_w + 16
    tw = x1 - tx
    draw_text_block(d, tx, ly + 2, tw, LEAD[2], font(SANS, 14),
                    leading=19)
    ly += art_h + 12
    d.line([(x0, ly), (x1, ly)], fill=INK, width=2)
    ly += 10

    # --- supporting stories: 3 columns x 3 rows ---
    gap = 14
    col_w = (x1 - x0 - 2 * gap) // 3
    row_h = 180
    for idx, (kicker, head, body, art) in enumerate(STORIES):
        col, row = idx % 3, idx // 3
        sx = x0 + col * (col_w + gap)
        sy = ly + row * row_h
        # illustration strip
        art(d, sx, sy, col_w, 56)
        d.rectangle([sx, sy, sx + col_w, sy + 56], outline=RULE, width=1)
        ty = sy + 62
        d.text((sx, ty), kicker, font=font(SANS_BOLD, 11), fill=RED)
        ty += 16
        ty = headline_block(d, sx, ty, col_w, head, body,
                            head_size=17, body_size=11)
        if col < 2:
            d.line([(sx + col_w + gap // 2, sy),
                    (sx + col_w + gap // 2, sy + row_h - 16)], fill=(200, 200, 195),
                   width=1)

    fy = ly + 3 * row_h - 8
    d.line([(x0, fy), (x1, fy)], fill=INK, width=2)
    fy += 8
    foot = font(SANS, 10)
    d.text((x0, fy),
           "Sources: Reuters, AFP, Chinese state media, TNT Sports, Munich Eye, One Turn.",
           font=foot, fill=GREY)
    fy += 14
    d.text((x0, fy),
           "All figures as reported on 5\u20136 December 2026. Unconfirmed claims are labelled as such.",
           font=foot, fill=GREY)
    fy += 14
    d.text((W // 2, fy), "THE SUNDAY LEDGER  \u00b7  SUNDAY 6 DECEMBER 2026",
           font=font(SANS_BOLD, 10), fill=GREY, anchor="ma")

    img.save(OUT, "PNG")
    print("Wrote", OUT, img.size)


if __name__ == "__main__":
    main()
