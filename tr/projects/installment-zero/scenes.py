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




# ---------------------------------------------------------------- rooms: same style as earlier clips, new furniture layout
import numpy as np

FLOOR_Y = 1180


def base_room(wall, floor):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(0, g.W + 200, 180):
            p.line([(x, FLOOR_Y), (x + 120, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def _plant(p, x, base_y, s=1.0):
    p.rrect(x - 50 * s, base_y - 110 * s, x + 50 * s, base_y, 12, fill=(230, 160, 110, 255), width=5)
    for dx, dy in ((-40, -40), (30, -70), (0, -110), (45, -20), (-45, 0)):
        p.circle(x + dx * s, base_y - 150 * s + dy * s, 42 * s, fill=(90, 170, 100, 255), width=5)


def _clock(p, x, y, r=60):
    p.circle(x, y, r, fill=WHITE, width=7)
    p.line([(x, y), (x, y - r * 0.6)], width=6)
    p.line([(x, y), (x + r * 0.45, y + r * 0.15)], width=6)


def bg_room_a():  # window left, tall bookshelf right, rug
    im = base_room((250, 236, 214), (205, 145, 95))

    def draw(p):
        p.rect(90, 400, 360, 650, fill=(170, 215, 240, 255), width=7)
        p.line([(225, 400), (225, 650)], width=6)
        p.line([(90, 525), (360, 525)], width=6)
        p.rect(70, 380, 380, 400, fill=(240, 120, 120, 255), width=5)
        p.rect(840, 500, 1040, FLOOR_Y, fill=(160, 110, 75, 255), width=7)
        cols = [(240, 170, 190, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255)]
        for r, y in enumerate((600, 760, 920, 1080)):
            p.line([(840, y), (1040, y)], width=6)
            for k in range(4):
                p.rrect(858 + k * 44, y - 80 + (k % 2) * 10, 893 + k * 44, y - 4, 6, fill=cols[(k + r) % 4], width=3)
        p.ellipse(260, 1640, 820, 1800, fill=(240, 200, 120, 255), width=6)
        p.ellipse(330, 1670, 750, 1770, fill=(250, 220, 150, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_b():  # pale green study: frames left, desk + lamp right, plant
    im = base_room((228, 240, 222), (196, 150, 105))

    def draw(p):
        for x, y, w, h, c in ((90, 400, 150, 110, (250, 210, 120, 255)), (270, 380, 110, 150, (150, 200, 240, 255)),
                              (110, 560, 120, 90, (240, 160, 180, 255))):
            p.rect(x, y, x + w, y + h, fill=WHITE, width=6)
            p.rect(x + 16, y + 16, x + w - 16, y + h - 16, fill=c, outline=None)
        p.rect(700, 980, 1060, 1010, fill=(150, 100, 70, 255), width=6)
        p.rect(720, 1010, 750, FLOOR_Y, fill=(150, 100, 70, 255), width=5)
        p.rect(1010, 1010, 1040, FLOOR_Y, fill=(150, 100, 70, 255), width=5)
        p.rrect(780, 880, 940, 975, 8, fill=(60, 60, 70, 255), width=5)
        p.rect(760, 972, 960, 984, fill=(90, 90, 100, 255), width=3)
        p.line([(1000, 980), (1000, 860), (960, 820)], width=7)
        p.poly([(920, 780), (1010, 800), (980, 850), (900, 830)], fill=YELLOW, width=5)
        _plant(p, 80, FLOOR_Y, 0.8)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_c():  # office: clock + filing cabinet left, notice board right
    im = base_room((226, 238, 240), (176, 190, 196))

    def draw(p):
        _clock(p, 170, 450)
        p.rect(40, 850, 240, FLOOR_Y, fill=(170, 180, 195, 255), width=7)
        for y in (900, 1010, 1110):
            p.rrect(70, y, 210, y + 80, 8, fill=(190, 200, 212, 255), width=5)
            p.rrect(115, y + 30, 165, y + 46, 6, fill=(120, 130, 145, 255), outline=None)
        p.rect(780, 400, 1030, 640, fill=(200, 150, 100, 255), width=7)
        for x, y, c in ((805, 425, (255, 240, 150, 255)), (905, 440, (180, 230, 255, 255)), (830, 530, (255, 200, 210, 255))):
            p.rect(x, y, x + 80, y + 80, fill=c, width=4)
        _plant(p, 960, FLOOR_Y, 0.8)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_b():  # TV corner right, floor lamp left
    im = base_room((252, 232, 222), (214, 167, 116))

    def draw(p):
        p.line([(110, FLOOR_Y), (110, 640)], width=8)
        p.poly([(40, 640), (180, 640), (150, 540), (70, 540)], fill=(255, 220, 140, 255), width=6)
        p.rrect(760, 560, 1040, 740, 14, fill=(40, 40, 50, 255), width=7)
        p.rrect(780, 580, 1020, 720, 8, fill=(120, 190, 230, 255), outline=None)
        p.rect(780, 1040, 1040, FLOOR_Y, fill=(170, 120, 85, 255), width=6)
        p.rect(760, 1020, 1060, 1044, fill=(150, 100, 70, 255), width=5)
        for x in (300, 520):
            p.rect(x, 380, x + 140, 480, fill=WHITE, width=6)
            p.rect(x + 14, 394, x + 126, 466, fill=(200, 230, 200, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_b():  # same green board as earlier clips; clock + plant moved around it
    im = base_room((238, 230, 216), (190, 140, 95))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        for x, c in ((330, WHITE), (380, YELLOW), (430, (255, 170, 170, 255))):
            p.rrect(x, 1048, x + 36, 1060, 5, fill=c, width=2)
        _plant(p, 990, FLOOR_Y + 60, 0.7)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_b, "room_a": bg_room_a,
       "room_b": bg_room_b, "room_c": bg_room_c, "living_b": bg_living_b}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


# ---------------------------------------------------------------- props
CHALK_RED = (255, 170, 170, 255)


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


def cal_cell(i):
    return 100 + (i % 5) * 150, 225 + (i // 5) * 210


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


def chalk_bars():
    def d(p):
        base = 430
        p.line([(40, base), (700, base)], fill=WHITE, width=6)
        p.rect(130, base - 14, 290, base, fill=GREEN, width=5)
        p.text(210, base - 60, "0%", 60, fill=WHITE)
        p.text(210, base + 45, "ที่โฆษณา", 38, fill=WHITE, weight="SemiBold")
        p.rect(450, 70, 610, base, fill=RED, width=5)
        p.text(370, 110, "35%", 60, fill=CHALK_RED)
        p.text(530, base + 45, "ที่เจอจริง", 38, fill=WHITE, weight="SemiBold")
    return g.sprite(740, 500, d)


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def sofa():
    def d(p):
        p.rrect(8, 8, 892, 200, 40, fill=(110, 150, 200, 255), width=7)
        p.rrect(8, 150, 892, 300, 30, fill=(90, 130, 180, 255), width=7)
        p.rrect(0, 120, 90, 300, 30, fill=(80, 120, 170, 255), width=7)
        p.rrect(810, 120, 900, 300, 30, fill=(80, 120, 170, 255), width=7)
    return g.sprite(900, 300, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("ดีจริง", frac=0.6)
    return bg("street"), [
        top("ผ่อนของ 0%", t0=0),
        El(ch("girl", "happy", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(g.phone(460, 820, shop_screen()), 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("ดีจริงไหม?", size=104), 640, 560, t),
        El(g.symbol("?", col=RED, size=140), 110, 580, t + 0.12, bob=10, sfx=False),
        El(g.heart(), 420, 650, 0.3, bob=10, sfx=False),
    ]


def four_points(c):
    els = [
        El(chalk("ดีครับ ถ้าไม่พลาด", 80), 540, 480, 0.0, sfx=False),
        El(chalk("4 ข้อนี้", 140, YELLOW), 540, 640, c.kw("สี่")),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    t = c.kw("ข้อ")
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 850, t + i * 0.12))
    return bg("class"), els


def s1_ontime(c):
    els = header(1, "0% ต่อเมื่อจ่ายครบ ตรงเวลา")
    els.append(El(calendar(), 540, 720, 0.1, sfx=False))
    t0 = c.kw("ครบ")
    for i in range(10):
        x, y = cal_cell(i)
        els.append(El(g.checkmark(38), 540 - CAL_W / 2 + x, 720 - CAL_H / 2 + y + 20, t0 + i * 0.12, sfx=(i % 3 == 0)))
    els += [
        El(g.pill("ทุกงวด ตรงเวลา", bg=GREEN, fg=WHITE, size=56), 540, 1110, c.kw("ตรงเวลา")),
        El(ch("girl", "smile", "down", scale=0.6), 150, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_a"), els


def s1_rate(c):
    t16 = c.kw("สิบ")
    return bg("class"), [
        top("ตามเงื่อนไขธนาคาร", t0=0),
        El(chalk("ต้องจ่ายเต็มจำนวน", 72), 540, 470, c.kw("ต้อง")),
        El(chalk("ภายในวันครบกำหนด", 72), 540, 580, c.kw("ภายใน"), sfx=False),
        El(chalk("ไม่งั้น ดอกเบี้ยบัตร", 64, CHALK_RED), 540, 730, c.kw("ไม่งั้น")),
        El(chalk("16% ต่อปี", 140, YELLOW), 540, 880, t16),
        El(chalk("ข้อมูล: เงื่อนไขโปรผ่อน 0% ของ KBank / ธ.กรุงเทพ", 30, (220, 230, 225, 255), "Medium"), 540, 1010, t16 + 0.3, sfx=False),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s2_cash(c):
    els = header(2, "ถามราคาเงินสดก่อน")
    els += [
        El(price_tag("ราคาเงินสด", "฿18,000", (190, 240, 200, 255)), 420, 640, c.kw("เงินสด")),
        El(g.pill("ส่วนลดมากกว่า", bg=GREEN, fg=WHITE, size=52), 420, 820, c.kw("ส่วนลด")),
        El(g.bubble("เงินสดเท่าไหร่ครับ?", size=44, tail="left"), 480, 990, c.kw("ถาม")),
        El(ch("boy", "smile", "think", scale=0.65), 340, 1210, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_b"), els


def s2_hidden(c):
    t_diff = c.kw("ต่าง")
    return bg("class"), [
        El(chalk("ราคาเงินสด ฿18,000", 72), 540, 460, 0.0, sfx=False),
        El(chalk("ราคาผ่อน ฿20,000", 72, CHALK_RED), 540, 580, c.kw("แพง")),
        El(arrow(110, col=WHITE), 540, 690, t_diff - 0.15, sfx=False),
        El(chalk("ส่วนต่าง ฿2,000", 100, YELLOW), 540, 820, t_diff),
        El(g.stamp("= ดอกเบี้ยแฝง", size=76), 540, 960, c.kw("ซ่อน")),
        El(chalk("ตัวอย่าง", 30, (220, 230, 225, 255), "Medium"), 900, 390, 0.0, sfx=False),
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
        El(ch("girl", "worry", "phone", scale=0.6), 820, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_c"), els


def s3_emergency(c):
    t = c.kw("เหลือ")
    return bg("dark"), [
        top("เรื่องฉุกเฉิน!", col=RED, fg=WHITE, t0=0),
        El(scaled(credit_card("วงเงินคงเหลือ ฿0"), 0.9), 600, 640, c.kw("ฉุกเฉิน")),
        El(g.stamp("วงเงินไม่พอ", size=90), 660, 920, t),
        El(g.symbol("!", col=RED, size=150), 940, 500, t + 0.15, sfx=False),
        El(ch("girl", "shock", "phone", scale=0.75), 180, 1140, 0, anim="none", shake=3, sfx=False),
    ]


def s4_paylater(c):
    els = header(4, "Pay Later ไม่ใช่ 0% เสมอ")
    els += [
        El(g.phone(500, 820, paylater_screen()), 600, 840, 0.15, sfx=False),
        El(g.stamp("ไม่ใช่ 0% เสมอ", size=70), 620, 1110, c.kw("เสมอ", frac=0.8)),
        El(ch("boy", "worry", "think", scale=0.62), 160, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_b"), els


def s4_bot(c):
    t35 = c.kw("สามสิบห้า")
    return bg("class"), [
        top("แบงก์ชาติพบ (Pay Later บางเจ้า)", t0=0),
        El(scaled(chalk_bars(), 0.85), 540, 640, 0.15, anim="grow"),
        El(chalk("ดอกเบี้ย + ค่าธรรมเนียมแฝง สูงถึง 35%", 50, YELLOW), 540, 930, t35),
        El(chalk("ข้อมูล: ธนาคารแห่งประเทศไทย (ไทยรัฐ)", 30, (220, 230, 225, 255), "Medium"), 540, 1010, t35 + 0.3, sfx=False),
        El(ch("officer", "worry", "point", flip=True, scale=0.62), 920, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def todo(c):
    els = [top("ก่อนกดผ่อน ทำ 3 อย่าง", t0=0)]
    rows = (("อ่าน", "อ่านเงื่อนไขให้จบ"), ("รวมยอด", "รวมยอดผ่อนต่อเดือน ไหวไหม"), ("ตัดบัญชี", "ตั้งตัดบัญชีอัตโนมัติ"))
    for i, (k, txt) in enumerate(rows):
        y = 720 + i * 120
        els.append(El(g.checkmark(44), 70, y, c.kw(k)))
        els.append(El(g.label_text(txt, 50, fill=BLACK), 480, y, c.kw(k), sfx=False))
    els += [
        El(g.pill("จะได้ไม่ลืมจ่าย", bg=YELLOW, size=56), 540, 1110, c.kw("ลืม")),
        El(ch("girl", "happy", "phone", scale=0.6), 150, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_a"), els


def complain(c):
    return bg("room_c"), [
        top("เจอค่าธรรมเนียมที่ไม่ได้บอก?", t0=0),
        El(scaled(g.hotline("1213", "ศูนย์คุ้มครองฯ แบงก์ชาติ", col=BLUE), 0.9), 540, 720, c.kw("หนึ่ง", frac=0.5)),
        El(g.pill("ร้องเรียนแบงก์ชาติ", bg=GREEN, fg=WHITE, size=56), 540, 950, c.kw("ร้องเรียน")),
        El(ch("officer", "smile", "wave", flip=True, scale=0.62), 700, 1250, 0.1, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 400, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_b"), [
        top("คุณผ่อนอยู่กี่อย่าง?", t0=0),
        El(ch("grandma", "smile", "down", scale=0.62), 240, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 460, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 680, 1000, 0, anim="none", bob=3, sfx=False),
        El(sofa(), 460, 1150, 0, anim="none", sfx=False),
        El(g.bubble("มือถือ 1 + ทีวี 1", size=44, tail="left"), 330, 650, t_c),
        El(g.bubble("ไม่ผ่อนเลย!", size=44, tail="right"), 640, 760, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("street"), [
        top("เรื่องเงินใกล้ตัว", t0=c.kw("เงิน")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(g.follow_btn(), 1.5), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, four_points, s1_ontime, s1_rate, s2_cash, s2_hidden, s3_limit, s3_emergency,
                                  s4_paylater, s4_bot, todo, complain, question, follow]}
