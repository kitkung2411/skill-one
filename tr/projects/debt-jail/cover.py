"""Render the Reels/TikTok cover (1080x1920). Usage: python cover.py <out.png>
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys

from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED, GREEN
from scenes import handcuffs, summons, threat_chat


def teal_bg():
    """Deep teal-to-navy background with a soft warm glow and light rays (differs from the purple bg_dark)."""
    import numpy as np
    top, bot = np.array([18, 92, 110]), np.array([10, 30, 52])
    H, W = g.H, g.W
    t = np.linspace(0, 1, H)[:, None, None]
    arr = np.repeat(top * (1 - t) + bot * t, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - 900) / H) ** 2)
    arr = arr + np.clip(1 - d * 2.4, 0, 1)[..., None] * np.array([70, 90, 60])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    def draw(p):
        import math
        for k in range(12):
            a0 = k * 30
            a1 = a0 + 12
            p.pieslice(540 - 1400, 900 - 1400, 540 + 1400, 900 + 1400, a0, a1, fill=(255, 255, 255, 14))
        for i in range(30):
            p.circle((i * 151) % W, (i * 263) % 1500 + 80, 3 + i % 3, fill=(255, 240, 200, 90), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def main(out):
    im = teal_bg()
    h1 = g.label_text("ไม่มีเงินจ่ายหนี้", 128, fill=YELLOW, stroke=14)
    h2 = g.label_text("ติดคุกไหม?", 140, fill=WHITE, stroke=12)
    tag = g.pill("ไม่ติด! แต่ต้องรู้ 4 ข้อนี้", bg=GREEN, fg=WHITE, size=56, pad=44)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(g.phone(440, 760, threat_chat(["ไม่จ่ายวันนี้", "ติดคุกแน่!"])), 760, 1130, -6)
    paste(handcuffs(), 760, 1460, 10, 0.55)
    paste(g.xmark(60), 760, 1460)
    paste(summons(), 190, 820, 14, 0.45)
    paste(g.character("girl", "worry", "think"), 300, 1200, 0, 1.15)
    paste(g.symbol("?", col=RED, size=150), 110, 1100)
    paste(g.drop(), 440, 900)
    paste(h1, 540, 400)
    paste(h2, 540, 560)
    paste(g.pill("หนี้บัตร / เงินกู้ / ถูกฟ้อง", bg=YELLOW, size=46), 540, 700)
    paste(tag, 540, 1620)
    im.convert("RGB").save(out, quality=95)
    print("saved", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
