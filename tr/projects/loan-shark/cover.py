"""Render Reels/TikTok covers (1080x1920) in several background colours.
Usage: python cover.py <out_dir>   -> cover_<colour>.png + cover_options.jpg
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED, BLUE
from scenes import loan_card, shadow_man, verdict, tf_buttons

COLOURS = {
    "red": dict(top=(160, 30, 45), bot=(45, 8, 18), glow=(110, 50, 30)),
    "navy": dict(top=(30, 70, 150), bot=(8, 18, 50), glow=(60, 90, 120)),
    "yellow": dict(top=(230, 170, 30), bot=(110, 60, 10), glow=(80, 70, 20)),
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
    h1 = g.label_text("เงินกู้นอกระบบ", 140, fill=YELLOW, stroke=14)
    h2 = g.label_text("อันตรายยังไง?", 124, fill=WHITE, stroke=12)
    tag = g.pill("บางเจ้า ดอกวันละ 20%!", bg=RED, fg=WHITE, size=58, pad=44)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(shadow_man(), 850, 1230, 0, 1.1)
    paste(loan_card(), 770, 870, -8, 0.9)
    paste(g.character("girl", "shock", "up"), 330, 1180, 0, 1.1)
    paste(g.symbol("!", col=RED, size=150), 110, 900)
    paste(tf_buttons(), 540, 1460, 0, 0.75)
    paste(h1, 540, 400)
    paste(h2, 540, 560)
    paste(g.pill("จริงหรือมั่ว? 4 ความเชื่อ", bg=YELLOW, size=46), 540, 700)
    paste(tag, 540, 1620)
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
