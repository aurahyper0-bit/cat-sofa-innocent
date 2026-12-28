#!/usr/bin/env python3
"""Draw entry.png: an innocent cat beside a sofa it definitely never touched.

Bold flat cartoon shapes so the joke reads at thumbnail size: the cat sits
upright with huge innocent eyes and neatly folded paws, while the sofa next
to it is shredded, dented in a cat shape, covered in fur, with stuffing
bursting out and a cushion toppled on the floor. No text anywhere.
"""
import math
import random

from PIL import Image, ImageDraw

W, H = 1600, 1200
rng = random.Random(42)

img = Image.new("RGB", (W, H), (247, 231, 205))
d = ImageDraw.Draw(img, "RGBA")

# --- room -----------------------------------------------------------------
d.rectangle([0, 0, W, 830], fill=(247, 231, 205))          # wall
d.rectangle([0, 830, W, H], fill=(196, 141, 94))           # floor
for x in range(0, W, 200):                                  # floor boards
    d.line([(x, 830), (x - 120, H)], fill=(176, 122, 78), width=5)
d.rectangle([0, 812, W, 838], fill=(222, 196, 158))        # skirting

# rug
d.ellipse([120, 900, 1520, 1180], fill=(178, 74, 74))
d.ellipse([190, 930, 1450, 1155], fill=(199, 98, 88))
d.ellipse([300, 965, 1340, 1125], fill=(178, 74, 74))

# crooked picture frame on the wall (knocked askew, of course)
frame = Image.new("RGBA", (340, 260), (0, 0, 0, 0))
fd = ImageDraw.Draw(frame)
fd.rounded_rectangle([4, 4, 336, 256], 10, fill=(120, 82, 50))
fd.rectangle([28, 28, 312, 232], fill=(168, 205, 224))
fd.ellipse([215, 55, 285, 125], fill=(250, 205, 90))       # sun
fd.polygon([(28, 232), (140, 110), (235, 232)], fill=(96, 150, 110))
fd.polygon([(150, 232), (250, 130), (312, 232)], fill=(76, 130, 94))
img.paste(frame.rotate(9, expand=True, resample=Image.BICUBIC), (1050, 70), frame.rotate(9, expand=True, resample=Image.BICUBIC))

# floor lamp, shade tilted
d.line([(1470, 830), (1470, 330)], fill=(90, 70, 60), width=14)
d.ellipse([1395, 815, 1545, 855], fill=(90, 70, 60))
shade = Image.new("RGBA", (300, 230), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
sd.polygon([(70, 10), (230, 10), (285, 220), (15, 220)], fill=(244, 183, 84))
sd.polygon([(70, 10), (230, 10), (245, 90), (55, 90)], fill=(250, 205, 120))
shade_r = shade.rotate(-13, expand=True, resample=Image.BICUBIC)
img.paste(shade_r, (1305, 120), shade_r)
d = ImageDraw.Draw(img, "RGBA")

# --- sofa -----------------------------------------------------------------
SOFA = (38, 128, 140)
SOFA_D = (27, 99, 110)
SOFA_L = (58, 156, 168)

# shadow
d.ellipse([560, 880, 1460, 960], fill=(0, 0, 0, 45))
# backrest
d.rounded_rectangle([600, 380, 1400, 760], 70, fill=SOFA)
d.rounded_rectangle([600, 380, 1400, 470], 70, fill=SOFA_L)
# back cushions
for x0 in (650, 1010):
    d.rounded_rectangle([x0, 440, x0 + 330, 700], 45, fill=SOFA_L, outline=SOFA_D, width=6)
# seat cushions
for x0 in (650, 1010):
    d.rounded_rectangle([x0, 690, x0 + 330, 820], 40, fill=(48, 142, 154), outline=SOFA_D, width=6)
# base + legs
d.rounded_rectangle([600, 800, 1400, 885], 30, fill=SOFA_D)
for x in (640, 1330):
    d.rectangle([x, 880, x + 34, 930], fill=(90, 62, 42))
# armrests
d.rounded_rectangle([545, 560, 700, 890], 60, fill=SOFA, outline=SOFA_D, width=6)
d.rounded_rectangle([1300, 560, 1455, 890], 60, fill=SOFA, outline=SOFA_D, width=6)
d.rounded_rectangle([545, 560, 700, 640], 55, fill=SOFA_L)
d.rounded_rectangle([1300, 560, 1455, 640], 55, fill=SOFA_L)

# cat-shaped dent pressed into the right seat cushion
d.ellipse([1060, 700, 1300, 815], fill=(30, 105, 118))
d.ellipse([1130, 665, 1240, 760], fill=(30, 105, 118))     # head of the dent
for ex in (1145, 1205):                                     # ear dents
    d.polygon([(ex, 685), (ex + 22, 640), (ex + 44, 685)], fill=(30, 105, 118))

# --- the evidence ---------------------------------------------------------
def claw_marks(cx, cy, scale=1.0, angle=0.35, n=4):
    for i in range(n):
        x = cx + i * 26 * scale
        pts = []
        for t in range(21):
            u = t / 20
            px = x + math.sin(angle) * 150 * scale * u + 14 * scale * math.sin(u * math.pi)
            py = cy + math.cos(angle) * 150 * scale * u
            pts.append((px, py))
        d.line(pts, fill=(240, 244, 240), width=max(3, int(9 * scale)))
        d.line([(p[0] + 5, p[1]) for p in pts], fill=(20, 70, 80), width=max(2, int(4 * scale)))

claw_marks(580, 600, 1.0)          # left armrest, shredded
claw_marks(1330, 590, 1.1, -0.3)   # right armrest
claw_marks(700, 470, 0.8, 0.2)     # back cushion
claw_marks(1080, 480, 0.7, -0.25)

def stuffing(cx, cy, r):
    for _ in range(26):
        a = rng.uniform(0, 6.283)
        rr = rng.uniform(0, r)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.7
        s = rng.uniform(14, 34)
        d.ellipse([x - s, y - s * 0.7, x + s, y + s * 0.7], fill=(252, 250, 242))

stuffing(620, 640, 55)             # bursting from left armrest
stuffing(1395, 625, 60)            # bursting from right armrest
stuffing(760, 560, 40)             # back cushion tear
# stuffing trail across the floor toward the cat
for (x, y, r) in [(900, 950, 34), (760, 985, 28), (640, 1015, 24), (540, 1040, 18)]:
    stuffing(x, y, r)

# toppled cushion on the floor, clawed
cush = Image.new("RGBA", (380, 300), (0, 0, 0, 0))
cd = ImageDraw.Draw(cush)
cd.rounded_rectangle([10, 40, 370, 270], 55, fill=SOFA_L, outline=SOFA_D, width=7)
for i in range(4):
    x = 120 + i * 34
    cd.line([(x, 80), (x + 45, 230)], fill=(240, 244, 240), width=10)
for _ in range(18):
    x, y = rng.uniform(150, 300), rng.uniform(90, 220)
    s = rng.uniform(12, 26)
    cd.ellipse([x - s, y - s * 0.7, x + s, y + s * 0.7], fill=(252, 250, 242))
cush_r = cush.rotate(24, expand=True, resample=Image.BICUBIC)
img.paste(cush_r, (880, 880), cush_r)
d = ImageDraw.Draw(img, "RGBA")

# orange fur tufts all over the sofa
def fur(cx, cy, n=14, spread=90):
    for _ in range(n):
        x = cx + rng.uniform(-spread, spread)
        y = cy + rng.uniform(-spread * 0.4, spread * 0.4)
        a = rng.uniform(0, 6.283)
        d.line([(x, y), (x + 26 * math.cos(a), y + 10 * math.sin(a))],
               fill=(238, 138, 52), width=5)

fur(820, 520)
fur(1180, 540)
fur(820, 750)
fur(1180, 770)
fur(625, 700, 10, 45)
fur(1375, 710, 10, 45)
fur(1000, 930, 10, 160)

# knocked-over plant pot by the sofa leg
d.polygon([(470, 930), (560, 930), (540, 1010), (490, 1010)], fill=(178, 96, 66))
d.ellipse([455, 905, 575, 945], fill=(120, 84, 56))
for a in range(-70, 80, 18):
    rad = math.radians(a)
    d.line([(515, 915), (515 + 95 * math.sin(rad), 915 - 95 * math.cos(rad))],
           fill=(70, 140, 80), width=9)

# --- the cat: complete innocence ------------------------------------------
CAT = (240, 145, 55)
CAT_D = (214, 116, 36)
CREAM = (253, 238, 214)

d.ellipse([150, 1010, 560, 1085], fill=(0, 0, 0, 45))      # shadow
# tail curled neatly around the front paws
d.arc([120, 880, 590, 1090], start=15, end=195, fill=CAT, width=52)
for t in range(6):
    a = math.radians(35 + t * 26)
    x, y = 355 + 235 * math.cos(a), 985 - 105 * math.sin(a)
    d.line([(x - 14, y - 20), (x + 14, y + 20)], fill=CAT_D, width=13)
# body, sitting upright
d.ellipse([185, 640, 525, 1060], fill=CAT)
d.ellipse([265, 760, 445, 1045], fill=CREAM)               # chest
for i, y in enumerate((700, 760, 820)):                     # back stripes
    d.arc([200, y - 60, 510, y + 90], start=200, end=340, fill=CAT_D, width=16)
# front legs straight down, paws together
for x0 in (300, 368):
    d.rounded_rectangle([x0, 850, x0 + 56, 1055], 26, fill=CAT)
    d.ellipse([x0 - 6, 1015, x0 + 62, 1075], fill=CREAM)
    for tx in (x0 + 16, x0 + 34):
        d.line([(tx, 1032), (tx, 1058)], fill=CAT_D, width=5)
# a tell-tale tuft of sofa stuffing stuck to one paw
stuffing(312, 1010, 13)
# head
d.ellipse([175, 330, 535, 690], fill=CAT)
# ears
d.polygon([(215, 400), (245, 235), (345, 340)], fill=CAT)
d.polygon([(495, 400), (465, 235), (365, 340)], fill=CAT)
d.polygon([(240, 375), (258, 285), (315, 345)], fill=(250, 183, 178))
d.polygon([(470, 375), (452, 285), (395, 345)], fill=(250, 183, 178))
# forehead stripes
for x in (320, 355, 390):
    d.line([(x, 345), (x, 405)], fill=CAT_D, width=13)
# muzzle
d.ellipse([275, 520, 435, 655], fill=CREAM)
# huge innocent eyes, looking straight at the viewer
for cx in (278, 432):
    d.ellipse([cx - 58, 430, cx + 58, 560], fill=(255, 255, 255))
    d.ellipse([cx - 42, 448, cx + 42, 548], fill=(52, 120, 84))
    d.ellipse([cx - 24, 466, cx + 24, 532], fill=(24, 24, 28))
    d.ellipse([cx - 16, 462, cx + 14, 500], fill=(255, 255, 255))
    d.ellipse([cx + 8, 512, cx + 26, 532], fill=(255, 255, 255))
# raised innocent brows
d.arc([222, 385, 338, 455], start=195, end=335, fill=CAT_D, width=12)
d.arc([374, 385, 490, 455], start=205, end=345, fill=CAT_D, width=12)
# nose + tiny 'who, me?' mouth
d.polygon([(338, 548), (374, 548), (356, 574)], fill=(238, 120, 130))
d.arc([318, 560, 358, 600], start=15, end=150, fill=(150, 80, 60), width=7)
d.arc([354, 560, 394, 600], start=30, end=165, fill=(150, 80, 60), width=7)
# whiskers
for sgn, x0 in ((-1, 300), (1, 412)):
    for dy, tilt in ((-18, -26), (2, 0), (22, 26)):
        d.line([(x0, 565 + dy), (x0 + sgn * 130, 565 + dy + tilt)],
               fill=(120, 100, 90), width=5)
# blush of innocence
d.ellipse([205, 545, 275, 590], fill=(250, 170, 150, 120))
d.ellipse([437, 545, 507, 590], fill=(250, 170, 150, 120))
# one strand of teal sofa fabric caught on a whisker
d.line([(470, 600), (545, 640)], fill=SOFA, width=9)
d.line([(545, 640), (530, 672)], fill=SOFA, width=7)

# Gate: at most 1024x1024. Render large for clean edges, ship 1024x768.
img = img.resize((1024, 768), Image.LANCZOS)
img.save("entry.png")
print("wrote entry.png", img.size)
