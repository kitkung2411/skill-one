"""Render the Reels/TikTok cover (1080x1920) with the same characters and fonts as the video.

Usage: python cover.py <out.png>
Key content stays inside the centre 1080x1440 band (y 240-1680) so the 3:4 profile-grid crop keeps it.
"""
import sys

from PIL import Image

import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE


def main(out):
    im = g.bg_dark().convert("RGBA")

    # headline
    h1 = g.label_text("แอปกู้เงินเถื่อน", 148, fill=YELLOW, stroke=14)
    h2 = g.label_text("ดูยังไง?", 132, fill=WHITE, stroke=12)
    tag = g.pill("กู้ 3 หมื่น ได้จริง 1.8 หมื่น!", bg=RED, fg=WHITE, size=56, pad=40)

    def paste(sp, cx, cy, angle=0):
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    # phone
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 120, 24, fill=GREEN, outline=None)
        p.text(cx, y0 + 66, "อนุมัติแล้ว!", 52, fill=WHITE)
        p.text(cx, y0 + 210, "ยอดอนุมัติ", 40, fill=(110, 110, 120, 255), weight="Medium")
        p.text(cx, y0 + 300, "฿30,000", 80, fill=BLACK)
        p.line([(x0 + 50, y0 + 318), (x1 - 50, y0 + 282)], fill=RED, width=14)
        p.rrect(x0 + 24, y0 + 400, x1 - 24, y0 + 500, 40, fill=RED, outline=None)
        p.text(cx, y0 + 452, "ได้จริง ฿18,000", 42, fill=WHITE)
        p.rrect(x0 + 40, y1 - 130, x1 - 40, y1 - 50, 40, fill=BLUE, outline=None)
        p.text(cx, y1 - 90, "รับเงินเลย", 42, fill=WHITE)
    ph = g.phone(440, 800, screen)

    # floating props behind
    for x, y, a in ((150, 780, 18), (930, 720, -22), (880, 1420, 12), (190, 1500, -15)):
        paste(g.bill(), x, y, a)
    paste(g.symbol("!", col=RED, size=150), 120, 1060)
    paste(g.symbol("!", col=RED, size=120), 980, 1000)

    paste(ph, 720, 1110, -6)
    girl = g.character("girl", "shock", "up")
    girl = girl.resize((int(girl.width * 1.15), int(girl.height * 1.15)), Image.LANCZOS)
    paste(girl, 330, 1230)
    paste(g.drop(), 450, 900)

    # text on top
    paste(h1, 540, 400)
    paste(h2, 540, 560)
    paste(tag, 540, 1590)
    # small "5 สัญญาณ" strip just under the headline
    strip = g.pill("5 สัญญาณ ต้องเช็กก่อนกู้", bg=YELLOW, size=46)
    paste(strip, 540, 690)

    im.convert("RGB").save(out, quality=95)
    print("saved", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
