"""Render Reels/TikTok covers (1080x1920) in several background colours.
Usage: python cover.py <out_dir>   -> cover_<colour>.png + cover_options.jpg
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED, BLUE, BLACK
from scenes import card, star, bunting

COLOURS = {
    "blue": dict(top=(30, 80, 170), bot=(8, 20, 60), glow=(60, 90, 120)),
    "green": dict(top=(20, 140, 90), bot=(6, 45, 35), glow=(60, 110, 60)),
    "red": dict(top=(200, 40, 50), bot=(70, 10, 20), glow=(90, 50, 30)),
}


def bg(top, bot, glow):
    H, W = g.H, g.W
    t = np.linspace(0, 1, H)[:, None, None]
    arr = np.repeat(np.array(top) * (1 - t) + np.array(bot) * t, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - 900) / H) ** 2)
    arr = arr + np.clip(1 - d * 2.4, 0, 1)[..., None] * np.array(glow)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    def draw(p):
        for k in range(12):
            p.pieslice(540 - 1400, 900 - 1400, 540 + 1400, 900 + 1400, k * 30, k * 30 + 12, fill=(255, 255, 255, 14))
        for i in range(30):
            p.circle((i * 151) % W, (i * 263) % 1500 + 80, 3 + i % 3, fill=(255, 240, 200, 90), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def render(colours):
    im = bg(**colours)
    h1 = g.label_text("JCB / UnionPay / Amex", 90, fill=YELLOW, stroke=12)
    h2 = g.label_text("ต่างกันยังไง?", 120, fill=WHITE, stroke=12)
    tag = g.pill("พกผิดที่ อาจรูดไม่ผ่าน!", bg=WHITE, fg=RED, size=56, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    # mixed flag bunting across the top: Japan / China / USA
    def top_flags(p):
        p.line([(0, 70), (g.W, 100)], width=4)
        for i, x in enumerate(range(20, g.W, 95)):
            yy = 70 + 30 * x / g.W
            tri = [(x, yy), (x + 70, yy + 2), (x + 35, yy + 80)]
            k = i % 3
            if k == 0:
                p.poly(tri, fill=WHITE, width=4)
                p.circle(x + 35, yy + 26, 12, fill=(210, 30, 45, 255), outline=None)
            elif k == 1:
                p.poly(tri, fill=(220, 35, 40, 255), width=4)
                star(p, x + 35, yy + 24, 15, (255, 215, 0, 255))
            else:
                p.poly(tri, fill=(40, 60, 140, 255), width=4)
                star(p, x + 35, yy + 24, 14, WHITE)
    im.alpha_composite(g.canvas(top_flags))

    def japan():
        def d(p):
            p.circle(250, 70, 55, fill=(225, 45, 55, 255), outline=None)
            p.poly([(20, 240), (160, 90), (300, 240)], fill=(110, 140, 190, 255), width=6)
            p.poly([(125, 128), (160, 90), (195, 128), (175, 120), (160, 136), (145, 120)], fill=WHITE, width=4)
            tor = (215, 50, 40, 255)
            p.rect(60, 150, 76, 250, fill=tor, width=4)
            p.rect(244, 150, 260, 250, fill=tor, width=4)
            p.rect(40, 136, 280, 156, fill=tor, width=4)
            p.rect(56, 172, 264, 184, fill=tor, width=3)
        return g.sprite(320, 260, d)

    def china():
        def d(p):
            wall = (190, 150, 110, 255)
            pts = [(0, 250), (0, 180)]
            for x in range(0, 330, 40):
                hh = 180 - (x // 40 % 2) * 18
                pts += [(x, hh), (x + 20, hh)]
            pts += [(320, 180), (320, 250)]
            p.poly(pts, fill=wall, width=5)
            p.rect(110, 110, 210, 182, fill=wall, width=5)
            p.poly([(95, 112), (160, 70), (225, 112)], fill=(170, 60, 40, 255), width=5)
            for cx in (40, 280):
                p.line([(cx, 0), (cx, 30)], width=4)
                p.ellipse(cx - 34, 30, cx + 34, 100, fill=(225, 40, 40, 255), width=5)
                p.rect(cx - 20, 24, cx + 20, 34, fill=YELLOW, width=3)
                p.rect(cx - 20, 96, cx + 20, 106, fill=YELLOW, width=3)
                p.poly([(cx, 48), (cx + 16, 65), (cx, 82), (cx - 16, 65)], fill=YELLOW, outline=None)
        return g.sprite(320, 260, d)

    def usa():
        def d(p):
            sky = (120, 140, 175, 255)
            for x, h in ((10, 110), (60, 170), (110, 130), (160, 200)):
                p.rect(x, 250 - h, x + 44, 250, fill=sky, width=4)
                for wy in range(250 - h + 14, 240, 26):
                    p.rect(x + 9, wy, x + 17, wy + 10, fill=(250, 230, 150, 255), outline=None)
                    p.rect(x + 27, wy, x + 35, wy + 10, fill=(250, 230, 150, 255), outline=None)
            lib = (110, 180, 160, 255)
            p.rect(230, 190, 300, 250, fill=(150, 150, 140, 255), width=5)
            p.poly([(242, 190), (288, 190), (278, 90), (252, 90)], fill=lib, width=5)
            p.circle(265, 75, 18, fill=lib, width=4)
            for dx in (-20, -10, 0, 10, 20):
                p.line([(265, 62), (265 + dx, 44)], fill=lib, width=5)
            p.line([(280, 100), (305, 30)], fill=lib, width=9)
            p.poly([(298, 32), (312, 32), (305, 8)], fill=(250, 200, 60, 255), width=3)
        return g.sprite(320, 260, d)

    rows = ((japan(), "JCB", "ญี่ปุ่น"), (china(), "UnionPay", "จีน"), (usa(), "Amex", "อเมริกา"))
    for i, (land, net, ctry) in enumerate(rows):
        y = 840 + i * 275
        paste(land, 260, y, 0, 0.85)
        paste(card(net), 730, y + 10, -5 if i % 2 == 0 else 5, 0.6)
        paste(g.pill(ctry, bg=YELLOW, fg=BLACK, size=40, pad=24), 730, y - 112)
    paste(h1, 540, 390)
    paste(h2, 540, 560)
    paste(tag, 540, 1640)
    return im.convert("RGB")


def main(out_dir):
    out = Path(out_dir)
    thumbs = []
    for name, cols in COLOURS.items():
        im = render(cols)
        im.save(out / f"cover_{name}.png", quality=95)
        thumbs.append(im.resize((360, 640), Image.LANCZOS))
        print("saved", out / f"cover_{name}.png")
    sheet = Image.new("RGB", (360 * 3 + 40, 640), "white")
    for i, t in enumerate(thumbs):
        sheet.paste(t, (i * 380, 0))
    sheet.save(out / "cover_options.jpg", quality=90)


if __name__ == "__main__":
    main(sys.argv[1])
