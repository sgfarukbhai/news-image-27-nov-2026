#!/usr/bin/env python3
"""Draw the entry image: a newspaper front page summing up the world news
of Friday 27 November 2026.

Every headline below is a real story from that day, verified against
Reuters / Associated Press / NDTV / Moneycontrol reporting of 27 Nov 2026:
  - EU summit in Brussels ends after 12+ hours with no deal on the
    2028-2034 budget or a EUR 45bn loan for Ukraine (24 states backed it;
    decision pushed to December).
  - Drone attack in Kuwait kills two Italian technicians; Kuwait and Italy
    blame Iran, which denies responsibility.
  - Houthi projectile hits Saudi Aramco's Jazan refinery, killing one
    Nepali worker; Brent crude climbs toward $98 a barrel.
  - Russia launches 155 drones at Ukraine overnight; Zelensky warns a new
    mass strike is coming in the days ahead.
  - Israeli strikes kill 10 Palestinians across Gaza, including senior
    Hamas official Khaled Abu Nada.
  - Thanksgiving storm on the US East Coast cuts power to ~800,000
    customers, cancels 400 flights, postpones the Macy's parade a day.
  - Karachi building collapse: death toll rises to 7, 14 still missing.
  - DR Congo Ebola outbreak passes 12,000 confirmed cases (5,904 dead).
  - New Zealand final count: governing coalition holds 65 of 130 seats,
    one short of a majority; hung parliament.
  - Spain ends campaigning ahead of Sunday's snap general election.

Output: entry.png, 1024x1024, deterministic (no timestamps, no randomness).
Run: python3 draw_image.py
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 18, 18)           # near-black
RED = (178, 34, 34)          # brick red accent
GREY = (90, 86, 78)
RULE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, text, fnt, width, leading, color=INK):
    """Draw a wrapped paragraph; returns y after the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, width, leading):
    return para(draw, x, y, text, fnt, width, leading)


def kicker(draw, x, y, text, color=RED):
    fnt = font(SANS_B, 21)
    draw.text((x, y), text, font=fnt, fill=color)
    return y + 30


def hrule(draw, x0, x1, y, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def vrule(draw, x, y0, y1, width=1, color=(150, 146, 136)):
    draw.line([(x, y0), (x, y1)], fill=color, width=width)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36                      # page margin
    R = W - M                   # right edge

    # ---- top dateline strip ----
    f_top = font(SANS_B, 20)
    d.text((M, 26), "FRIDAY, 27 NOVEMBER 2026", font=f_top, fill=INK)
    right = "ONE DAY  •  ONE IMAGE"
    d.text((R - d.textlength(right, font=f_top), 26), right,
           font=f_top, fill=GREY)
    hrule(d, M, R, 58, width=3)
    hrule(d, M, R, 63, width=1)

    # ---- masthead (fit to page width) ----
    mast = "THE WORLD TODAY"
    msize = 96
    while True:
        f_mast = font(SERIF_B, msize)
        if d.textlength(mast, font=f_mast) <= R - M:
            break
        msize -= 2
    d.text(((W - d.textlength(mast, font=f_mast)) / 2, 74), mast,
           font=f_mast, fill=INK)
    f_sub = font(SERIF_I, 25)
    sub = "The day's world news, summed up in a single picture"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 74 + msize + 14), sub,
           font=f_sub, fill=GREY)
    rule_y = 74 + msize + 14 + 34
    hrule(d, M, R, rule_y, width=3)
    hrule(d, M, R, rule_y + 5, width=1)

    # ---- lead block: EU (left) + Middle East (right) ----
    y = rule_y + 20
    # left: EU deadlock
    lx, lw = M, 596
    y1 = kicker(d, lx, y, "EUROPE  —  LEAD STORY")
    y1 = headline(d, lx, y1 + 4,
                  "EU DEADLOCKS ON €45bn UKRAINE LOAN",
                  font(SERIF_B, 44), lw, 50)
    y1 = para(d, lx, y1 + 10,
              "Leaders end 12 hours of summit talks in Brussels with no "
              "deal on the bloc's 2028–2034 budget or the extra loan for "
              "Kyiv. Twenty-four states backed it — no decision until "
              "December.",
              font(SERIF, 21), lw, 28)
    # right: Middle East
    rx, rw = 668, R - 668
    y2 = kicker(d, rx, y, "MIDDLE EAST ON EDGE")
    y2 = headline(d, rx, y2 + 4,
                  "DRONE STRIKE IN KUWAIT KILLS TWO; HOUTHIS HIT SAUDI REFINERY",
                  font(SERIF_B, 27), rw, 33)
    y2 = para(d, rx, y2 + 8,
              "Two Italian technicians die in a drone attack Kuwait blames "
              "on Iran, which denies it. A Houthi projectile hits Aramco's "
              "Jazan refinery, killing one worker. Brent climbs toward "
              "$98.",
              font(SERIF, 20), rw, 27)
    lead_bottom = max(y1, y2)
    vrule(d, 648, y, lead_bottom)
    hrule(d, M, R, lead_bottom + 16, width=2)

    # ---- middle row: three stories ----
    y = lead_bottom + 20
    cols = [
        ("UKRAINE", "155 DRONES IN ONE NIGHT",
         "Russia launches 155 drones at Ukraine overnight; air defences "
         "down 110. Zelensky warns a new mass strike is coming."),
        ("GAZA", "10 KILLED IN STRIKES",
         "Israeli strikes kill 10 Palestinians across Gaza, including "
         "senior Hamas official Khaled Abu Nada."),
        ("UNITED STATES", "STORM DARKENS THANKSGIVING",
         "Wind and floods cut power to 800,000 on the East Coast; 400 "
         "flights cancelled; Macy's parade postponed a day."),
    ]
    cw = 296
    gap = 32
    mid_bottom = y
    for i, (kick, head, body) in enumerate(cols):
        x = M + i * (cw + gap)
        yy = kicker(d, x, y, kick)
        yy = headline(d, x, yy + 4, head, font(SERIF_B, 26), cw, 32)
        yy = para(d, x, yy + 8, body, font(SERIF, 19), cw, 26)
        mid_bottom = max(mid_bottom, yy)
    for i in range(2):
        x = M + i * (cw + gap)
        vrule(d, x + cw + gap // 2, y, mid_bottom)
    hrule(d, M, R, mid_bottom + 16, width=2)

    # ---- bottom row: four briefs ----
    y = mid_bottom + 20
    briefs = [
        ("KARACHI", "Collapse toll rises to 7; 14 still missing."),
        ("CONGO", "Ebola passes 12,000 cases; 5,904 dead."),
        ("NEW ZEALAND", "Hung parliament: coalition 65 of 130 seats."),
        ("SPAIN", "Snap election on Sunday as campaign ends."),
    ]
    bw = 224
    bgap = 12
    bot_bottom = y
    for i, (kick, body) in enumerate(briefs):
        x = M + i * (bw + bgap)
        yy = kicker(d, x, y, kick)
        yy = para(d, x, yy + 2, body, font(SERIF, 19), bw, 26)
        bot_bottom = max(bot_bottom, yy)
    for i in range(3):
        x = M + i * (bw + bgap)
        vrule(d, x + bw + bgap // 2, y, bot_bottom)
    foot_rule = bot_bottom + 18
    hrule(d, M, R, foot_rule, width=3)
    hrule(d, M, R, foot_rule + 5, width=1)

    # ---- footer ----
    f_foot = font(SANS, 18)
    foot = ("Sources: Reuters  •  Associated Press  •  NDTV  •  Moneycontrol"
            "   —   All events of Friday 27 November 2026")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, foot_rule + 14), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
