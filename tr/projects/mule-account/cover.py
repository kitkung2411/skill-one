"""Render the Reels/TikTok cover (1080x1920). Usage: python cover.py <out.png>
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys

from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED
from scenes import bankbook_locked, handcuffs, gang_shadow


def main(out):
    im = g.bg_dark().convert("RGBA")
    h1 = g.label_text("บัญชีม้า", 160, fill=YELLOW, stroke=14)
    h2 = g.label_text("คืออะไร?", 132, fill=WHITE, stroke=12)
    tag = g.pill("ให้คนอื่นใช้บัญชี จำคุกสูงสุด 3 ปี!", bg=RED, fg=WHITE, size=52, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(bankbook_locked(), 760, 1120, -8, 1.1)
    paste(gang_shadow(), 960, 820, 0, 0.9)
    paste(handcuffs(), 180, 1440, 14, 0.5)
    paste(g.character("girl", "shock", "up"), 300, 1180, 0, 1.15)
    paste(g.symbol("!", col=RED, size=140), 110, 900)
    for x, y, a in ((150, 790, 18), (620, 1480, -12)):
        paste(g.bill(), x, y, a)
    paste(h1, 540, 400)
    paste(h2, 540, 565)
    paste(g.pill("4 ข้อ ต้องรู้ ก่อนโดนคดี", bg=YELLOW, size=46), 540, 700)
    paste(tag, 540, 1620)
    im.convert("RGB").save(out, quality=95)
    print("saved", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
