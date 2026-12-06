#!/usr/bin/env python3
"""Draw the world news of Saturday 5 December 2026 as a single
newspaper-style infographic (1024x1024 PNG). Stdlib + Pillow only.
Run: python3 render.py  -> writes entry.png next to this file."""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (176, 42, 30)
NAVY = (20, 33, 61)
GREY = (90, 86, 76)
RULE = (26, 26, 26)
LIGHT = (233, 227, 214)

FD = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_KICK = font("DejaVuSans-Bold.ttf", 20)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_LEAD_BODY = font("DejaVuSans.ttf", 20)
F_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_BODY = font("DejaVuSans.ttf", 17)
F_BRIEF = font("DejaVuSans.ttf", 16)
F_MKT_LBL = font("DejaVuSans-Bold.ttf", 14)
F_MKT_VAL = font("DejaVuSans.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 15)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=5):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 36  # margin
X0, X1 = M, W - M

# ---- Masthead ----
d.text((X0, 26), "THE WORLD IN ONE DAY", font=F_TITLE, fill=INK)
d.rectangle([X0, 104, X1, 108], fill=RULE)
d.text((X0, 118), "Saturday, 5 December 2026", font=F_DATE, fill=RED)
d.text((X1, 122), "WORLD NEWS  •  ONE PAGE", font=F_KICK, fill=GREY, anchor="ra")
d.rectangle([X0, 162, X1, 166], fill=RULE)

# ---- Lead story: Strait of Hormuz ----
LY = 178
d.rectangle([X0, LY, X1, LY + 100], fill=NAVY)
d.text((X0 + 18, LY + 8), "CRISIS IN THE GULF  —  LEAD STORY", font=F_KICK, fill=(232, 196, 120))
d.text((X0 + 18, LY + 32),
       "US fighter jet crashes near Strait of Hormuz;",
       font=F_LEAD_HEAD, fill=(255, 255, 255))
d.text((X0 + 18, LY + 64),
       "two tankers burn off the UAE",
       font=F_LEAD_HEAD, fill=(255, 255, 255))
# lead body sits below the navy block
by = LY + 110
by = draw_wrapped(d, X0, by,
    "An F-16 went down near the vital oil waterway and its pilot was rescued by a US "
    "drone boat off Oman. Iran said the jet was hit by friendly fire from another US "
    "fighter. Two tankers caught fire off Fujairah after attacks.",
    F_LEAD_BODY, X1 - X0, INK, spacing=4)

# ---- Grid: six stories, 2 columns x 3 rows ----
GY = by + 12
d.rectangle([X0, GY, X1, GY + 2], fill=RULE)
GY += 12
CELL_W = (X1 - X0 - 24) // 2
CELL_H = 136
ROW_GAP = 10

stories = [
    ("UKRAINE",
     "Missile strike kills 4 in Kyiv",
     "A Russian missile hit the Oasis shopping centre in Kyiv, killing 4 and "
     "wounding 12. MI6 says Russian military deaths exceed 600,000 since 2022."),
    ("UNITED STATES",
     "Jobs stall as stocks slide on AI fears",
     "November payrolls were essentially unchanged, down 6,000 against 90,000 "
     "expected. Unemployment fell to 4.0%. The S&P 500 fell 1.47%."),
    ("ARTIFICIAL INTELLIGENCE",
     "Cognition valued at $78bn; Alibaba opens Qwen4",
     "Cognition raised over $3bn at a $78bn valuation; Alibaba opened Qwen4, "
     "a 1-million-token model."),
    ("CHINA",
     "Tunnel truck fire kills 26 in Fujian",
     "A truck caught fire inside a highway tunnel in Fujian province, killing "
     "26 people."),
    ("PAKISTAN",
     "Militants attack Reko Diq mine, 5 killed",
     "Gunmen stormed the Reko Diq mine, killing 5 and taking about two "
     "dozen hostages."),
    ("SPACE",
     "China samples asteroid Kamo'oalewa",
     "Tianwen-2 collected material from near-Earth asteroid Kamo'oalewa "
     "(2016 HO3), the smallest body ever sampled. Samples return in 2027."),
]

for i, (kicker, head, body) in enumerate(stories):
    col = i % 2
    row = i // 2
    cx = X0 + col * (CELL_W + 24)
    cy = GY + row * (CELL_H + ROW_GAP)
    d.rectangle([cx, cy, cx + CELL_W, cy + CELL_H], fill=(255, 255, 255),
                outline=(200, 192, 172), width=1)
    d.rectangle([cx, cy, cx + 5, cy + CELL_H], fill=RED)
    tx = cx + 18
    d.text((tx, cy + 8), kicker, font=F_KICK, fill=RED)
    hy = cy + 32
    for line in wrap(d, head, F_HEAD, CELL_W - 32):
        d.text((tx, hy), line, font=F_HEAD, fill=INK)
        hy += 24
    draw_wrapped(d, tx, hy + 4, body, F_BODY, CELL_W - 32, INK, spacing=3)

grid_bottom = GY + 3 * CELL_H + 2 * ROW_GAP

# ---- Also in brief ----
BY = grid_bottom + 10
d.text((X0, BY), "ALSO IN BRIEF", font=F_KICK, fill=RED)
brief = ("Sarov nuclear centre blast kills 5  •  HIV prevention shot reaches Zambia "
         "at $40 a year  •  Gambia votes as Barrow seeks a third term  •  Saudi Arabia "
         "intercepts a missile aimed at Riyadh  •  Strongest El Niño on record, UN "
         "says  •  Floods hit Gaza camps as meningitis rises  •  WEF offers chair "
         "to Lagarde")
by2 = draw_wrapped(d, X0, BY + 26, brief, F_BRIEF, X1 - X0, INK, spacing=4)

# ---- Markets strip ----
MY = by2 + 8
d.rectangle([X0, MY, X1, MY + 78], fill=NAVY)
d.text((X0 + 16, MY + 6), "MARKETS  —  CLOSE, 5 DECEMBER 2026", font=F_KICK,
       fill=(232, 196, 120))
markets = [
    ("S&P 500", "7,297.07", "-1.47%", False),
    ("Nasdaq", "24,186.78", "-2.37%", False),
    ("Nikkei 225", "59,944.73", "-2.70%", False),
    ("Hang Seng", "22,272.52", "-1.17%", False),
    ("FTSE 100", "10,976.26", "+0.46%", True),
    ("DAX", "25,917.05", "+0.40%", True),
    ("Gold", "$3,783.3", "+0.33%", True),
    ("Brent crude", "$91.63", "-1.41%", False),
]
col_w = (X1 - X0) // 4
for i, (name, val, chg, up) in enumerate(markets):
    cx = X0 + (i % 4) * col_w
    cy = MY + 30 + (i // 4) * 22
    arrow = "\u25b2" if up else "\u25bc"
    colour = (120, 220, 140) if up else (255, 120, 100)
    d.text((cx + 16, cy), name + " ", font=F_MKT_LBL, fill=(255, 255, 255))
    nw = d.textlength(name + " ", font=F_MKT_LBL)
    d.text((cx + 16 + nw, cy), val + " " + arrow + chg, font=F_MKT_VAL,
           fill=colour)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
