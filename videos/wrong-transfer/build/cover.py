"""Render the Reels/TikTok cover (1080x1920) with the same characters and fonts as the video.

Usage: python cover.py <out.png>
Key content stays inside the centre 1080x1440 band (y 240-1680) so the 3:4 profile-grid crop keeps it.
"""
import sys

from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED
from scenes import bank_screen, handcuffs


def main(out):
    im = g.bg_dark().convert("RGBA")

    # headline
    h1 = g.label_text("เงินโอนผิด!", 148, fill=YELLOW, stroke=14)
    h2 = g.label_text("โอนคืนเองได้ไหม?", 120, fill=WHITE, stroke=12)
    tag = g.pill("โอนคืนเอง อาจกลายเป็นผู้ต้องหา!", bg=RED, fg=WHITE, size=56, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0):
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    ph = g.phone(440, 800, bank_screen("เงินเข้าบัญชี", "+฿50,000", sub="จาก: ไม่รู้จัก",
                                       button="โอนคืน?", button_col=RED))

    # floating props behind
    for x, y, a in ((150, 800, 18), (930, 740, -22), (900, 1430, 12)):
        paste(g.bill(), x, y, a)
    paste(g.symbol("!", col=RED, size=150), 110, 1060)
    paste(g.symbol("!", col=RED, size=120), 990, 1010)

    paste(ph, 730, 1150, -6)
    cuffs = handcuffs()
    cuffs = cuffs.resize((int(cuffs.width * 0.5), int(cuffs.height * 0.5)), Image.LANCZOS)
    paste(cuffs, 140, 1400, 14)
    girl = g.character("girl", "shock", "up")
    girl = girl.resize((int(girl.width * 1.15), int(girl.height * 1.15)), Image.LANCZOS)
    paste(girl, 320, 1200)
    paste(g.drop(), 440, 880)

    # text on top
    paste(h1, 540, 400)
    paste(h2, 540, 555)
    paste(g.pill("4 ข้อ ต้องทำทันที", bg=YELLOW, size=46), 540, 690)
    paste(tag, 540, 1600)

    im.convert("RGB").save(out, quality=95)
    print("saved", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
