#!/usr/bin/env python3
"""Draw a newspaper-front-page infographic summing up the world news of
Saturday 5 December 2026. Deterministic: no timestamps, no randomness,
no network. Run: python3 tools/render.py  ->  writes entry.png next to
the repository root (the folder above tools/)."""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (18, 18, 18)
RED = (163, 18, 18)
NAVY = (29, 53, 87)
GREY = (90, 86, 76)
LIGHT_LINE = (198, 190, 170)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "entry.png")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_center(draw, text, fnt, cx, y, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text,
              font=fnt, fill=fill)


def panel(draw, x, y, w, h, kicker, headline, deck, icon):
    """One story panel: icon square on the left, text on the right."""
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=LIGHT_LINE, width=2)
    pad = 16
    icon_box = 108
    ix, iy = x + pad, y + (h - icon_box) // 2
    icon(draw, ix, iy, icon_box)
    tx = x + pad + icon_box + 16
    tw = w - pad - (tx - x)
    f_kick = font(SANS_BOLD, 17)
    f_head = font(SANS_BOLD, 27)
    f_deck = font(SANS, 19)
    draw.text((tx, y + 14), kicker, font=f_kick, fill=RED)
    head_lines = wrap(draw, headline, f_head, tw)
    hy = y + 40
    for line in head_lines:
        draw.text((tx, hy), line, font=f_head, fill=INK)
        hy += 32
    dy = hy + 6
    for line in wrap(draw, deck, f_deck, tw):
        draw.text((tx, dy), line, font=f_deck, fill=(52, 48, 40))
        dy += 24


# ---------------------------------------------------------------- icons
def icon_mine(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(226, 214, 188),
                outline=INK, width=2)
    d.polygon([(x + 8, y + s - 8), (x + s // 2 - 6, y + 22),
               (x + s // 2 + 22, y + s - 8)], fill=(122, 102, 78))
    d.polygon([(x + s // 2 + 4, y + s - 8), (x + s - 14, y + 34),
               (x + s - 8, y + s - 8)], fill=(94, 80, 62))
    d.pieslice([x + s // 2 - 22, y + s - 46, x + s // 2 + 22, y + s - 2],
               180, 360, fill=(20, 20, 20))
    d.rectangle([x + s // 2 - 22, y + s - 24, x + s // 2 + 22, y + s - 8],
                fill=(20, 20, 20))
    d.ellipse([x + s - 34, y + 12, x + s - 14, y + 32], fill=(214, 164, 32),
              outline=INK, width=2)
    d.arc([x + s - 34, y + 12, x + s - 14, y + 32], 200, 340, fill=INK, width=2)


def icon_tunnel(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(38, 38, 38),
                outline=INK, width=2)
    d.pieslice([x + 14, y + 18, x + s - 14, y + s - 10], 180, 360,
               fill=(12, 12, 12))
    d.rectangle([x + 14, y + (18 + s - 10) // 2, x + s - 14, y + s - 10],
                fill=(12, 12, 12))
    cx = x + s // 2
    d.polygon([(cx - 20, y + s - 14), (cx - 26, y + s - 52), (cx - 10, y + s - 40),
               (cx - 4, y + s - 66), (cx + 8, y + s - 42), (cx + 22, y + s - 54),
               (cx + 20, y + s - 14)], fill=(232, 110, 24))
    d.polygon([(cx - 10, y + s - 14), (cx - 12, y + s - 34), (cx, y + s - 26),
               (cx + 10, y + s - 36), (cx + 10, y + s - 14)],
              fill=(245, 196, 66))


def icon_podium(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(226, 214, 188),
                outline=INK, width=2)
    d.line([x + 22, y + 18, x + 22, y + 62], fill=INK, width=3)
    d.line([x + 22, y + 18, x + 44, y + 18], fill=RED, width=3)
    for i in range(3):
        d.line([x + 26, y + 22 + i * 3, x + 44, y + 22 + i * 3],
               fill=(255, 255, 255), width=2)
    d.line([x + s - 30, y + 16, x + s - 30, y + 58], fill=INK, width=3)
    d.ellipse([x + s - 36, y + 8, x + s - 24, y + 20], fill=INK)
    d.polygon([(x + 34, y + 62), (x + s - 34, y + 62), (x + s - 22, y + s - 10),
               (x + 22, y + s - 10)], fill=(70, 70, 70))
    d.rectangle([x + 30, y + 66, x + s - 30, y + 74], fill=NAVY)


def icon_flag(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(226, 214, 188),
                outline=INK, width=2)
    fx, fy, fw, fh = x + 14, y + 22, s - 28, 52
    for i in range(7):
        col = (178, 34, 52) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7],
                    fill=col)
    d.rectangle([fx, fy, fx + fw * 2 // 5, fy + fh * 4 // 7], fill=NAVY)
    for r in range(2):
        for c in range(3):
            px = fx + 8 + c * 12
            py = fy + 8 + r * 11
            d.polygon([(px, py - 4), (px + 1, py - 1), (px + 4, py - 1),
                       (px + 2, py + 1), (px + 3, py + 4), (px, py + 2),
                       (px - 3, py + 4), (px - 2, py + 1), (px - 4, py - 1),
                       (px - 1, py - 1)], fill=(255, 255, 255))
    d.text((x + s // 2 - 24, y + s - 28), "1961", font=font(SANS_BOLD, 20),
           fill=RED)


def icon_bank(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(226, 214, 188),
                outline=INK, width=2)
    d.polygon([(x + 10, y + 34), (x + s // 2, y + 12), (x + s - 10, y + 34)],
              fill=NAVY)
    for i in range(3):
        cx = x + 24 + i * (s - 48) // 2
        d.rectangle([cx - 6, y + 40, cx + 6, y + s - 26], fill=(70, 70, 70))
    d.rectangle([x + 10, y + s - 26, x + s - 10, y + s - 16], fill=NAVY)
    d.text((x + s // 2 - 13, y + 40), "%", font=font(SANS_BOLD, 30),
           fill=(255, 255, 255))


def icon_dome(d, x, y, s):
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=(226, 214, 188),
                outline=INK, width=2)
    d.pieslice([x + s // 2 - 26, y + 16, x + s // 2 + 26, y + 68], 180, 360,
               fill=NAVY)
    d.rectangle([x + s // 2 - 26, y + 42, x + s // 2 + 26, y + 48], fill=NAVY)
    d.rectangle([x + 16, y + 48, x + s - 16, y + 56], fill=(70, 70, 70))
    for i in range(4):
        cx = x + 26 + i * (s - 52) // 3
        d.rectangle([cx - 4, y + 56, cx + 4, y + s - 22], fill=(70, 70, 70))
    d.rectangle([x + 14, y + s - 22, x + s - 14, y + s - 14], fill=NAVY)
    d.rectangle([x + s // 2 - 12, y + 62, x + s // 2 + 12, y + 76],
                fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + s // 2 - 5, y + 64), "✓", font=font(SANS_BOLD, 12), fill=RED)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 34], fill=INK)
    draw_center(d, "THE WORLD IN ONE DAY", font(SERIF, 20), W // 2, 4,
                fill=(248, 243, 230))
    draw_center(d, "SATURDAY 5 DECEMBER 2026", font(SANS_BOLD, 40), W // 2, 44)
    draw_center(d, "The day's most consequential stories, in one picture",
                font(SANS, 21), W // 2, 96, fill=GREY)
    d.line([28, 132, W - 28, 132], fill=RED, width=4)
    d.line([28, 140, W - 28, 140], fill=INK, width=2)

    # Lead story: Pakistan hostages
    y = 156
    d.rectangle([28, y, W - 28, y + 196], outline=LIGHT_LINE, width=2)
    icon_mine(d, 44, y + 44, 108)
    tx = 172
    d.text((tx, y + 14), "LEAD  •  PAKISTAN", font=font(SANS_BOLD, 18), fill=RED)
    d.text((tx, y + 40), "HOSTAGES SEIZED AT", font=font(SANS_BOLD, 34), fill=INK)
    d.text((tx, y + 78), "BARRICK GOLD MINE", font=font(SANS_BOLD, 34), fill=INK)
    deck = ("Militants storm the Reko Diq copper-gold camp in Balochistan "
            "in the early hours of Saturday, taking foreign workers "
            "hostage; security forces launch a rescue operation.")
    dy = y + 122
    for line in wrap(d, deck, font(SANS, 21), W - 28 - tx - 16):
        d.text((tx, dy), line, font=font(SANS, 21), fill=(52, 48, 40))
        dy += 26

    # Two-by-two grid
    gy = 366
    gh = 186
    gw = (W - 56 - 16) // 2
    panel(d, 28, gy, gw, gh, "CHINA",
          "Tunnel fire kills 26",
          "Truck blaze traps vehicles in a Fujian expressway tunnel; "
          "the toll is confirmed on Saturday.", icon_tunnel)
    panel(d, 28 + gw + 16, gy, gw, gh, "UNITED STATES",
          "Waltz named press secretary",
          "Trump picks UN ambassador Mike Waltz to run the briefing "
          "room from 1 January.", icon_podium)
    panel(d, 28, gy + gh + 12, gw, gh, "UNITED STATES",
          "Firing squad due at Fort Hood",
          "First US military execution since 1961, set for Saturday "
          "after the Supreme Court clears the way.", icon_flag)
    panel(d, 28 + gw + 16, gy + gh + 12, gw, gh, "INDIA",
          "India raises rates to 6%",
          "The Reserve Bank lifts its repo rate by half a point in a "
          "bid to tame inflation.", icon_bank)

    # Full-width strip: India parliament
    sy = gy + 2 * gh + 24
    d.rectangle([28, sy, W - 28, sy + 112], outline=LIGHT_LINE, width=2)
    icon_dome(d, 44, sy + 2, 108)
    d.text((172, sy + 12), "INDIA  •  PARLIAMENT", font=font(SANS_BOLD, 17),
           fill=RED)
    d.text((172, sy + 36), "Women's reservation and delimitation bills pass",
           font=font(SANS_BOLD, 26), fill=INK)
    d.text((172, sy + 70),
           "The Rajya Sabha approves the landmark bills, 177 votes to pass.",
           font=font(SANS, 20), fill=(52, 48, 40))

    # Ticker
    ty = sy + 112 + 14
    d.rectangle([28, ty, W - 28, ty + 88], fill=INK)
    d.text((44, ty + 10), "ALSO TODAY", font=font(SANS_BOLD, 18),
           fill=(245, 196, 66))
    d.text((44, ty + 34),
           "Gukesh and Sindarov draw Game 9 of the World Chess Championship",
           font=font(SANS, 18), fill=(248, 243, 230))
    d.text((44, ty + 58),
           "Four cheetah cubs born at Kuno, India  •  SpiceJet halts "
           "scheduled flights",
           font=font(SANS, 18), fill=(248, 243, 230))

    # Footer
    draw_center(d, "All events shown happened, or were first reported, on "
                   "Saturday 5 December 2026.",
                font(SANS, 17), W // 2, ty + 96, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
