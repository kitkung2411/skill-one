"""Render Reels/TikTok covers (1080x1920) in several background colours.
Usage: python cover.py <out_dir>   -> cover_<colour>.png + cover_options.jpg
Key content stays inside y 240-1680 so the 3:4 profile-grid crop keeps it."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import gfx as g
from gfx import WHITE, YELLOW, RED, BLUE
from scenes import form, mini_stamp

COLOURS = {
    "blue": dict(top=(30, 80, 170), bot=(8, 20, 60), glow=(60, 90, 120)),
    "green": dict(top=(20, 140, 90), bot=(6, 45, 35), glow=(60, 110, 60)),
    "pink": dict(top=(210, 60, 120), bot=(70, 15, 50), glow=(110, 60, 70)),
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
    h1 = g.label_text("สมัครสินเชื่อบ่อย", 124, fill=YELLOW, stroke=14)
    h2 = g.label_text("กู้ไม่ผ่านจริงไหม?", 116, fill=WHITE, stroke=12)
    tag = g.pill("ถ้าคุณเป็นธนาคาร ให้ใบไหนผ่าน?", bg=RED, fg=WHITE, size=52, pad=40)
    for name, sp in (("h1", h1), ("h2", h2), ("tag", tag)):
        assert sp.width <= 1040, f"{name} too wide: {sp.width}"

    def paste(sp, cx, cy, angle=0, s=1.0):
        if s != 1.0:
            sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
        if angle:
            sp = sp.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(sp, dest=(int(cx - sp.width / 2), int(cy - sp.height / 2)))

    paste(form("A", BLUE, "ยื่นกู้เดือนนี้: 5 ที่"), 320, 1100, 6, 1.05)
    paste(form("B", (240, 140, 60, 255), "จ่ายช้า + รูดเต็ม"), 780, 1130, -6, 1.05)
    for i, (x, y, a) in enumerate(((150, 860, 12), (470, 840, -8), (130, 1330, -14))):
        paste(mini_stamp(f"ยื่นกู้ #{i + 1}"), x, y, a, 1.3)
    paste(g.label_text("VS", 110, fill=YELLOW, stroke=10), 545, 1120)
    paste(g.symbol("?", col=RED, size=150), 970, 820)
    paste(h1, 540, 400)
    paste(h2, 540, 555)
    paste(g.pill("ลองนั่งฝั่งเจ้าหน้าที่ธนาคาร", bg=YELLOW, size=46), 540, 695)
    paste(tag, 540, 1610)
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
