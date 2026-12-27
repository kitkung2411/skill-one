"""Render the Reels/TikTok cover (1080x1920). Usage: python cover.py <out.png>
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys

from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED
from scenes import credit_card, shop_screen


def main(out):
    im = g.bg_dark().convert("RGBA")
    h1 = g.label_text("ผ่อนของ 0%", 150, fill=YELLOW, stroke=14)
    h2 = g.label_text("ดีจริงไหม?", 132, fill=WHITE, stroke=12)
    tag = g.pill("บางเจ้า ดอก+ค่าแฝงถึง 35%!", bg=RED, fg=WHITE, size=54, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0):
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(g.phone(440, 800, shop_screen()), 740, 1150, -6)
    card = credit_card()
    paste(card.resize((int(card.width * 0.6), int(card.height * 0.6)), Image.LANCZOS), 860, 1500, 10)
    girl = g.character("girl", "worry", "think")
    paste(girl.resize((int(girl.width * 1.15), int(girl.height * 1.15)), Image.LANCZOS), 320, 1220)
    paste(g.symbol("?", col=RED, size=150), 110, 1100)
    paste(g.drop(), 440, 900)
    paste(h1, 540, 400)
    paste(h2, 540, 560)
    paste(g.pill("4 ข้อ ต้องรู้ก่อนกดผ่อน", bg=YELLOW, size=46), 540, 700)
    paste(tag, 540, 1630)
    im.convert("RGB").save(out, quality=95)
    print("saved", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
