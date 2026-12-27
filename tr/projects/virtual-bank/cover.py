"""Render Reels/TikTok covers (1080x1920) in several background colours.
Usage: python cover.py <out_dir>   -> cover_<colour>.png + cover_options.jpg
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED, BLUE
from scenes import bank_app, bank_building, corner, fade, VB, TB

COLOURS = {
    "blue": dict(top=(30, 80, 170), bot=(8, 20, 60), glow=(60, 90, 120)),
    "green": dict(top=(20, 140, 90), bot=(6, 45, 35), glow=(60, 110, 60)),
    "orange": dict(top=(225, 110, 40), bot=(90, 30, 20), glow=(80, 70, 20)),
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
    h1 = g.label_text("virtual bank", 150, fill=YELLOW, stroke=14)
    h2 = g.label_text("คืออะไร?", 132, fill=WHITE, stroke=12)
    tag = g.pill("กู้แล้วบิด ติดบูโร ถูกฟ้องได้!", bg=RED, fg=WHITE, size=54, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(fade(bank_building(), 0.85), 270, 1080, 0, 0.75)
    paste(corner("ธนาคารปกติ", TB, 380), 270, 1320)
    paste(g.phone(400, 700, bank_app()), 800, 1060, -5)
    paste(corner("virtual bank", VB, 380), 800, 1460)
    paste(g.label_text("VS", 120, fill=RED, stroke=10, stroke_fill=WHITE), 540, 1060)
    paste(g.symbol("?", col=RED, size=140), 990, 760)
    paste(h1, 540, 400)
    paste(h2, 540, 560)
    paste(g.pill("ต่างจากธนาคารปกติยังไง? ศึก 4 ยก", bg=YELLOW, size=44), 540, 700)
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
