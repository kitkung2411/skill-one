"""Scenes for 'ผ่อนของ 0% ดีจริงไหม' with a new set of backgrounds."""
from dataclasses import dataclass
from functools import lru_cache

from PIL import Image

import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE

GREY = (120, 120, 130, 255)
NAVY = (70, 90, 140, 255)


@dataclass
class El:
    img: Image.Image
    x: float
    y: float
    t0: float = 0.0
    t1: float = None
    anim: str = "pop"
    bob: float = 0.0
    shake: float = 0.0
    spin: float = 0.0
    sfx: bool = True


class Ctx:
    def __init__(self, words, dur):
        self.words, self.dur = words, dur

    def kw(self, sub, n=0, frac=0.5, after=0.0):
        hits = [w["t"] for w in self.words if sub in w["w"] and w["t"] >= after]
        return hits[n] if len(hits) > n else self.dur * frac


bg_cache = {}


def bg(name):
    if name not in bg_cache:
        bg_cache[name] = getattr(g, "bg_" + name)().convert("RGB")
    return bg_cache[name]


@lru_cache(maxsize=None)
def ch(kind, expr="smile", pose="down", flip=False, scale=1.0):
    im = g.character(kind, expr, pose, flip)
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    return im


def top(text, col=YELLOW, fg=BLACK, t0=0.0, t1=None, y=300):
    return El(g.pill(text, bg=col, fg=fg), 540, y, t0, t1, sfx=t0 > 0)


def header(n, text, col=YELLOW):
    b, p = g.badge(n), g.pill(text, bg=col)
    x0 = 540 - (b.width + 16 + p.width) / 2
    return [El(b, x0 + b.width / 2, 300, 0.0, sfx=False), El(p, x0 + b.width + 16 + p.width / 2, 300, 0.12, sfx=False)]


# ---------------------------------------------------------------- local props
def bank_screen(title, amount, amount_col=GREEN, button=None, button_col=BLUE, sub=None):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 62, "แอปธนาคาร", 44, fill=WHITE)
        p.text(cx, y0 + 200, title, 44, fill=GREY, weight="SemiBold")
        p.text(cx, y0 + 300, amount, 84, fill=amount_col)
        if sub:
            p.text(cx, y0 + 390, sub, 34, fill=GREY, weight="Medium")
        if button:
            p.rrect(x0 + 40, y1 - 150, x1 - 40, y1 - 60, 40, fill=button_col, outline=None)
            p.text(cx, y1 - 104, button, 44, fill=WHITE)
    return screen


def account_card(title, number, col=WHITE, w=600):
    def d(p):
        p.rrect(6, 6, w - 6, 174, 26, fill=col, width=6)
        p.rrect(30, 40, 130, 140, 18, fill=NAVY, width=4)
        p.text(80, 92, "฿", 56, fill=WHITE)
        p.text(w / 2 + 60, 62, title, 40, fill=GREY, weight="SemiBold")
        p.text(w / 2 + 60, 125, number, 50, fill=BLACK)
    return g.sprite(w, 180, d)


def arrow(length=160, col=YELLOW, horizontal=False):
    w, h = (length, 90) if horizontal else (90, length)

    def d(p):
        if horizontal:
            p.line([(10, 45), (length - 50, 45)], fill=col, width=20)
            p.poly([(length - 60, 10), (length - 6, 45), (length - 60, 80)], fill=col, outline=None)
        else:
            p.line([(45, 10), (45, length - 50)], fill=col, width=20)
            p.poly([(10, length - 60), (45, length - 6), (80, length - 60)], fill=col, outline=None)
    return g.sprite(w, h, d)


def handcuffs():
    steel, dark = (190, 195, 205, 255), (120, 125, 135, 255)

    def d(p):
        for cx, cy in ((120, 250), (400, 150)):
            p.circle(cx, cy, 90, fill=None, outline=BLACK, width=40)
            p.circle(cx, cy, 90, fill=None, outline=steel, width=28)
        p.rrect(175, 225, 245, 285, 14, fill=dark, width=6)
        p.rrect(330, 120, 400, 180, 14, fill=dark, width=6)
        for i, (x, y) in enumerate(((255, 230), (290, 210), (325, 190))):
            p.ellipse(x - 26, y - 16, x + 26, y + 16, fill=None, outline=BLACK, width=12)
            p.ellipse(x - 26, y - 16, x + 26, y + 16, fill=None, outline=steel, width=6)
    return g.sprite(520, 360, d)


def cart():
    def d(p):
        p.line([(20, 40), (70, 40), (110, 200), (300, 200)], width=12)
        p.poly([(80, 70), (330, 70), (300, 170), (105, 170)], fill=(255, 190, 80, 255), width=8)
        p.circle(130, 240, 24, fill=BLACK, outline=None)
        p.circle(280, 240, 24, fill=BLACK, outline=None)
    return g.sprite(350, 280, d)


def bankbook_locked():
    def d(p):
        p.rrect(80, 40, 440, 480, 24, fill=NAVY, width=8)
        p.text(260, 150, "สมุดบัญชี", 56, fill=WHITE)
        p.line([(40, 220), (480, 400)], fill=(150, 155, 165, 255), width=30)
        p.line([(40, 400), (480, 220)], fill=(150, 155, 165, 255), width=30)
        p.rrect(200, 300, 320, 410, 16, fill=YELLOW, width=7)
        p.arc(215, 230, 305, 330, 180, 360, width=14)
        p.circle(260, 350, 12, fill=BLACK, outline=None)
    return g.sprite(520, 520, d)


def bank_building():
    def d(p):
        p.poly([(40, 150), (300, 30), (560, 150)], fill=(220, 225, 235, 255), width=8)
        p.text(300, 115, "ธนาคาร", 48, fill=NAVY)
        p.rect(60, 150, 540, 180, fill=(200, 205, 215, 255), width=6)
        for x in (110, 230, 350, 470):
            p.rect(x - 22, 180, x + 22, 360, fill=WHITE, width=6)
        p.rect(40, 360, 560, 400, fill=(200, 205, 215, 255), width=6)
    return g.sprite(600, 410, d)


def sms(text_lines, link):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "ข้อความ", 40, fill=GREY, weight="SemiBold")
        p.rrect(x0 + 24, y0 + 90, x1 - 24, y0 + 460, 30, fill=(235, 236, 240, 255), outline=None)
        for i, l in enumerate(text_lines):
            p.text(cx, y0 + 150 + i * 62, l, 40, fill=BLACK, weight="SemiBold")
        p.text(cx, y0 + 150 + len(text_lines) * 62 + 10, link, 40, fill=BLUE)
    return screen



def scaled(im, s):
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)


def loan_screen(amount="฿30,000", status="ค้างชำระ"):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=RED, outline=None)
        p.text(cx, y0 + 62, "แอปกู้ด่วน", 44, fill=WHITE)
        p.text(cx, y0 + 200, "ยอดที่ต้องจ่าย", 42, fill=GREY, weight="SemiBold")
        p.text(cx, y0 + 300, amount, 84, fill=BLACK)
        p.rrect(cx - 130, y0 + 380, cx + 130, y0 + 450, 35, fill=(255, 225, 225, 255), outline=None)
        p.text(cx, y0 + 416, status, 40, fill=RED)
        p.rrect(x0 + 40, y1 - 150, x1 - 40, y1 - 60, 40, fill=GREY, outline=None)
        p.text(cx, y1 - 104, "ชำระเลย", 44, fill=WHITE)
    return screen


def id_card():
    def d(p):
        p.rrect(6, 6, 554, 344, 30, fill=(225, 240, 255, 255), width=7)
        p.rrect(40, 90, 200, 290, 16, fill=(200, 210, 225, 255), width=5)
        p.circle(120, 160, 38, fill=SKIN_C, width=4)
        p.chord(60, 200, 180, 320, 180, 360, fill=(120, 130, 150, 255), width=4)
        p.text(380, 55, "บัตรประชาชน", 40, fill=NAVY)
        for y in (130, 190, 250):
            p.rrect(230, y, 510, y + 26, 13, fill=(190, 200, 215, 255), outline=None)
    return g.sprite(560, 350, d)


SKIN_C = (255, 232, 214, 255)


def strike(w=520, col=RED):
    def d(p):
        p.line([(12, 30), (w - 12, 18)], fill=col, width=14)
    return g.sprite(w, 50, d)


def bars():
    def d(p):
        base = 560
        p.line([(40, base), (700, base)], fill=WHITE, width=6)
        p.rect(120, base - 50, 280, base, fill=GREEN, width=5)
        p.text(200, base - 90, "15%", 56, fill=WHITE)
        p.text(200, base + 50, "เพดานกฎหมาย", 36, fill=WHITE, weight="SemiBold")
        p.rect(440, 40, 600, base, fill=RED, width=5)
        for y in (160, 175):
            p.line([(430, y + 8), (610, y - 8)], fill=(47, 93, 80, 255), width=10)
        p.text(520, base + 50, "แอปเถื่อน", 36, fill=WHITE, weight="SemiBold")
    return g.sprite(740, 640, d)


def folder_sprite():
    def folder(p):
        p.rrect(8, 40, 200, 110, 18, fill=(240, 190, 80, 255), width=6)
        p.rrect(8, 80, 592, 432, 24, fill=(250, 205, 95, 255), width=7)
        p.text(300, 260, "หลักฐาน", 70, fill=(130, 90, 30, 255))
    return g.sprite(600, 440, folder)


def social_post():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "โพสต์สาธารณะ", 38, fill=GREY, weight="SemiBold")
        p.circle(x0 + 80, y0 + 140, 40, fill=(200, 210, 225, 255), width=4)
        p.rrect(x0 + 140, y0 + 115, x1 - 60, y0 + 140, 12, fill=(210, 215, 225, 255), outline=None)
        p.rrect(x0 + 140, y0 + 150, x1 - 160, y0 + 170, 10, fill=(225, 228, 235, 255), outline=None)
        p.rrect(x0 + 30, y0 + 210, x1 - 30, y0 + 480, 24, fill=(255, 235, 235, 255), outline=None)
        p.text(cx, y0 + 290, "ประกาศ!", 70, fill=RED)
        p.text(cx, y0 + 390, "คนนี้เบี้ยวหนี้", 50, fill=BLACK)
        p.rrect(cx - 120, y0 + 520, cx + 120, y0 + 580, 30, fill=BLUE, outline=None)
        p.text(cx, y0 + 551, "แชร์ด่วน", 36, fill=WHITE)
    return screen



# ---------------------------------------------------------------- new backgrounds (not used in earlier clips)
import math
import numpy as np

H_LINE = 1180  # floor line, same as the earlier set so characters stand at the same height


def _grad(top_c, bot_c, h, w=g.W):
    return g.vgrad(top_c, bot_c, h, w)


def bg_mall():
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(_grad((238, 232, 250), (226, 220, 245), H_LINE), (0, 0))
    im.paste(_grad((250, 244, 232), (232, 222, 205), g.H - H_LINE), (0, H_LINE))

    def draw(p):
        # ceiling lights
        for x in range(90, g.W, 225):
            p.rrect(x - 60, 120, x + 60, 140, 10, fill=(255, 250, 220, 255), width=4)
        shops = [((255, 120, 120, 255), (255, 235, 235, 255)), ((90, 170, 230, 255), (230, 242, 255, 255)),
                 ((255, 190, 70, 255), (255, 246, 225, 255)), ((110, 200, 150, 255), (230, 250, 238, 255))]
        for i, x in enumerate(range(-60, g.W, 300)):
            awn, glass = shops[i % 4]
            p.rect(x, 380, x + 290, H_LINE, fill=(250, 250, 252, 255), width=5)
            p.rect(x + 20, 420, x + 270, 470, fill=awn, width=4)
            for sx in range(x + 20, x + 270, 50):
                p.poly([(sx, 470), (sx + 50, 470), (sx + 25, 505)], fill=awn, width=3)
            p.rect(x + 30, 560, x + 260, 1090, fill=glass, width=5)
            p.line([(x + 145, 560), (x + 145, 1090)], width=4)
            for bx, by in ((x + 60, 1010), (x + 170, 990)):
                p.rrect(bx, by, bx + 60, 1090, 8, fill=awn, width=4)
        p.line([(0, H_LINE), (g.W, H_LINE)], width=6)
        for r, y in enumerate(range(H_LINE, g.H, 120)):
            for c, x in enumerate(range(-120 + (r % 2) * 120, g.W, 240)):
                p.rect(x, y, x + 120, y + 120, fill=(240, 230, 212, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_night():
    im = _grad((20, 24, 60), (70, 40, 100), g.H)

    def draw(p):
        p.circle(860, 260, 70, fill=(255, 245, 200, 255), outline=None)
        p.circle(890, 240, 62, fill=(30, 32, 72, 255), outline=None)
        for i in range(36):
            p.circle((i * 151) % g.W, (i * 97) % 700 + 60, 2 + i % 3, fill=(255, 255, 255, 120), outline=None)
        xs = [(0, 640), (150, 520), (300, 760), (470, 600), (620, 700), (790, 560), (930, 680)]
        for k, (x, top_y) in enumerate(xs):
            wd = 170
            p.rect(x, top_y, x + wd, H_LINE, fill=(35, 38, 80, 255), width=5)
            for wy in range(top_y + 40, H_LINE - 60, 70):
                for wx in range(x + 22, x + wd - 30, 48):
                    lit = (wx * 7 + wy * 3 + k) % 5 < 2
                    p.rect(wx, wy, wx + 26, wy + 34, fill=(255, 215, 110, 255) if lit else (55, 60, 110, 255), outline=None)
        p.line([(0, H_LINE), (g.W, H_LINE)], width=6)
    im.alpha_composite(g.canvas(draw))
    ground = _grad((45, 45, 70), (25, 25, 40), g.H - H_LINE).convert("RGBA")
    im.paste(ground, (0, H_LINE + 3))

    def road(p):
        for x in range(40, g.W, 240):
            p.rect(x, 1500, x + 120, 1512, fill=(230, 220, 150, 200), outline=None)
    im.alpha_composite(g.canvas(road))
    return im


def bg_cafe():
    im = Image.new("RGBA", (g.W, g.H), (196, 104, 78, 255))

    def draw(p):
        for r, y in enumerate(range(0, H_LINE, 70)):
            p.line([(0, y), (g.W, y)], fill=(160, 80, 60, 255), width=5)
            for x in range(-80 + (r % 2) * 80, g.W, 160):
                p.line([(x, y), (x, y + 70)], fill=(160, 80, 60, 255), width=5)
        for x in (220, 540, 860):
            p.line([(x, 0), (x, 170)], width=5)
            p.chord(x - 70, 140, x + 70, 260, 180, 360, fill=(40, 70, 60, 255))
            p.circle(x, 215, 18, fill=(255, 230, 140, 255), outline=None)
        p.rrect(80, 340, 420, 560, 16, fill=(30, 40, 36, 255), width=7)
        p.text(250, 390, "เมนูวันนี้", 40, fill=WHITE)
        for i, y in enumerate((450, 505)):
            p.rrect(120, y, 380, y + 18, 9, fill=(200, 210, 200, 255), outline=None)
        p.rect(0, 1060, g.W, H_LINE, fill=(150, 100, 65, 255), width=6)
        p.rect(0, 1040, g.W, 1066, fill=(120, 80, 50, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    im.paste(_grad((120, 85, 60), (90, 62, 45), g.H - H_LINE), (0, H_LINE))

    def planks(p):
        p.line([(0, H_LINE), (g.W, H_LINE)], width=6)
        for y in range(H_LINE + 90, g.H, 110):
            p.line([(0, y), (g.W, y)], fill=(75, 52, 38, 255), width=4)
    im.alpha_composite(g.canvas(planks))
    return im


def bg_studio(c1, c2, dot=(255, 255, 255, 70)):
    im = _grad(c1, c2, g.H)

    def draw(p):
        for k in range(-g.H, g.W, 140):
            p.line([(k, 0), (k + g.H, g.H)], fill=(255, 255, 255, 40), width=46)
        for i in range(14):
            x, y = (i * 263) % g.W, (i * 409) % 1100 + 100
            p.circle(x, y, 18 + (i % 3) * 10, fill=dot, outline=None)
        p.rect(0, H_LINE, g.W, g.H, fill=(255, 255, 255, 90), outline=None)
        p.line([(0, H_LINE), (g.W, H_LINE)], width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_bank():
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(_grad((205, 238, 232), (190, 226, 220), H_LINE), (0, 0))
    im.paste(_grad((180, 190, 200), (150, 160, 172), g.H - H_LINE), (0, H_LINE))

    def draw(p):
        p.rrect(380, 120, 700, 230, 18, fill=(30, 40, 50, 255), width=6)
        p.text(540, 177, "คิว A012", 54, fill=(120, 255, 170, 255))
        p.rect(0, 900, g.W, H_LINE, fill=(240, 240, 235, 255), width=6)
        p.rect(0, 880, g.W, 910, fill=(120, 160, 150, 255), width=5)
        for x in range(30, g.W, 270):
            p.rect(x, 420, x + 240, 880, fill=(220, 245, 255, 120), width=5)
            p.line([(x + 40, 470), (x + 110, 400 + 120)], fill=(255, 255, 255, 160), width=8)
        p.line([(0, H_LINE), (g.W, H_LINE)], width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_park():
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(_grad((150, 215, 250), (220, 242, 252), H_LINE), (0, 0))
    im.paste(_grad((150, 205, 110), (120, 180, 90), g.H - H_LINE), (0, H_LINE))

    def draw(p):
        for cx, cy in ((180, 240), (760, 180)):
            for dx, dy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48)):
                p.circle(cx + dx, cy + dy, r, fill=(255, 255, 255, 235), outline=None)
        p.ellipse(-300, 900, 700, 1500, fill=(130, 195, 105, 255), width=6)
        p.ellipse(400, 950, 1400, 1550, fill=(115, 185, 95, 255), width=6)
        for x, s in ((120, 1.0), (960, 1.15), (820, 0.8)):
            p.rect(x - 14 * s, 1000, x + 14 * s, 1190, fill=(130, 85, 55, 255), width=5)
            for dx, dy in ((-50, -30), (40, -50), (0, -100), (0, 10)):
                p.circle(x + dx * s, 980 + dy * s, 70 * s, fill=(80, 165, 95, 255), width=5)
        for x in range(60, g.W, 260):
            p.circle(x, 1560, 10, fill=(255, 230, 90, 255), outline=None)
            p.circle(x + 120, 1720, 9, fill=(255, 150, 180, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {
    "mall": bg_mall, "night": bg_night, "cafe": bg_cafe, "bank": bg_bank, "park": bg_park,
    "s_yellow": lambda: bg_studio((255, 214, 102), (255, 170, 90)),
    "s_mint": lambda: bg_studio((150, 230, 205), (90, 190, 175)),
    "s_pink": lambda: bg_studio((255, 190, 205), (240, 140, 170)),
    "s_blue": lambda: bg_studio((160, 200, 255), (110, 150, 235)),
}


def bg(name):  # overrides the shared bg(): only the new set is used in this clip
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


# ---------------------------------------------------------------- local props
def shop_screen():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=(255, 120, 120, 255), outline=None)
        p.text(cx, y0 + 62, "ร้านมือถือ", 44, fill=WHITE)
        p.rrect(cx - 70, y0 + 150, cx + 70, y0 + 320, 22, fill=(40, 40, 50, 255), outline=None)
        p.rrect(cx - 58, y0 + 162, cx + 58, y0 + 308, 14, fill=(120, 200, 255, 255), outline=None)
        p.text(cx, y0 + 380, "฿30,000", 66, fill=BLACK)
        p.rrect(x0 + 30, y1 - 170, x1 - 30, y1 - 50, 40, fill=GREEN, outline=None)
        p.text(cx, y1 - 128, "ผ่อน 0%", 46, fill=WHITE)
        p.text(cx, y1 - 80, "10 เดือน", 34, fill=WHITE, weight="SemiBold")
    return screen


CAL_W, CAL_H = 800, 560


def calendar():
    def d(p):
        p.rrect(6, 6, CAL_W - 6, CAL_H - 6, 30, fill=WHITE, width=7)
        p.rrect(6, 6, CAL_W - 6, 110, 30, fill=RED, width=7)
        p.rect(10, 70, CAL_W - 10, 110, fill=RED, outline=None)
        p.text(CAL_W / 2, 60, "ตารางผ่อน 10 งวด", 46, fill=WHITE)
        for i in range(10):
            x, y = cal_cell(i)
            p.rrect(x - 66, y - 90, x + 66, y + 90, 18, fill=(245, 245, 248, 255), width=4)
            p.text(x, y - 55, f"งวด {i + 1}", 28, fill=GREY, weight="SemiBold")
    return g.sprite(CAL_W, CAL_H, d)


def cal_cell(i):
    return 100 + (i % 5) * 150, 225 + (i // 5) * 210


def price_tag(label, price, col):
    def d(p):
        p.poly([(10, 110), (90, 10), (430, 10), (430, 210), (90, 210)], fill=col, width=7)
        p.circle(70, 110, 16, fill=WHITE, width=5)
        p.text(260, 70, label, 44, fill=BLACK, weight="SemiBold")
        p.text(260, 150, price, 70, fill=BLACK)
    return g.sprite(440, 220, d)


def credit_card(text="วงเงิน ฿50,000"):
    def d(p):
        p.rrect(6, 6, 594, 374, 36, fill=(60, 70, 160, 255), width=7)
        p.circle(520, 80, 120, fill=(90, 100, 190, 255), outline=None)
        p.rrect(60, 120, 160, 200, 14, fill=(240, 200, 90, 255), width=4)
        p.text(300, 270, "xxxx  xxxx  xxxx  1234", 38, fill=WHITE, weight="SemiBold")
        p.text(300, 330, text, 36, fill=(220, 225, 255, 255), weight="Medium")
    return g.sprite(600, 380, d)


LIM_W = 820


def limit_bar(used=False):
    def d(p):
        if not used:
            p.rrect(6, 6, LIM_W - 6, 114, 57, fill=GREEN, width=7)
        else:
            p.rrect(6, 6, LIM_W * 0.6, 114, 57, fill=RED, width=7)
            p.text(LIM_W * 0.3, 62, "ถูกกัน ฿30,000", 42, fill=WHITE)
    return g.sprite(LIM_W, 120, d)


def paylater_screen():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=(255, 140, 50, 255), outline=None)
        p.text(cx, y0 + 62, "จ่ายทีหลัง", 44, fill=WHITE)
        p.text(cx, y0 + 230, "ผ่อน 0%*", 90, fill=BLACK)
        p.text(cx, y0 + 340, "*มีค่าธรรมเนียมรายเดือน", 30, fill=GREY, weight="Medium")
        p.text(cx, y0 + 385, "*ค่าธรรมเนียมทำรายการ", 30, fill=GREY, weight="Medium")
        p.rrect(x0 + 30, y1 - 150, x1 - 30, y1 - 50, 40, fill=(255, 140, 50, 255), outline=None)
        p.text(cx, y1 - 100, "กดผ่อนเลย", 44, fill=WHITE)
    return screen


def rate_bars():
    def d(p):
        base = 470
        p.rrect(6, 6, 734, 534, 30, fill=WHITE, width=6)
        p.line([(40, base), (700, base)], width=6)
        p.rect(130, base - 14, 290, base, fill=GREEN, width=5)
        p.text(210, base - 60, "0%", 60, fill=BLACK)
        p.text(210, base + 45, "ที่โฆษณา", 38, fill=BLACK, weight="SemiBold")
        p.rect(450, 60, 610, base, fill=RED, width=5)
        p.text(380, 120, "35%", 60, fill=RED)
        p.text(530, base + 45, "ที่เจอจริง", 38, fill=BLACK, weight="SemiBold")
    return g.sprite(740, 540, d)


def picnic():
    def d(p):
        p.poly([(80, 10), (820, 10), (900, 240), (0, 240)], fill=(240, 110, 110, 255), width=7)
        for x in range(150, 820, 120):
            p.line([(x, 14), (x - 40, 236)], fill=(255, 255, 255, 200), width=14)
        p.line([(40, 125), (860, 125)], fill=(255, 255, 255, 200), width=14)
    return g.sprite(900, 250, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("ดีจริง", frac=0.6)
    return bg("mall"), [
        top("ผ่อนของ 0%", t0=0),
        El(ch("girl", "happy", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(g.phone(460, 820, shop_screen()), 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("ดีจริงไหม?", size=104), 640, 560, t),
        El(g.symbol("?", col=RED, size=140), 110, 580, t + 0.12, bob=10, sfx=False),
        El(g.heart(), 420, 650, 0.3, bob=10, sfx=False),
    ]


def four_points(c):
    els = [
        El(g.label_text("ดีครับ ถ้าไม่พลาด", 96, fill=WHITE, stroke=10), 540, 470, 0.0, sfx=False),
        El(g.label_text("4 ข้อนี้", 150, fill=YELLOW, stroke=12), 540, 640, c.kw("สี่")),
        El(ch("boy", "smile", "point", flip=True, scale=0.8), 230, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    t = c.kw("ข้อ")
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 860, t + i * 0.12))
    return bg("s_yellow"), els


def s1_ontime(c):
    els = header(1, "0% ต่อเมื่อจ่ายครบ ตรงเวลา")
    els.append(El(calendar(), 540, 720, 0.1, sfx=False))
    t0 = c.kw("ครบ")
    for i in range(10):
        x, y = cal_cell(i)
        els.append(El(g.checkmark(38), 540 - CAL_W / 2 + x, 720 - CAL_H / 2 + y + 20, t0 + i * 0.12, sfx=(i % 3 == 0)))
    els += [
        El(g.pill("ทุกงวด ตรงเวลา", bg=GREEN, fg=WHITE, size=56), 540, 1110, c.kw("ตรงเวลา")),
        El(ch("girl", "smile", "down", scale=0.6), 150, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("s_mint"), els


def s1_rate(c):
    t16 = c.kw("สิบ")
    return bg("night"), [
        El(g.bubble("ต้องจ่ายเต็มจำนวน\nภายในวันครบกำหนด", size=46, tail="left"), 560, 470, c.kw("เงื่อนไข")),
        El(g.label_text("ไม่งั้น ดอกเบี้ยบัตร", 76, fill=WHITE, stroke=8), 540, 740, c.kw("ไม่งั้น")),
        El(g.label_text("16% ต่อปี", 150, fill=RED, stroke=12, stroke_fill=WHITE), 540, 900, t16),
        El(g.label_text("ตามเงื่อนไขโปรผ่อน 0% ของธนาคาร", 32, fill=(220, 220, 240, 255), weight="Medium"), 540, 1030, t16 + 0.3, sfx=False),
        El(ch("girl", "shock", "up", scale=0.6), 160, 1240, t16, anim="none", shake=3, sfx=False),
    ]


def s2_cash(c):
    els = header(2, "ถามราคาเงินสดก่อน")
    els += [
        El(price_tag("ราคาเงินสด", "฿18,000", (190, 240, 200, 255)), 330, 620, c.kw("เงินสด")),
        El(g.pill("ส่วนลดมากกว่า", bg=GREEN, fg=WHITE, size=52), 330, 800, c.kw("ส่วนลด")),
        El(g.bubble("เงินสดเท่าไหร่ครับ?", size=44, tail="left"), 720, 960, c.kw("ถาม")),
        El(ch("boy", "smile", "think", scale=0.65), 200, 1210, 0, anim="none", bob=4, sfx=False),
        El(ch("officer", "smile", "wave", flip=True, scale=0.65), 880, 1210, 0.1, sfx=False),
    ]
    return bg("mall"), els


def s2_hidden(c):
    t_diff = c.kw("ต่าง")
    return bg("cafe"), [
        El(price_tag("ราคาเงินสด", "฿18,000", (190, 240, 200, 255)), 300, 700, 0.0, sfx=False),
        El(price_tag("ราคาผ่อน", "฿20,000", (255, 210, 210, 255)), 780, 700, c.kw("แพง")),
        El(g.label_text("ส่วนต่าง ฿2,000", 90, fill=WHITE, stroke=9), 540, 900, t_diff),
        El(g.stamp("ดอกเบี้ยแฝง", size=84), 600, 1080, c.kw("ซ่อน")),
        El(g.label_text("ตัวอย่าง", 30, fill=WHITE, weight="Medium"), 540, 820, t_diff, sfx=False),
                El(ch("girl", "worry", "think", scale=0.6), 150, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def s3_limit(c):
    t_used = c.kw("หาย")
    els = header(3, "วงเงินบัตรถูกกันเต็มจำนวน")
    els += [
        El(credit_card(), 540, 620, 0.1, sfx=False),
        El(g.label_text("วงเงินบัตร ฿50,000", 52, fill=BLACK), 540, 880, c.kw("วงเงิน")),
        El(limit_bar(), 540, 980, c.kw("วงเงิน"), sfx=False),
        El(limit_bar(used=True), 540, 980, t_used, anim="wipe"),
        El(g.pill("ตั้งแต่วันแรก!", bg=RED, fg=WHITE, size=52), 540, 1110, c.kw("แรก", frac=0.9)),
        El(ch("girl", "worry", "phone", scale=0.6), 140, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("s_pink"), els


def s3_emergency(c):
    t = c.kw("เหลือ")
    return bg("night"), [
        top("เรื่องฉุกเฉิน!", col=RED, fg=WHITE, t0=0),
        El(scaled(credit_card("วงเงินคงเหลือ ฿0"), 0.9), 600, 640, c.kw("ฉุกเฉิน")),
        El(g.stamp("วงเงินไม่พอ", size=90), 660, 920, t),
        El(g.symbol("!", col=RED, size=150), 940, 500, t + 0.15, sfx=False),
        El(ch("girl", "shock", "phone", scale=0.75), 180, 1140, 0, anim="none", shake=3, sfx=False),
    ]


def s4_paylater(c):
    els = header(4, "Pay Later ไม่ใช่ 0% เสมอ")
    els += [
        El(g.phone(500, 820, paylater_screen()), 650, 860, c.kw("แอป", frac=0.3)),
        El(ch("boy", "think", "think", scale=0.62), 160, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("cafe"), els


def s4_bot(c):
    t35 = c.kw("สามสิบห้า")
    return bg("bank"), [
        top("แบงก์ชาติพบ", t0=0),
        El(rate_bars(), 540, 650, c.kw("แฝง", frac=0.4), anim="grow"),
        El(g.pill("ดอกเบี้ย + ค่าธรรมเนียมแฝง สูงถึง 35%", bg=RED, fg=WHITE, size=46), 540, 1000, t35),
        El(g.label_text("ข้อมูล: ธนาคารแห่งประเทศไทย (ไทยรัฐ)", 30, fill=GREY, weight="Medium"), 540, 1080, t35 + 0.3, sfx=False),
        El(ch("officer", "worry", "point", flip=True, scale=0.62), 900, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def todo(c):
    els = [top("ก่อนกดผ่อน ทำ 3 อย่าง", col=WHITE, t0=0)]
    rows = (("อ่าน", "อ่านเงื่อนไขให้จบ"), ("รวมยอด", "รวมยอดผ่อนต่อเดือน ไหวไหม"), ("ตัดบัญชี", "ตั้งตัดบัญชีอัตโนมัติ"))
    for i, (k, txt) in enumerate(rows):
        y = 520 + i * 200
        els.append(El(g.checkmark(48), 170, y, c.kw(k)))
        els.append(El(g.pill(txt, bg=WHITE, size=54), 590, y, c.kw(k), sfx=False))
    els += [
        El(g.pill("จะได้ไม่ลืมจ่าย", bg=YELLOW, size=56), 540, 1120, c.kw("ลืม")),
        El(ch("girl", "happy", "phone", scale=0.6), 150, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("s_blue"), els


def complain(c):
    return bg("bank"), [
        top("เจอค่าธรรมเนียมที่ไม่ได้บอก?", t0=0),
        El(scaled(g.hotline("1213", "ศูนย์คุ้มครองฯ แบงก์ชาติ", col=BLUE), 0.95), 540, 620, c.kw("หนึ่ง", frac=0.5)),
        El(g.pill("ร้องเรียนแบงก์ชาติ", bg=GREEN, fg=WHITE, size=56), 540, 880, c.kw("ร้องเรียน")),
        El(ch("officer", "smile", "wave", flip=True, scale=0.62), 830, 1250, 0.1, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 250, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("park"), [
        top("คุณผ่อนอยู่กี่อย่าง?", t0=0),
        El(picnic(), 540, 1250, 0, anim="none", sfx=False),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1090, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1090, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1090, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("มือถือ 1 + ทีวี 1", size=44, tail="left"), 320, 640, t_c),
        El(g.bubble("ไม่ผ่อนเลย!", size=44, tail="right"), 780, 760, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("mall"), [
        top("เรื่องเงินใกล้ตัว", t0=c.kw("เงิน")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(g.follow_btn(), 1.5), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, four_points, s1_ontime, s1_rate, s2_cash, s2_hidden, s3_limit, s3_emergency,
                                  s4_paylater, s4_bot, todo, complain, question, follow]}
