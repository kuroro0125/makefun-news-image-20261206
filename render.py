#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026 as a 1024x1024 PNG.

Drawn with Pillow and the Noto fonts: a newspaper front page with a
masthead, the day's date, a lead story with a drawn illustration, five
more stories with small drawn icons, and a briefs column. The image is
the entry's deliverable; the entry program itself only copies it.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 86, 78)
SKY = (174, 205, 226)
SEA = (38, 84, 124)
ICON_BG = (214, 226, 238)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    """Wrap text to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, width, fill=INK, leading=1.25):
    lines = wrap(draw, text, fnt, width)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def headline(draw, x, y, text, fnt, width, fill=INK, leading=1.05):
    return para(draw, x, y, text, fnt, width, fill, leading)

def kicker(draw, x, y, text, size=17):
    draw.text((x, y), text, font=font(SANS_B, size), fill=RED)

def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------------------------------------------------------------- lead art
def lead_art(draw, x, y, w, h):
    """Fighter jet, parachute and rescue boat over the strait."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    mid = y + int(h * 0.52)
    draw.rectangle([x, mid, x + w, y + h], fill=SEA)
    # sun
    draw.ellipse([x + 28, y + 22, x + 78, y + 72], fill=(247, 203, 92))
    # jet silhouette (flying left, nose down slightly)
    jet = [(x + 120, y + 88), (x + 330, y + 118), (x + 380, y + 128),
           (x + 330, y + 138), (x + 210, y + 142), (x + 170, y + 158),
           (x + 150, y + 140), (x + 120, y + 108)]
    draw.polygon(jet, fill=(52, 52, 52))
    draw.polygon([(x + 250, y + 118), (x + 285, y + 96), (x + 300, y + 122)],
                 fill=(52, 52, 52))
    # parachute
    px, py = x + w - 95, y + 42
    draw.arc([px - 34, py - 8, px + 34, py + 34], start=180, end=360,
             fill=RED, width=5)
    draw.line([(px - 34, py + 12), (px, py + 58)], fill=INK, width=2)
    draw.line([(px + 34, py + 12), (px, py + 58)], fill=INK, width=2)
    draw.line([(px, py + 4), (px, py + 58)], fill=INK, width=2)
    # waves
    for wy in (mid + 26, mid + 56, mid + 86):
        for wx in range(x + 18, x + w - 60, 74):
            draw.arc([wx, wy, wx + 56, wy + 22], start=200, end=340,
                     fill=(255, 255, 255), width=3)
    # rescue boat (orange)
    bx, by = x + w - 170, y + h - 62
    draw.polygon([(bx, by), (bx + 110, by), (bx + 96, by + 30),
                  (bx + 14, by + 30)], fill=(224, 96, 32))
    draw.rectangle([bx + 42, by - 18, bx + 66, by], fill=(224, 96, 32))
    # smoke from a tanker on the horizon, far left of the jet
    tx = x + 16
    draw.rectangle([tx, mid - 16, tx + 64, mid], fill=(70, 70, 70))
    draw.ellipse([tx + 8, mid - 34, tx + 26, mid - 16], fill=(130, 130, 130))
    draw.ellipse([tx + 22, mid - 48, tx + 42, mid - 28], fill=(150, 150, 150))
    draw.ellipse([tx + 38, mid - 60, tx + 56, mid - 42], fill=(170, 170, 170))
    draw.text((x + 10, y + 6), "STRAIT OF HORMUZ", font=font(SANS_B, 15), fill=INK)

# ---------------------------------------------------------------- icons
def icon_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=ICON_BG, outline=INK, width=2)
    draw.rectangle([x + 22, y + h - 46, x + w - 22, y + h - 12], fill=(60, 60, 60))
    draw.pieslice([x + w // 2 - 16, y + 14, x + w // 2 + 16, y + 46],
                  start=0, end=360, fill=(255, 176, 32))
    draw.polygon([(x + w // 2, y + 8), (x + w // 2 - 12, y + 34),
                  (x + w // 2 + 12, y + 34)], fill=(255, 120, 32))

def icon_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=ICON_BG, outline=INK, width=2)
    draw.polygon([(x + 12, y + h - 14), (x + w // 2 - 6, y + 26),
                  (x + w // 2 + 22, y + h - 14)], fill=(110, 110, 110))
    draw.polygon([(x + w // 2 - 2, y + h - 14), (x + w - 12, y + 44),
                  (x + w - 12, y + h - 14)], fill=(80, 80, 80))
    draw.line([(x + 26, y + 30), (x + w - 30, y + 62)], fill=(52, 52, 52), width=5)
    draw.line([(x + 30, y + 58), (x + 58, y + 30)], fill=(52, 52, 52), width=5)

def icon_court(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=ICON_BG, outline=INK, width=2)
    draw.polygon([(x + 14, y + 34), (x + w // 2, y + 12), (x + w - 14, y + 34)],
                 fill=(38, 84, 124))
    for cx in (x + 26, x + w // 2 - 4, x + w - 34):
        draw.rectangle([cx, y + 40, cx + 9, y + h - 22], fill=(38, 84, 124))
    draw.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 12], fill=(38, 84, 124))

def icon_ballot(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=ICON_BG, outline=INK, width=2)
    draw.rectangle([x + 18, y + 26, x + w - 18, y + h - 18], fill=(247, 242, 231),
                   outline=INK, width=2)
    draw.ellipse([x + w // 2 - 12, y + 34, x + w // 2 + 12, y + 58],
                 fill=(224, 96, 32))
    draw.ellipse([x + w // 2 - 20, y + 58, x + w // 2 + 20, y + 74],
                 fill=(38, 84, 124))

def icon_ai(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=ICON_BG, outline=INK, width=2)
    for bx, by in ((x + 22, y + 20), (x + w - 40, y + 20), (x + w // 2 - 9, y + h - 34)):
        draw.ellipse([bx, by, bx + 18, by + 18], fill=(178, 34, 34))
    draw.line([(x + 31, y + 29), (x + w - 31, y + 29)], fill=INK, width=2)
    draw.line([(x + 31, y + 29), (x + w // 2, y + h - 25)], fill=INK, width=2)
    draw.line([(x + w - 31, y + 29), (x + w // 2, y + h - 25)], fill=INK, width=2)

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    # outer border
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # masthead
    y = 30
    f_mast = font(SERIF, 66)
    t = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(t, font=f_mast)) / 2, y), t, font=f_mast, fill=INK)
    y += 84
    rule(d, M, W - M, y, 2)
    y += 10
    f_date = font(SANS_B, 36)
    t = "SUNDAY, 6 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=f_date)) / 2, y), t, font=f_date, fill=RED)
    y += 48
    f_sub = font(SANS, 16)
    t = "WORLD NEWS  •  ONE DAY  •  ONE PAGE"
    d.text(((W - d.textlength(t, font=f_sub)) / 2, y), t, font=f_sub, fill=GREY)
    y += 28
    rule(d, M, W - M, y, 3)
    y += 12

    # ---- lead story
    lead_h = 210
    lead_art(d, M, y, 468, lead_h)
    lx = M + 468 + 22
    lw = W - M - lx
    kicker(d, lx, y + 2, "LEAD STORY  •  MIDDLE EAST")
    y2 = headline(d, lx, y + 26, "F-16 DOWN OVER THE STRAIT",
                  font(SERIF, 46), lw, leading=1.02)
    y2 = para(d, lx, y2 + 10,
              "A US fighter jet crashes into the sea near the Strait of "
              "Hormuz. The pilot is rescued — with help from an uncrewed "
              "boat — as five oil tankers burn nearby.",
              font(SANS, 18), lw, leading=1.28)
    y += lead_h + 12
    rule(d, M, W - M, y, 2)
    y += 10

    # ---- row 2: two stories
    row2_h = 152
    half = (W - 2 * M - 24) // 2
    stories2 = [
        ("CHINA", "TUNNEL FIRE KILLS 26",
         "A truck tyre catches fire in a Fujian expressway tunnel; the "
         "deadliest road tunnel blaze the world has seen.", icon_tunnel),
        ("PAKISTAN", "GUNMEN KILL 8 AT GOLD MINE",
         "Baloch militants storm the Reko Diq copper-gold camp; Australian "
         "and South African workers are among the dead.", icon_mine),
    ]
    for i, (kick, head, deck, icon) in enumerate(stories2):
        x = M + i * (half + 24)
        icon(d, x, y, 150, 108)
        tx = x + 150 + 14
        tw = half - 150 - 14
        kicker(d, tx, y + 2, kick)
        yy = headline(d, tx, y + 24, head, font(SERIF, 27), tw, leading=1.02)
        para(d, tx, yy + 6, deck, font(SANS, 16), tw, leading=1.28)
    y += row2_h + 6
    rule(d, M, W - M, y, 2)
    y += 10

    # ---- row 3: three stories
    third = (W - 2 * M - 48) // 3
    stories3 = [
        ("UNITED STATES", "FORT HOOD SHOOTER EXECUTED",
         "Nidal Hasan dies by firing squad, the first in 65 years.",
         icon_court),
        ("THE GAMBIA", "BARROW SEEKS THIRD TERM",
         "Gambians vote with glass marbles dropped into drums; results "
         "are due today.", icon_ballot),
        ("BRITAIN", "SPY CHIEF WARNS ON AI",
         "MI6 chief wants AI hotlines with China; 600,000 Russians killed.",
         icon_ai),
    ]
    for i, (kick, head, deck, icon) in enumerate(stories3):
        x = M + i * (third + 24)
        icon(d, x, y, 104, 84)
        tx = x + 104 + 12
        tw = third - 104 - 12
        kicker(d, tx, y, kick, size=15)
        yy = headline(d, tx, y + 22, head, font(SERIF, 22), tw, leading=1.02)
        para(d, tx, yy + 5, deck, font(SANS, 15), tw, leading=1.28)
    y += 150
    rule(d, M, W - M, y, 2)
    y += 10

    # ---- briefs
    d.text((M, y), "AROUND THE WORLD IN BRIEF",
           font=font(SANS_B, 19), fill=INK)
    y += 30
    briefs = [
        ("CHINA TESTS SATELLITE WEAPON",
         "First known attempt to shoot down a missile from orbit, sources say."),
        ("SAUDI JETS STRIKE HOUTHIS",
         "Coalition hits a Sanaa fuel site after a Riyadh missile is downed."),
        ("NVIDIA DELAYS ITS FILING",
         "Quarterly report held up over internal control lapses."),
        ("BITCOIN BELOW $42,000",
         "First time in three years as crypto slides."),
        ("TRUMP DEFENDS FOREIGN POLICY",
         "Reagan Library speech amid electoral setbacks."),
        ("INDIA'S HENNA JOINS UNESCO LIST",
         "Mehndi traditions gain heritage status."),
    ]
    col_w = (W - 2 * M - 24) // 2
    for i, (head, deck) in enumerate(briefs):
        bx = M + (i % 2) * (col_w + 24)
        by = y + (i // 2) * 48
        d.rectangle([bx, by + 4, bx + 10, by + 14], fill=RED)
        d.text((bx + 18, by), head, font=font(SANS_B, 17), fill=INK)
        d.text((bx + 18, by + 22), deck, font=font(SANS, 15), fill=GREY)
    y += 3 * 48 + 8
    rule(d, M, W - M, y, 1)
    y += 8
    f_foot = font(SANS, 15)
    t = ("US jobs fall by 6,000 in November  •  Lula has a cancerous skin "
         "lesion removed  •  Mangione: \u201cI\u2019m not a hero\u201d")
    d.text(((W - d.textlength(t, font=f_foot)) / 2, y), t, font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    import os
    print("saved entry.png:", os.path.getsize("entry.png"), "bytes")

if __name__ == "__main__":
    main()
