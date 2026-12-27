"""Drawing helpers: antialiased sprites (drawn at 2x then downsampled), characters, props, backgrounds."""
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SS = 2  # supersampling factor for sprites
FONT_DIR = Path(__file__).resolve().parent / "fonts"

BLACK = (25, 25, 30, 255)
WHITE = (255, 255, 255, 255)
YELLOW = (255, 205, 60, 255)
RED = (230, 57, 70, 255)
GREEN = (46, 170, 110, 255)
BLUE = (66, 133, 244, 255)
SKIN = (255, 232, 214, 255)
CHEEK = (255, 160, 160, 170)
OUT = 6  # outline width at 1x


@lru_cache(maxsize=None)
def font(size, weight="Bold"):
    return ImageFont.truetype(str(FONT_DIR / f"Kanit-{weight}.ttf"), size, layout_engine=ImageFont.Layout.RAQM)


class Pen:
    """Draw with 1x coordinates on a supersampled canvas."""

    def __init__(self, im, k):
        self.im, self.k, self.d = im, k, ImageDraw.Draw(im)

    def s(self, *v):
        return [x * self.k for x in v]

    def circle(self, cx, cy, r, fill=None, outline=BLACK, width=OUT):
        self.d.ellipse(self.s(cx - r, cy - r, cx + r, cy + r), fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def ellipse(self, x0, y0, x1, y1, fill=None, outline=BLACK, width=OUT):
        self.d.ellipse(self.s(x0, y0, x1, y1), fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def rrect(self, x0, y0, x1, y1, r, fill=None, outline=BLACK, width=OUT):
        self.d.rounded_rectangle(self.s(x0, y0, x1, y1), radius=r * self.k, fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def rect(self, x0, y0, x1, y1, fill=None, outline=BLACK, width=OUT):
        self.d.rectangle(self.s(x0, y0, x1, y1), fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def line(self, pts, fill=BLACK, width=OUT):
        self.d.line([c * self.k for p in pts for c in p], fill=fill, width=int(width * self.k), joint="curve")
        r = width / 2
        for p in (pts[0], pts[-1]):
            self.d.ellipse(self.s(p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=fill)

    def poly(self, pts, fill=None, outline=BLACK, width=OUT):
        self.d.polygon([c * self.k for p in pts for c in p], fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def arc(self, x0, y0, x1, y1, a0, a1, fill=BLACK, width=OUT):
        self.d.arc(self.s(x0, y0, x1, y1), a0, a1, fill=fill, width=int(width * self.k))

    def chord(self, x0, y0, x1, y1, a0, a1, fill=None, outline=BLACK, width=OUT):
        self.d.chord(self.s(x0, y0, x1, y1), a0, a1, fill=fill, outline=outline, width=int(width * self.k) if outline else 0)

    def pieslice(self, x0, y0, x1, y1, a0, a1, fill=None, outline=None, width=0):
        self.d.pieslice(self.s(x0, y0, x1, y1), a0, a1, fill=fill, outline=outline, width=int(width * self.k))

    def text(self, x, y, s, size, fill=BLACK, anchor="mm", weight="Bold", stroke=0, stroke_fill=BLACK):
        self.d.text((x * self.k, y * self.k), s, font=font(int(size * self.k), weight), fill=fill, anchor=anchor,
                    stroke_width=int(stroke * self.k), stroke_fill=stroke_fill)

    def textlen(self, s, size, weight="Bold"):
        return font(size, weight).getlength(s)


def sprite(w, h, fn):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    fn(Pen(im, SS))
    return im.resize((w, h), Image.LANCZOS)


def canvas(fn, size=(W, H)):
    im = Image.new("RGBA", (size[0] * SS, size[1] * SS), (0, 0, 0, 0))
    fn(Pen(im, SS))
    return im.resize(size, Image.LANCZOS)


# ---------------------------------------------------------------- characters
CHAR_W, CHAR_H = 340, 660

STYLES = {
    "girl": dict(shirt=(46, 196, 182, 255), bottom=(40, 60, 120, 255), hair="bob", hair_col=(35, 30, 35, 255), skirt=True),
    "boy": dict(shirt=(123, 92, 214, 255), bottom=(50, 50, 60, 255), hair="spiky", hair_col=(35, 30, 35, 255), skirt=False),
    "police": dict(shirt=(70, 90, 140, 255), bottom=(40, 45, 70, 255), hair="short", hair_col=(35, 30, 35, 255), skirt=False, hat="police"),
    "officer": dict(shirt=(250, 250, 250, 255), bottom=(60, 70, 90, 255), hair="short", hair_col=(60, 45, 40, 255), skirt=False, tie=True, glasses=True),
    "grandma": dict(shirt=(240, 150, 90, 255), bottom=(120, 80, 60, 255), hair="bun", hair_col=(200, 200, 205, 255), skirt=True),
}


def character(kind="girl", expr="smile", pose="down", flip=False):
    st = STYLES[kind]

    def draw(p):
        cx = 170
        hx, hy, hr = cx, 150, 92
        # arms behind torso? draw after torso so they read clearly
        # legs
        p.line([(cx - 28, 430), (cx - 32, 600)], width=9)
        p.line([(cx + 28, 430), (cx + 32, 600)], width=9)
        p.ellipse(cx - 62, 588, cx - 18, 614, fill=BLACK, outline=None)
        p.ellipse(cx + 18, 588, cx + 62, 614, fill=BLACK, outline=None)
        # bottom
        if st["skirt"]:
            p.poly([(cx - 58, 370), (cx + 58, 370), (cx + 74, 445), (cx - 74, 445)], fill=st["bottom"])
        else:
            p.rrect(cx - 58, 365, cx + 58, 440, 10, fill=st["bottom"])
        # torso
        p.rrect(cx - 62, 238, cx + 62, 385, 30, fill=st["shirt"])
        if st.get("tie"):
            p.poly([(cx, 245), (cx - 12, 262), (cx, 330), (cx + 12, 262)], fill=RED, width=3)
        # arms
        sh_l, sh_r = (cx - 58, 262), (cx + 58, 262)
        arms = {
            "down": [(cx - 95, 380), (cx + 95, 380)],
            "wave": [(cx - 95, 380), (cx + 125, 130)],
            "point": [(cx - 95, 380), (cx + 165, 250)],
            "phone": [(cx - 20, 315), (cx + 20, 315)],
            "up": [(cx - 130, 120), (cx + 130, 120)],
            "think": [(cx - 95, 380), (cx + 40, 225)],
            "hip": [(cx - 100, 340), (cx + 100, 340)],
        }[pose]
        for sh, hand in zip((sh_l, sh_r), arms):
            if pose == "hip":
                mid = (hand[0] + (25 if hand[0] < cx else -25) * -1, 300)
                p.line([sh, (hand[0], 300), (sh[0] + (8 if hand[0] < cx else -8), 350)], width=9)
                continue
            p.line([sh, hand], width=9)
            p.circle(hand[0], hand[1], 15, fill=SKIN, width=4)
        if pose == "phone":
            p.rrect(cx - 38, 260, cx + 38, 340, 10, fill=(40, 40, 50, 255), width=4)
            p.rrect(cx - 30, 268, cx + 30, 328, 6, fill=(120, 200, 255, 255), outline=None)
        # hair back
        hc = st["hair_col"]
        if st["hair"] == "bob":
            p.rrect(hx - hr - 14, hy - hr - 6, hx + hr + 14, hy + hr + 20, 70, fill=hc)
        elif st["hair"] == "bun":
            p.circle(hx, hy - hr - 10, 36, fill=hc)
        # head
        p.circle(hx, hy, hr, fill=SKIN)
        # hair front
        if st["hair"] == "bob":
            p.chord(hx - hr - 4, hy - hr - 8, hx + hr + 4, hy + hr * 0.6, 180, 360, fill=hc)
        elif st["hair"] == "spiky":
            pts = [(hx - hr - 6, hy - 10)]
            for i in range(9):
                a = math.pi + math.pi * i / 8
                r = hr + (34 if i % 2 else 6)
                pts.append((hx + r * math.cos(a), hy - 12 + r * math.sin(a)))
            pts.append((hx + hr + 6, hy - 10))
            p.poly(pts, fill=hc, width=5)
        elif st["hair"] in ("short", "bun"):
            p.chord(hx - hr - 2, hy - hr - 6, hx + hr + 2, hy + hr * 0.3, 180, 360, fill=hc)
        if st.get("hat") == "police":
            p.chord(hx - hr - 6, hy - hr - 30, hx + hr + 6, hy + 10, 180, 360, fill=(40, 50, 90, 255))
            p.rrect(hx - hr - 20, hy - 24, hx + hr + 20, hy - 6, 8, fill=(30, 35, 60, 255))
            p.circle(hx, hy - 62, 14, fill=YELLOW, width=3)
        # face
        ey = hy + 18
        if expr in ("happy",):
            p.arc(hx - 50, ey - 12, hx - 22, ey + 12, 200, 340, width=6)
            p.arc(hx + 22, ey - 12, hx + 50, ey + 12, 200, 340, width=6)
        elif expr == "shock":
            p.circle(hx - 36, ey, 13, fill=WHITE, width=5)
            p.circle(hx + 36, ey, 13, fill=WHITE, width=5)
            p.circle(hx - 36, ey, 5, fill=BLACK, outline=None)
            p.circle(hx + 36, ey, 5, fill=BLACK, outline=None)
        else:
            p.circle(hx - 36, ey, 8, fill=BLACK, outline=None)
            p.circle(hx + 36, ey, 8, fill=BLACK, outline=None)
        if expr in ("worry",):
            p.line([(hx - 52, ey - 26), (hx - 22, ey - 18)], width=5)
            p.line([(hx + 52, ey - 26), (hx + 22, ey - 18)], width=5)
        if expr == "angry":
            p.line([(hx - 52, ey - 30), (hx - 20, ey - 16)], width=6)
            p.line([(hx + 52, ey - 30), (hx + 20, ey - 16)], width=6)
        if st.get("glasses"):
            p.circle(hx - 36, ey, 22, width=4)
            p.circle(hx + 36, ey, 22, width=4)
            p.line([(hx - 14, ey), (hx + 14, ey)], width=4)
        p.ellipse(hx - 70, ey + 22, hx - 40, ey + 40, fill=CHEEK, outline=None)
        p.ellipse(hx + 40, ey + 22, hx + 70, ey + 40, fill=CHEEK, outline=None)
        my = hy + 58
        if expr in ("smile", "happy"):
            p.arc(hx - 22, my - 18, hx + 22, my + 10, 20, 160, width=6)
        elif expr == "shock":
            p.ellipse(hx - 12, my - 10, hx + 12, my + 18, fill=(120, 30, 40, 255), width=5)
        elif expr == "angry":
            p.arc(hx - 20, my - 2, hx + 20, my + 22, 200, 340, width=6)
        else:  # worry / neutral
            p.line([(hx - 18, my + 4), (hx - 6, my - 2), (hx + 6, my + 4), (hx + 18, my - 2)], width=5)

    im = sprite(CHAR_W, CHAR_H, draw)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


# ---------------------------------------------------------------- props
def pill(text, bg=YELLOW, fg=BLACK, size=50, pad=34):
    tw = int(font(size).getlength(text))
    w, h = tw + pad * 2 + 12, size + 44

    def draw(p):
        p.rrect(6, 6, w - 6, h - 6, (h - 12) // 2, fill=bg)
        p.text(w / 2, h / 2 + 2, text, size, fill=fg)
    return sprite(w, h, draw)


def badge(n, col=YELLOW):
    def draw(p):
        p.circle(60, 60, 52, fill=col, width=7)
        p.text(60, 63, str(n), 62, fill=BLACK)
    return sprite(120, 120, draw)


def label_text(text, size=70, fill=WHITE, stroke=0, weight="Bold", stroke_fill=BLACK):
    tw = int(font(size, weight).getlength(text)) + 30 + stroke * 2
    h = int(size * 1.6) + stroke * 2

    def draw(p):
        p.text(tw / 2, h / 2, text, size, fill=fill, weight=weight, stroke=stroke, stroke_fill=stroke_fill)
    return sprite(tw, h, draw)


def bubble(text, size=44, bg=WHITE, fg=BLACK, tail="left", maxw=700):
    lines = text.split("\n")
    tw = max(int(font(size).getlength(l)) for l in lines)
    w = min(maxw, tw + 80)
    h = int(len(lines) * size * 1.45 + 60) + 40

    def draw(p):
        p.rrect(6, 6, w - 6, h - 46, 34, fill=bg)
        tx = 90 if tail == "left" else w - 90
        p.poly([(tx - 24, h - 50), (tx + 24, h - 50), (tx + (-30 if tail == "left" else 30), h - 6)], fill=bg)
        p.line([(tx - 20, h - 49), (tx + 20, h - 49)], fill=bg, width=8)
        for i, l in enumerate(lines):
            p.text(w / 2, 6 + 30 + size * 0.75 + i * size * 1.45, l, size, fill=fg)
    return sprite(w, h, draw)


def phone(w, h, content):
    def draw(p):
        p.rrect(6, 6, w - 6, h - 6, 60, fill=(35, 35, 45, 255), width=7)
        p.rrect(26, 26, w - 26, h - 26, 44, fill=WHITE, outline=None)
        p.rrect(w / 2 - 60, 34, w / 2 + 60, 58, 12, fill=(35, 35, 45, 255), outline=None)
        content(p, 26, 70, w - 26, h - 26)
    return sprite(w, h, draw)


def xmark(r=70):
    def draw(p):
        p.circle(r + 8, r + 8, r, fill=RED, width=7)
        d = r * 0.45
        p.line([(r + 8 - d, r + 8 - d), (r + 8 + d, r + 8 + d)], fill=WHITE, width=16)
        p.line([(r + 8 - d, r + 8 + d), (r + 8 + d, r + 8 - d)], fill=WHITE, width=16)
    return sprite(2 * r + 16, 2 * r + 16, draw)


def checkmark(r=50):
    def draw(p):
        p.circle(r + 8, r + 8, r, fill=GREEN, width=6)
        p.line([(r + 8 - r * 0.45, r + 8), (r + 8 - r * 0.1, r + 8 + r * 0.35), (r + 8 + r * 0.5, r + 8 - r * 0.35)], fill=WHITE, width=12)
    return sprite(2 * r + 16, 2 * r + 16, draw)


def stamp(text, col=RED, size=64, angle=-12):
    tw = int(font(size).getlength(text))
    w, h = tw + 70, size + 60

    def draw(p):
        p.rrect(8, 8, w - 8, h - 8, 16, fill=(255, 255, 255, 200), outline=col, width=8)
        p.text(w / 2, h / 2 + 2, text, size, fill=col)
    return sprite(w, h, draw).rotate(angle, expand=True, resample=Image.BICUBIC)


def bill():
    def draw(p):
        p.rrect(6, 6, 174, 94, 10, fill=(120, 200, 120, 255), width=5)
        p.circle(90, 50, 26, fill=(200, 240, 200, 255), width=4)
        p.text(90, 52, "฿", 34, fill=(30, 100, 50, 255))
    return sprite(180, 100, draw)


def magnifier():
    def draw(p):
        p.line([(150, 150), (220, 220)], fill=(120, 80, 50, 255), width=26)
        p.circle(100, 100, 70, fill=(200, 235, 255, 140), width=12)
    return sprite(240, 240, draw)


def trash():
    def draw(p):
        p.rrect(30, 50, 170, 72, 6, fill=(150, 160, 170, 255))
        p.rrect(75, 30, 125, 52, 6, fill=(150, 160, 170, 255))
        p.poly([(42, 72), (158, 72), (145, 220), (55, 220)], fill=(180, 190, 200, 255))
        for x in (75, 100, 125):
            p.line([(x, 95), (x, 195)], width=5)
    return sprite(200, 230, draw)


def gavel():
    def draw(p):
        p.line([(120, 120), (230, 230)], fill=(140, 90, 50, 255), width=24)
        p.d.polygon([c * p.k for c in (40, 90, 110, 20, 170, 80, 100, 150)], fill=(160, 100, 55, 255), outline=BLACK, width=6 * p.k)
        p.rrect(140, 230, 300, 262, 10, fill=(120, 80, 45, 255))
    return sprite(310, 280, draw)


def heart(col=(240, 90, 120, 255), s=90):
    def draw(p):
        r = s * 0.28
        p.circle(s * 0.32, s * 0.36, r, fill=col, outline=None)
        p.circle(s * 0.68, s * 0.36, r, fill=col, outline=None)
        p.poly([(s * 0.06, s * 0.45), (s * 0.94, s * 0.45), (s * 0.5, s * 0.92)], fill=col, outline=None)
    return sprite(s, s, draw)


def drop():
    def draw(p):
        p.poly([(30, 4), (52, 46), (8, 46)], fill=(120, 190, 255, 255), outline=None)
        p.circle(30, 52, 22, fill=(120, 190, 255, 255), outline=None)
    return sprite(60, 80, draw)


def symbol(ch, col=BLACK, size=110):
    return label_text(ch, size=size, fill=col, stroke=8, stroke_fill=WHITE)


def hotline(num, label, col=RED):
    w, h = 760, 330

    def draw(p):
        p.rrect(8, 8, w - 8, h - 8, 50, fill=col, width=8)
        # handset icon
        p.circle(130, 165, 80, fill=WHITE, width=6)
        p.d.arc([c * p.k for c in (85, 115, 175, 215)], 100, 260, fill=col, width=26 * p.k)
        p.text(450, 135, num, 150, fill=WHITE, stroke=6)
        p.text(450, 255, label, 44, fill=WHITE, weight="SemiBold")
    return sprite(w, h, draw)


def follow_btn():
    return pill("+ กดติดตาม", bg=RED, fg=WHITE, size=56, pad=46)


# ---------------------------------------------------------------- backgrounds
def vgrad(top, bottom, h, w=W):
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :3] * (1 - t) + np.array(bottom)[None, None, :3] * t)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def bg_street():
    im = Image.new("RGBA", (W, H))
    im.paste(vgrad((170, 220, 245), (230, 245, 250), 1120), (0, 0))
    im.paste(vgrad((222, 222, 225), (205, 205, 210), H - 1120), (0, 1120))

    def draw(p):
        for cx, cy in ((200, 260), (820, 200)):
            for dx, dy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48)):
                p.circle(cx + dx, cy + dy, r, fill=(255, 255, 255, 235), outline=None)
        cols = [(250, 240, 225, 255), (235, 225, 240, 255), (225, 240, 235, 255), (250, 235, 225, 255)]
        for i, x in enumerate(range(-40, W, 280)):
            top = 640 + (i % 2) * 60
            p.rect(x, top, x + 270, 1125, fill=cols[i % 4], width=5)
            p.rect(x - 10, top - 26, x + 280, top, fill=(110, 120, 140, 255), width=5)
            for wy in range(top + 50, 1000, 150):
                for wx in (x + 40, x + 150):
                    p.rect(wx, wy, wx + 80, wy + 90, fill=(170, 215, 240, 255), width=4)
            p.rect(x + 95, 1010, x + 175, 1125, fill=(150, 100, 70, 255), width=4)
        p.line([(0, 1125), (W, 1125)], width=6)
        for x in range(40, W, 240):
            p.rect(x, 1500, x + 120, 1514, fill=(255, 255, 255, 255), outline=None)
        for x in (110, 970):
            p.circle(x, 1050, 55, fill=(110, 190, 110, 255), width=5)
            p.line([(x, 1100), (x, 1125)], fill=(120, 80, 50, 255), width=12)
    im.alpha_composite(canvas(draw))
    return im


def bg_room(wall=(250, 236, 214), floor=(205, 145, 95)):
    im = Image.new("RGBA", (W, H))
    im.paste(vgrad(wall, tuple(int(c * 0.95) for c in wall), 1180), (0, 0))
    im.paste(vgrad(floor, tuple(int(c * 0.85) for c in floor), H - 1180), (0, 1180))

    def draw(p):
        p.rect(700, 360, 960, 600, fill=(170, 215, 240, 255), width=7)
        p.line([(830, 360), (830, 600)], width=6)
        p.line([(700, 480), (960, 480)], width=6)
        p.rect(110, 470, 420, 488, fill=(150, 100, 70, 255), width=4)
        for i, c in enumerate([(240, 170, 190, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255)]):
            p.rrect(130 + i * 72, 400, 185 + i * 72, 470, 8, fill=c, width=4)
        p.line([(0, 1180), (W, 1180)], width=6)
        for x in range(0, W, 180):
            p.line([(x, 1180), (x - 120, H)], fill=(170, 115, 75, 255), width=4)
    im.alpha_composite(canvas(draw))
    return im


def bg_class():
    im = bg_room(wall=(238, 230, 216), floor=(190, 140, 95))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
    im.alpha_composite(canvas(draw))
    return im


def bg_dark():
    im = vgrad((28, 30, 58), (12, 12, 25), H)
    arr = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - 820) / H) ** 2)
    glow = np.clip(1 - d * 2.2, 0, 1)[..., None] * np.array([90, 60, 120, 0])
    arr = np.clip(arr + glow, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA")

    def draw(p):
        for i in range(40):
            x = (i * 137) % W
            y = (i * 263) % 1100
            p.circle(x, y, 3 + i % 3, fill=(255, 255, 255, 90), outline=None)
    im.alpha_composite(canvas(draw))
    return im


def bg_office():
    return bg_room(wall=(226, 238, 240), floor=(176, 190, 196))


def bg_living():
    im = bg_room(wall=(252, 232, 222), floor=(214, 167, 116))

    def draw(p):
        p.rrect(860, 960, 980, 1180, 12, fill=(200, 120, 80, 255), width=5)
        for dx, dy in ((-40, -40), (30, -70), (0, -110), (50, -20), (-50, 0)):
            p.circle(920 + dx, 900 + dy, 45, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(canvas(draw))
    return im


# chibi characters (user choice, Dec 2026) replace the old stick figures
try:
    import chibi as _chibi
    character = _chibi.character
except ImportError:  # pragma: no cover
    pass
