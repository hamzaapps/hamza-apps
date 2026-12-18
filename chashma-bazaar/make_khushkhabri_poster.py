#!/usr/bin/env python3
"""Khushkhabri poster for Chashma Bazaar app — 1080x1350, green+gold.
All Urdu font-rendered with Jameel Noori Nastaleeq via PIL+raqm."""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1080, 1350
FONT = "/home/hatch/.fonts/Jameel-Noori-Nastaleeq-Regular.ttf"
OUT = "/home/hatch/workspace/chashma-bazaar-app/khushkhabri-poster.jpg"

GREEN_DARK = (8, 61, 40)
GREEN = (13, 110, 69)
GREEN_LIGHT = (24, 150, 96)
GOLD = (232, 184, 75)
GOLD_LIGHT = (250, 222, 150)
CREAM = (255, 250, 235)
WHITE = (255, 255, 255)

def font(size):
    return ImageFont.truetype(FONT, size)

# --- background: vertical gradient dark green ---
img = Image.new("RGB", (W, H), GREEN_DARK)
px = img.load()
for y in range(H):
    t = y / H
    r = int(GREEN_DARK[0] + (GREEN[0] - GREEN_DARK[0]) * t)
    g = int(GREEN_DARK[1] + (GREEN[1] - GREEN_DARK[1]) * t)
    b = int(GREEN_DARK[2] + (GREEN[2] - GREEN_DARK[2]) * t)
    for x in range(0, W, 4):
        for dx in range(4):
            if x + dx < W:
                px[x + dx, y] = (r, g, b)

d = ImageDraw.Draw(img, "RGBA")

# soft gold glow circles (festive)
for (cx, cy, rad, a) in [(140, 120, 210, 26), (960, 300, 170, 20), (900, 1150, 230, 22), (120, 1080, 150, 18)]:
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(232, 184, 75, a))

# gold border frame
d.rounded_rectangle([26, 26, W - 26, H - 26], radius=42, outline=GOLD, width=5)
d.rounded_rectangle([44, 44, W - 44, H - 44], radius=32, outline=(232, 184, 75, 130), width=2)

# corner dots
for (cx, cy) in [(90, 90), (W - 90, 90), (90, H - 90), (W - 90, H - 90)]:
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=GOLD)

def urdu_center(text, y, size, color, stroke=0, stroke_fill=None):
    f = font(size)
    d.text((W / 2, y), text, font=f, fill=color, anchor="ma",
           direction="rtl", language="ur", stroke_width=stroke,
           stroke_fill=stroke_fill or color)

def divider(y, half=300):
    d.line([(W / 2 - half, y), (W / 2 - 46, y)], fill=GOLD, width=3)
    d.line([(W / 2 + 46, y), (W / 2 + half, y)], fill=GOLD, width=3)
    cx, cy = W / 2, y
    d.polygon([(cx, cy - 13), (cx + 13, cy), (cx, cy + 13), (cx - 13, cy)], fill=GOLD)

# --- phone mockup (right-center area below headline drawn later) ---
def draw_phone(cx, cy, w=250, h=430):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=(20, 24, 28), outline=GOLD, width=4)
    d.rounded_rectangle([x0 + 12, y0 + 12, x1 - 12, y1 - 12], radius=24, fill=(12, 84, 55))
    # notch
    d.rounded_rectangle([cx - 40, y0 + 16, cx + 40, y0 + 30], radius=7, fill=(20, 24, 28))
    # app icon: crescent + bag
    icx, icy, r = cx, cy - 96, 48
    d.ellipse([icx - r, icy - r, icx + r, icy + r], fill=GOLD)
    d.ellipse([icx - r + 26, icy - r - 6, icx + r + 26, icy + r - 6], fill=(12, 84, 55))
    # shopping bag below crescent
    bx0, by0, bx1, by1 = cx - 44, cy - 6, cx + 44, cy + 74
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=10, fill=GOLD_LIGHT)
    d.arc([cx - 26, by0 - 26, cx + 26, by0 + 26], start=180, end=360, fill=GOLD_LIGHT, width=7)
    # listing lines on screen
    for i, lw in enumerate([150, 120, 140]):
        ly = cy + 108 + i * 34
        d.rounded_rectangle([cx - lw / 2, ly, cx + lw / 2, ly + 15], radius=7, fill=(255, 255, 255, 120))
    # home dot
    d.ellipse([cx - 7, y1 - 30, cx + 7, y1 - 16], fill=GOLD)

# --- texts ---
urdu_center("خوشخبری!", 78, 120, GOLD, stroke=2, stroke_fill=(120, 84, 10))
divider(268)
urdu_center("چشمہ بازار‌ ایپ آ گئی ہے", 288, 92, WHITE)
urdu_center("اب چشمہ میں خرید و فروخت ہوگی موبائل سے!", 420, 58, GOLD_LIGHT)

# phone on left, features on right
draw_phone(268, 752)

features = [
    "موبائل، بائیک، جانور، گھر کا سامان",
    "بیچیں اور خریدیں",
    "کاریگر کی معلومات",
    "مستری، پلمبر، الیکٹریشن",
    "روزانہ کے بھاؤ اور اعلانات",
    "نوکریاں اور کرایے کے مکان",
]
# feature card
card = [440, 520, 1010, 1012]
d.rounded_rectangle(card, radius=26, fill=(255, 255, 255, 16), outline=(232, 184, 75, 160), width=2)
y = 552
for i, line in enumerate(features):
    # check mark at right (RTL: text right-aligned inside card)
    cxm, cym = 962, y + 30
    d.ellipse([cxm - 17, cym - 17, cxm + 17, cym + 17], fill=GOLD)
    d.line([(cxm - 8, cym + 1), (cxm - 2, cym + 8), (cxm + 9, cym - 7)], fill=GREEN_DARK, width=4)
    d.text((918, y), line, font=font(46), fill=CREAM, anchor="ra",
           direction="rtl", language="ur")
    y += 76

urdu_center("ابھی ڈاؤن لوڈ کریں!", 1036, 66, GOLD)
divider(1170, half=340)

# footer (English + number, LTR)
f_en = font(34)
d.text((W / 2, 1196), "Made by Hamza Habib Shah", font=f_en, fill=WHITE, anchor="ma")
d.text((W / 2, 1244), "WhatsApp: 03442805977", font=font(36), fill=GOLD_LIGHT, anchor="ma")

img.save(OUT, quality=92)
print("saved", OUT)
