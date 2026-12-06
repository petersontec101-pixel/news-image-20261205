"""Draws entry.png (the committed image). Build-time only; main.py just copies the result.
Photos in assets/ are AI-generated illustrations (not real news photographs).
Fonts: Noto Serif / Noto Sans (SIL Open Font License), read from the build machine."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

W = H = 1024
FD = "/usr/share/fonts/truetype/noto/"
def F(n, s): return ImageFont.truetype(FD + n + ".ttf", s)
BLACK = lambda s: F("NotoSerifDisplay-CondensedBlack", s)
XBLACK = lambda s: F("NotoSerifDisplay-ExtraCondensedBlack", s)
SBOLD = lambda s: F("NotoSerif-CondensedBold", s)
SREG = lambda s: F("NotoSerif-Regular", s)
SCON = lambda s: F("NotoSerif-CondensedMedium", s)
SITAL = lambda s: F("NotoSerif-CondensedItalic", s)
SANSB = lambda s: F("NotoSans-CondensedBold", s)
SANS = lambda s: F("NotoSans-Regular", s)

PAPER = (244, 238, 224); INK = (18, 18, 20); RED = (170, 26, 32); NAVY = (22, 38, 70); GREY = (88, 84, 78)

# paper with faint deterministic grain
rnd = random.Random(20261205)
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tl(t, f): return d.textlength(t, font=f)
def fit(text, mk, width, start):
    s = start
    while tl(text, mk(s)) > width: s -= 1
    return mk(s)
def wrap(text, font, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if tl(t, font) <= width: cur = t
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out
def para(x, y, text, font, width, fill=INK, lh=None):
    lh = lh or int(font.size * 1.3)
    for ln in wrap(text, font, width):
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y
def center(cx, y, text, font, fill):
    d.text((cx - tl(text, font) / 2, y), text, font=font, fill=fill)
def cover(src, w, h, fx=0.5, fy=0.5):
    s = max(w / src.width, h / src.height)
    im = src.resize((round(src.width * s) + 1, round(src.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

M = 18
# ---------- masthead ----------
gx, gy, gr = 58, 52, 36   # globe
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=NAVY)
for a, b, c, e in [(-24, -20, 6, 4), (-30, 2, -12, 26), (4, -26, 30, -4), (8, 2, 26, 20), (-8, -30, 2, -22)]:
    d.ellipse([gx + a, gy + b, gx + c, gy + e], fill=(214, 220, 228))
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=INK, width=2)

f = fit("THE WORLD DAILY", BLACK, 690, 76)
center(486, -14, "THE WORLD DAILY", f, INK)
sub = "WORLD NEWS IN ONE PAGE   •   ALL THE DAY'S BIG STORIES"
center(486, 82, sub, SANSB(13), GREY)
d.rectangle([862, 12, W - M, 92], fill=RED)
center((862 + W - M) / 2, 14, "SATURDAY", SBOLD(17), (255, 255, 255))
center((862 + W - M) / 2, 34, "5 DECEMBER", SBOLD(22), (255, 255, 255))
center((862 + W - M) / 2, 60, "2026", SBOLD(24), (255, 255, 255))

# nav strip
d.line([M, 102, W - M, 102], fill=INK, width=2)
d.rectangle([M, 106, 150, 130], fill=RED)
d.text((M + 8, 107), "WORLD NEWS", font=SANSB(16), fill=(255, 255, 255))
x = 172
for t in ["MIDDLE EAST", "PAKISTAN", "CHINA", "UKRAINE", "RUSSIA", "INDONESIA", "U.S. ECONOMY"]:
    d.text((x, 109), t, font=SANSB(14), fill=INK); x += tl(t, SANSB(14)) + 15
    if t != "U.S. ECONOMY": d.line([x - 8, 110, x - 8, 126], fill=GREY, width=1)
d.line([M, 134, W - M, 134], fill=INK, width=1)

# ---------- headline ----------
h1 = "HORMUZ ON THE BRINK"; f1 = fit(h1, BLACK, W - 2 * M, 110)
d.text((M, 128), h1, font=f1, fill=INK)
h2 = "TANKERS HIT, U.S. F-16 LOST"; f2 = fit(h2, BLACK, W - 2 * M, 110)
d.text((M, 214), h2, font=f2, fill=RED)
deck = "Pilot rescued by drone boat; Iran says the strait stays closed until its seven conditions are met."
fd = fit(deck, SITAL, W - 2 * M, 24)
d.text((M, 322), deck, font=fd, fill=INK)

# ---------- hero ----------
hy0, hy1 = 356, 660
lx = 246
hero = cover(Image.open("assets/hero_src.png").convert("RGB"), W - M - lx, hy1 - hy0, 0.5, 0.58)
img.paste(hero, (lx, hy0))
d.rectangle([lx, hy0, W - M, hy1], outline=INK, width=2)
cap = "Illustration. Cause of the F-16 loss is disputed and under U.S. investigation."
cf = SITAL(15)
d.rectangle([lx + 2, hy1 - 26, lx + 16 + tl(cap, cf) + 10, hy1 - 2], fill=(12, 20, 40))
d.text((lx + 12, hy1 - 25), cap, font=cf, fill=(255, 255, 255))
d.line([lx - 12, hy0, lx - 12, hy1], fill=GREY, width=1)
y = hy0 - 4
for head, body in [
    ("F-16 DOWN", "A U.S. Air Force F-16 was lost over the strait. The pilot ejected and was rescued by a drone boat. Iran first claimed a shoot-down, then blamed U.S. friendly fire."),
    ("TANKERS HIT", "Two tankers were struck by projectiles off Fujairah and Dibba, UAE. One caught fire; crews safe."),
    ("DRONE SEIZED", "Iran says it captured a U.S. Navy drone vessel."),
]:
    d.text((M, y), head, font=SANSB(16), fill=RED)
    y = para(M, y + 21, body, SCON(15), lx - M - 22, lh=18) + 5

# ---------- five stories ----------
grid = Image.open("assets/grid_src.png").convert("RGB")
S = 1600 / 900
def cell(c, r):
    xs = [(12, 295), (308, 592), (605, 889)][c]; ys = [(12, 441), (462, 888)][r]
    return grid.crop((int(xs[0] * S), int(ys[0] * S), int(xs[1] * S), int(ys[1] * S)))
stories = [
    (cell(0, 0), 0.45, "CHINA", "TUNNEL FIRE KILLS 26", "A truck caught fire in a Fujian highway tunnel, trapping a bus in smoke."),
    (cell(1, 0), 0.55, "PAKISTAN", "MINE STORMED, HOSTAGES HELD", "Militants killed five at the Reko Diq mine and hold about two dozen hostages."),
    (cell(2, 0), 0.35, "UKRAINE", "RUSSIAN STRIKES HIT KYIV", "At least four dead in Kyiv and Kaniv; a hydropower dam was targeted."),
    (cell(0, 1), 0.60, "RUSSIA", "NUCLEAR LAB BLAST KILLS 5", "Explosion at the Sarov research centre; no radiation leak reported."),
    (cell(1, 1), 0.70, "INDONESIA", "PAPUA UNREST: 62 DEAD", "Police say about 11,000 people were displaced by the unrest."),
]
sy = 674
d.line([M, sy - 7, W - M, sy - 7], fill=INK, width=2)
cw = (W - 2 * M) / 5; iw = int(cw) - 14; ih = 116
for i, (im, fy, tag, head, body) in enumerate(stories):
    x = int(M + i * cw) + (0 if i == 0 else 7)
    if i: d.line([x - 7, sy, x - 7, 932], fill=GREY, width=1)
    img.paste(cover(im, iw, ih, 0.5, fy), (x, sy))
    d.rectangle([x, sy, x + iw, sy + ih], outline=INK, width=1)
    tf = SANSB(12); d.rectangle([x, sy + ih - 18, x + tl(tag, tf) + 12, sy + ih], fill=RED)
    d.text((x + 6, sy + ih - 18), tag, font=tf, fill=(255, 255, 255))
    y = sy + ih - 2
    sz = 27
    while len(wrap(head, XBLACK(sz), iw)) > 2: sz -= 1
    hf = XBLACK(sz)
    for ln in wrap(head, hf, iw):
        d.text((x, y), ln, font=hf, fill=INK); y += sz + 1
    y = sy + ih + 62
    d.line([x, y, x + iw, y], fill=RED, width=2)
    para(x, y + 5, body, SCON(14), iw, lh=17)

# ---------- also today + markets ----------
d.rectangle([0, 936, W, 978], fill=NAVY)
d.text((M, 944), "ALSO TODAY", font=SANSB(17), fill=(255, 210, 90))
also = "Tunisia: migrant boat sinks, 23 dead   •   Riyadh: Houthi missile shot down, third night   •   Gambia votes for president"
d.text((M + 112, 946), also, font=fit(also, SANSB, W - 2 * M - 114, 16), fill=(255, 255, 255))
d.rectangle([0, 978, W, H], fill=INK)
d.text((M, 981), "U.S. JOBS SHOCK", font=SANSB(15), fill=(255, 210, 90))
d.text((M, 1000), "Payrolls -6,000 vs +90,000 forecast", font=SANSB(14), fill=(235, 235, 235))
x = 276
for name, val in [("S&P 500", "-1.47%"), ("NASDAQ", "-2.37%"), ("DOW", "-0.77%"), ("NVIDIA", "-7.81%")]:
    d.text((x, 984), name, font=SANSB(13), fill=(200, 200, 200))
    d.polygon([(x + 62, 992), (x + 78, 992), (x + 70, 1008)], fill=(238, 70, 60))
    d.text((x + 84, 979), val, font=SANSB(27), fill=(255, 112, 100))
    x += 188

img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG) if False else img
img.save("entry.png", optimize=True)
import os; print(img.size, os.path.getsize("entry.png"))
