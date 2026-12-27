"""Code-drawn scene: a cat of complete innocence beside a wrecked sofa.

The cushion evidence tells the story: claw marks on the arm, a
cat-shaped dent, fur everywhere and a toppled cushion on the floor,
while the cat sits bolt upright looking anywhere but at the sofa.
Drawn at 2x with Pillow primitives, downscaled to 1024x1024.
No text, no panels. Writes entry.png to $MAKEFUN_OUTPUT_DIR (/output).
"""
import math
import os
from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (243, 226, 198))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def ellipse(box, **kw):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def rect(box, **kw):
    d.rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def rrect(box, r, **kw):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=int(round(sc(width))), joint="curve")
    for x, y in pts:
        ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2],
                fill=fill)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


# --- warm wall, skirting, floor, rug ---------------------------------------
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)],
           fill=(int(248 - 26 * t), int(233 - 30 * t), int(206 - 34 * t)))
rect([0, 742, 1024, 1024], fill=(176, 124, 82))          # wooden floor
for x in range(0, 1024, 128):
    line([(x, 742), (x - 40, 1024)], (150, 102, 66), 4)
rect([0, 724, 1024, 746], fill=(255, 248, 236))          # skirting board
ellipse([70, 800, 954, 1010], fill=(196, 84, 74))        # rug
ellipse([110, 822, 914, 988], outline=(232, 170, 130), width=sc(8))
ellipse([180, 848, 844, 964], outline=(232, 170, 130), width=sc(5))

# --- window with curtains (left) and a crooked picture (right) -------------
rrect([64, 70, 300, 400], 14, fill=(255, 250, 240))
rect([84, 90, 280, 380], fill=(168, 208, 226))
ellipse([196, 116, 262, 182], fill=(252, 214, 110))      # sun
for cx, cy in [(130, 150), (168, 138), (150, 300), (228, 318)]:
    ellipse([cx - 44, cy - 20, cx + 44, cy + 20], fill=(255, 255, 255, 210))
line([(182, 90), (182, 380)], (255, 250, 240), 10)
line([(84, 235), (280, 235)], (255, 250, 240), 10)
poly([(64, 70), (128, 70), (104, 400), (64, 400)], fill=(214, 120, 92))
poly([(300, 70), (236, 70), (260, 400), (300, 400)], fill=(214, 120, 92))
# picture frame knocked crooked by somebody, surely not the cat
poly([(742, 96), (950, 128), (928, 300), (720, 268)], fill=(120, 78, 48))
poly([(762, 118), (928, 144), (910, 278), (744, 252)], fill=(190, 220, 200))
ellipse([800, 150, 866, 216], fill=(252, 214, 110))
poly([(744, 252), (820, 186), (878, 238), (910, 278)], fill=(110, 160, 110))

SOFA = (38, 128, 140)
SOFA_DARK = (28, 102, 114)
SOFA_LIGHT = (66, 158, 168)
CUSHION = (52, 146, 156)

# --- sofa: back, arms, base, legs -------------------------------------------
ellipse([120, 838, 700, 900], fill=(0, 0, 0, 60))        # shadow
rrect([150, 330, 680, 620], 46, fill=SOFA)               # backrest
rrect([150, 330, 680, 620], 46, outline=SOFA_DARK, width=sc(6))
rrect([118, 470, 232, 800], 44, fill=SOFA)               # left arm
rrect([598, 470, 712, 800], 44, fill=SOFA)               # right arm
rrect([118, 470, 232, 800], 44, outline=SOFA_DARK, width=sc(6))
rrect([598, 470, 712, 800], 44, outline=SOFA_DARK, width=sc(6))
rect([200, 640, 630, 800], fill=SOFA_DARK)               # base
for x in (176, 626):
    rect([x, 800, x + 28, 856], fill=(96, 62, 38))       # legs
# back cushions, one still plump
rrect([196, 372, 404, 600], 34, fill=CUSHION)
rrect([196, 372, 404, 600], 34, outline=SOFA_DARK, width=sc(5))
rrect([424, 372, 632, 600], 34, fill=CUSHION)
rrect([424, 372, 632, 600], 34, outline=SOFA_DARK, width=sc(5))
for cx in (300, 528):                                    # buttons
    ellipse([cx - 10, 476, cx + 10, 496], fill=SOFA_DARK)

# seat cushions: left one carries a perfect cat-shaped dent
rrect([216, 596, 414, 706], 26, fill=SOFA_LIGHT)
rrect([216, 596, 414, 706], 26, outline=SOFA_DARK, width=sc(5))
rrect([424, 596, 614, 706], 26, fill=SOFA_LIGHT)
rrect([424, 596, 614, 706], 26, outline=SOFA_DARK, width=sc(5))
# the dent: a curled-cat silhouette pressed into the left cushion
ellipse([252, 612, 382, 692], fill=(36, 112, 124))       # curled body hollow
ellipse([330, 600, 392, 652], fill=(36, 112, 124))      # head hollow
poly([(338, 612), (348, 586), (362, 608)], fill=(36, 112, 124))   # ear dent
poly([(364, 606), (380, 584), (388, 610)], fill=(36, 112, 124))   # ear dent
d.arc([sc(262), sc(620), sc(372), sc(696)], 20, 300,
      fill=(24, 90, 100), width=sc(6))                   # tail groove

# claw marks raking diagonally down the right arm, stuffing poking out
for i in range(4):
    x = 630 + i * 18
    line([(x, 548), (x - 26, 652)], (214, 238, 234), 5)
    line([(x + 5, 556), (x - 20, 644)], (20, 84, 94), 2)
for cx, cy, r in [(636, 700, 20), (668, 724, 16), (610, 728, 13)]:
    ellipse([cx - r, cy - r, cx + r, cy + r], fill=(252, 246, 230))

# orange fur tufts on cushions, arm and floor: the smoking gun
FUR = (240, 150, 70)
for cx, cy in [(280, 640), (340, 668), (470, 640), (560, 676), (640, 520),
               (250, 880), (470, 910), (620, 884), (720, 930), (360, 946)]:
    for k in range(7):
        a = k * 0.9
        line([(cx + 8 * math.cos(a), cy + 5 * math.sin(a)),
              (cx + 20 * math.cos(a + 0.4), cy + 11 * math.sin(a + 0.4))],
             (248, 190, 120), 3)

# toppled cushion on the floor, leaning against the sofa leg
ellipse([404, 908, 612, 956], fill=(0, 0, 0, 50))
poly([(392, 806), (560, 764), (600, 892), (428, 936)], fill=(232, 170, 84))
poly([(392, 806), (560, 764), (600, 892), (428, 936)],
     outline=(196, 132, 56))
poly([(414, 818), (548, 784), (580, 884), (444, 920)],
     outline=(248, 204, 130))
for i in range(3):                                       # claw slashes on it
    line([(448 + i * 34, 806), (470 + i * 34, 884)], (255, 240, 214), 7)
ellipse([482, 832, 502, 852], fill=(196, 132, 56))

# a ball of yarn, unravelled towards the suspect
ellipse([128, 884, 212, 968], fill=(206, 76, 96))
for k in range(4):
    d.arc([sc(128 + k * 8), sc(884 + k * 6), sc(212 - k * 8), sc(968 - k * 6)],
          200, 520, fill=(168, 52, 72), width=sc(5))
pts = [(212 + i * 14, 944 + 22 * math.sin(i / 2.2)) for i in range(26)]
line(pts, (206, 76, 96), 6)

# --- the cat: bolt upright, halo-free, innocence at maximum ----------------
CAT = (242, 156, 74)
CAT_DARK = (214, 122, 50)
CREAM = (255, 240, 222)
ellipse([726, 912, 952, 972], fill=(0, 0, 0, 55))        # shadow
# tail curled neatly around the paws, tip flicking with dignity
pts = [(884, 880), (940, 852), (956, 796), (928, 748), (884, 736)]
line(pts, CAT_DARK, 40)
line(pts, CAT, 30)
for x, y in [(946, 824), (944, 782), (916, 750)]:
    line([(x - 16, y), (x + 16, y - 8)], CAT_DARK, 9)   # tail stripes
# body: a prim pear, chest out
ellipse([738, 612, 918, 940], fill=CAT)
ellipse([738, 612, 918, 940], outline=CAT_DARK, width=sc(5))
ellipse([776, 690, 880, 918], fill=CREAM)                # cream chest/belly
for y in (668, 706, 744):                                # tabby stripes
    line([(752, y), (800, y + 12)], CAT_DARK, 10)
    line([(904, y), (856, y + 12)], CAT_DARK, 10)
# front legs straight down, paws together like a choirboy
rrect([786, 800, 824, 934], 18, fill=CAT)
rrect([832, 800, 870, 934], 18, fill=CAT)
ellipse([778, 916, 832, 950], fill=CREAM)
ellipse([824, 916, 878, 950], fill=CREAM)
for x in (796, 814, 842, 860):                           # toe lines
    line([(x, 926), (x, 944)], CAT_DARK, 4)
# head held high
poly([(756, 512), (772, 404), (836, 478)], fill=CAT)     # left ear
poly([(900, 512), (884, 404), (820, 478)], fill=CAT)     # right ear
poly([(774, 492), (784, 438), (818, 482)], fill=(248, 178, 168))
poly([(882, 492), (872, 438), (838, 482)], fill=(248, 178, 168))
ellipse([730, 462, 926, 668], fill=CAT)
ellipse([730, 462, 926, 668], outline=CAT_DARK, width=sc(5))
for x in (796, 828, 860):                                # forehead stripes
    line([(x, 478), (x, 516)], CAT_DARK, 9)
ellipse([768, 566, 888, 652], fill=CREAM)                # muzzle
# huge innocent eyes, gazing up and away from the crime scene
for cx in (788, 868):
    ellipse([cx - 34, 516, cx + 34, 592], fill=(255, 255, 255))
    ellipse([cx - 26, 522, cx + 14, 578], fill=(84, 160, 96))
    ellipse([cx - 15, 528, cx + 3, 572], fill=(30, 30, 34))
    ellipse([cx - 20, 526, cx - 4, 544], fill=(255, 255, 255))
    ellipse([cx + 6, 560, cx + 16, 572], fill=(255, 255, 255))
# raised brows: who, me?
d.arc([sc(752), sc(492), sc(824), sc(544)], 200, 330,
      fill=CAT_DARK, width=sc(7))
d.arc([sc(832), sc(492), sc(904), sc(544)], 210, 340,
      fill=CAT_DARK, width=sc(7))
# tiny nose and a small, blameless mouth
poly([(814, 596), (842, 596), (828, 614)], fill=(226, 110, 120))
d.arc([sc(800), sc(600), sc(830), sc(632)], 20, 150,
      fill=(150, 84, 52), width=sc(6))
d.arc([sc(826), sc(600), sc(856), sc(632)], 30, 160,
      fill=(150, 84, 52), width=sc(6))
ellipse([744, 584, 788, 614], fill=(248, 170, 140, 150))  # cheeks
ellipse([868, 584, 912, 614], fill=(248, 170, 140, 150))
for side in (-1, 1):                                     # whiskers
    for k, dy in enumerate((-14, 0, 14)):
        line([(828 + side * 52, 602 + dy),
              (828 + side * 138, 590 + dy * 2)], (255, 252, 246), 4)
# one stray teal thread of sofa fabric on the paw, unnoticed by its owner
line([(800, 922), (826, 906), (848, 924)], SOFA, 5)
# revised: a second thread caught on the whiskers sells the innocence
line([(700, 618), (726, 606), (744, 622)], SOFA, 4)

img = img.resize((1024, 1024), Image.LANCZOS)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.png")
img.save(out_path, "PNG", optimize=True)
check = Image.open(out_path)
print(f"{check.size[0]}x{check.size[1]} {os.path.getsize(out_path)} bytes -> {out_path}")
assert check.size == (1024, 1024) and os.path.getsize(out_path) <= 1048576
