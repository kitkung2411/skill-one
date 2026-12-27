"""Scenes for virtual bank คืออะไร (4-round versus format)."""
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




# ---------------------------------------------------------------- rooms: earlier style, new furniture
FLOOR_Y = 1180
CHALK = (220, 230, 225, 255)
CHALK_RED = (255, 170, 170, 255)
CHALK_GREEN = (170, 240, 190, 255)
VB = (120, 80, 220, 255)   # virtual bank colour (purple)
TB = (40, 110, 200, 255)   # traditional bank colour (blue)


def base_room(wall, floor, dx=80):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-200, g.W + 300, 160):
            p.line([(x, FLOOR_Y), (x + dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_ring():  # gym-like room with a boxing ring on the floor
    im = base_room((232, 236, 244), (190, 150, 110))

    def draw(p):
        for x in (160, 540, 920):
            p.line([(x, 0), (x, 200)], width=4)
            p.chord(x - 80, 170, x + 80, 280, 180, 360, fill=(250, 240, 200, 255))
        p.poly([(80, 1290), (1000, 1290), (1060, 1500), (20, 1500)], fill=(220, 90, 90, 255), width=7)
        for y, c in ((1000, RED), (1080, WHITE), (1160, (60, 110, 220, 255))):
            p.line([(60, y), (1020, y)], fill=c, width=12)
        for x in (60, 1020):
            p.rect(x - 16, 960, x + 16, 1300, fill=(200, 200, 210, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_q():  # lime study: tall plant right, shelf with phone stand left
    im = base_room((236, 244, 220), (200, 152, 106))

    def draw(p):
        p.rect(80, 520, 420, 540, fill=(150, 100, 70, 255), width=4)
        p.rrect(140, 420, 200, 518, 10, fill=(40, 40, 50, 255), width=4)
        p.rrect(260, 440, 380, 518, 10, fill=(250, 210, 120, 255), width=4)
        p.rrect(900, 1060, 1010, FLOOR_Y, 14, fill=(230, 160, 110, 255), width=5)
        for dx, dy in ((-40, -60), (40, -110), (0, -190), (-30, -260), (30, -320)):
            p.ellipse(955 + dx - 34, 1040 + dy - 60, 955 + dx + 34, 1040 + dy + 60, fill=(80, 165, 95, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_j():  # warm grey living: pouf seats, framed phone art, hanging lamp
    im = base_room((238, 232, 228), (204, 156, 112))

    def draw(p):
        p.line([(540, 0), (540, 200)], width=4)
        p.chord(460, 170, 620, 290, 180, 360, fill=(255, 210, 110, 255))
        p.rect(140, 360, 340, 600, fill=WHITE, width=7)
        p.rrect(200, 390, 280, 570, 14, fill=(120, 80, 220, 255), width=4)
        for x in (220, 860):
            p.ellipse(x - 90, 1060, x + 90, 1180, fill=(240, 160, 120, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_j():  # earlier chalkboard; stack of books bottom left, clock top left
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=YELLOW, width=2)
        p.circle(140, 220, 50, fill=WHITE, width=6)
        p.line([(140, 220), (140, 185)], width=5)
        p.line([(140, 220), (165, 232)], width=5)
        for k, c in enumerate(((240, 150, 150, 255), (150, 200, 240, 255), (250, 220, 120, 255))):
            p.rrect(900, 1280 - k * 36, 1060, 1312 - k * 36, 6, fill=c, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_j, "ring": bg_ring,
       "room_q": bg_room_q, "living_j": bg_living_j}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def fly(img, x, y, t0, dx=0, dy=0, **kw):
    e = El(img, x, y, t0, anim="fly", **kw)
    e.dx, e.dy = dx, dy
    return e


def fade(img, a):
    im = img.copy()
    al = im.getchannel("A").point(lambda v: int(v * a))
    im.putalpha(al)
    return im


def bank_app():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=VB, outline=None)
        p.text(cx, y0 + 62, "virtual bank", 42, fill=WHITE)
        for i, (t, c) in enumerate((("เปิดบัญชี", GREEN), ("โอนเงิน", BLUE), ("กู้เงิน", (255, 140, 50, 255)))):
            p.rrect(x0 + 40, y0 + 160 + i * 130, x1 - 40, y0 + 270 + i * 130, 26, fill=c, outline=None)
            p.text(cx, y0 + 215 + i * 130, t, 46, fill=WHITE)
    return screen


def corner(label, col, w=420):
    def d(p):
        p.rrect(6, 6, w - 6, 104, 30, fill=col, width=6)
        p.text(w / 2, 56, label, 46, fill=WHITE)
    return g.sprite(w, 110, d)


def round_card(n, title):
    def d(p):
        p.rrect(6, 6, 694, 194, 30, fill=BLACK, outline=YELLOW, width=8)
        p.text(350, 70, "ยกที่ %d" % n, 64, fill=YELLOW)
        p.text(350, 150, title, 44, fill=WHITE)
    return g.sprite(700, 200, d)


def bell():
    def d(p):
        p.chord(20, 20, 180, 200, 180, 360, fill=YELLOW)
        p.rect(20, 108, 180, 122, fill=YELLOW, width=5)
        p.circle(100, 130, 14, fill=BLACK, outline=None)
    return g.sprite(200, 160, d)


def payslip():
    def d(p):
        p.rrect(6, 6, 334, 434, 16, fill=WHITE, width=6)
        p.text(170, 60, "สลิปเงินเดือน", 36, fill=NAVY)
        for y in (130, 190, 250, 310):
            p.rrect(40, y, 300, y + 16, 8, fill=(210, 215, 225, 255), outline=None)
        p.text(170, 390, "฿25,000", 44, fill=GREEN)
    return g.sprite(340, 440, d)


def data_icons():
    def d(p):
        for i, (t, c) in enumerate((("มือถือ", (40, 40, 50, 255)), ("การจ่ายเงิน", GREEN), ("เติมน้ำมัน", (255, 140, 50, 255)))):
            y = 20 + i * 120
            p.rrect(10, y, 90, y + 90, 18, fill=c, width=5)
            p.text(230, y + 46, t, 40, fill=BLACK)
    return g.sprite(380, 380, d)


def group_chat():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "กลุ่ม: กู้ง่ายได้ไว", 36, fill=GREY, weight="SemiBold")
        for i, (t, left) in enumerate((("อนุมัติ 2 หมื่น ใน 5 นาที!", True), ("กู้แล้วบิดเลย 555", False), ("ไม่จ่ายก็ไม่เป็นไร", True))):
            y = y0 + 110 + i * 150
            xa, xb = (x0 + 24, x1 - 90) if left else (x0 + 90, x1 - 24)
            p.rrect(xa, y, xb, y + 110, 26, fill=(235, 236, 240, 255) if left else (220, 245, 230, 255), outline=None)
            p.text((xa + xb) / 2, y + 56, t, 32, fill=BLACK)
    return screen


def score(text, col):
    return g.pill(text, bg=col, fg=WHITE, size=60, pad=46)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("เวอร์ชวลแบงก์", frac=0.4)
    bb = bank_building()
    els = [El(g.label_text("ธนาคารไม่มีสาขา?", 110, fill=YELLOW, stroke=10), 540, 330, 0, anim="none", sfx=False)]
    for k, a in enumerate((1.0, 0.7, 0.4, 0.15)):
        els.append(El(fade(bb, a), 540, 700, k * 0.35, (k + 1) * 0.35 if k < 3 else 1.6, anim="none", sfx=False))
    els += [
        fly(g.phone(480, 820, bank_app()), 540, 880, 1.5, dy=900),
        El(g.stamp("คืออะไร?", size=96), 540, 1170, t),
        El(g.symbol("?", col=RED, size=140), 140, 760, t + 0.1, bob=10, sfx=False),
    ]
    return bg("street"), els


def define(c):
    return bg("class"), [
        El(chalk("virtual bank", 120, YELLOW), 540, 470, 0.05),
        El(chalk("= ธนาคารพาณิชย์ ไม่มีสาขา", 66), 540, 620, c.kw("ธนาคารพาณิชย์")),
        El(chalk("ทำทุกอย่างผ่านแอป", 66, CHALK_GREEN), 540, 740, c.kw("ทุกอย่าง")),
        El(chalk("ที่มา: ประกาศแบงก์ชาติ สนส. 6/2567", 30, CHALK, "Medium"), 540, 850, c.kw("แอป"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def players(c):
    return bg("class"), [
        top("แบงก์ชาติอนุมัติ 3 กลุ่ม", t0=0),
        El(chalk("เจ้าแรก: CLICX", 96, YELLOW), 540, 480, c.kw("คลิกซ์")),
        El(chalk("กรุงไทย + AIS + OR", 64), 540, 610, c.kw("กรุงไทย")),
        El(chalk("เปิด 19 มิ.ย. 2569", 70, CHALK_GREEN), 540, 740, c.kw("มิถุนายน")),
        El(chalk("อีก 2 กลุ่มกำลังตามมา", 52, CHALK), 540, 860, c.kw("ปี", n=0, frac=0.9), sfx=False),
        El(chalk("ข้อมูล: The Nation", 28, CHALK, "Medium"), 540, 940, c.kw("ปี", frac=0.9), sfx=False),
        El(ch("officer", "smile", "point", flip=True, scale=0.6), 940, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def ring(c):
    return bg("ring"), [
        fly(corner("ธนาคารปกติ", TB), 260, 560, 0.05, dx=-700),
        fly(corner("virtual bank", VB), 820, 560, 0.25, dx=700),
        El(g.label_text("VS", 140, fill=RED, stroke=12, stroke_fill=WHITE), 540, 560, 0.5),
        El(bell(), 540, 380, c.kw("สี่"), shake=6),
        El(g.pill("4 ยก", bg=YELLOW, size=70), 540, 760, c.kw("ยก")),
        El(ch("girl", "happy", "up", scale=0.6), 300, 1180, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "up", flip=True, scale=0.6), 780, 1180, 0, anim="none", bob=5, sfx=False),
    ]


def r1(c):
    t = c.kw("เวอร์ชวลแบงก์")
    return bg("ring"), [
        fly(round_card(1, "สาขา"), 540, 330, 0.0, dy=-400),
        El(scaled(bank_building(), 0.7), 280, 640, 0.3),
        El(ch("officer", "smile", "wave", scale=0.5), 280, 940, c.kw("พนักงาน"), sfx=False),
        El(g.phone(360, 600, bank_app()), 800, 740, t),
        El(g.xmark(50), 560, 640, c.kw("เลย")),
        El(g.label_text("ไม่มีสาขา", 46, fill=BLACK), 800, 1080, c.kw("เลย"), sfx=False),
    ]


def r1_result(c):
    return bg("ring"), [
        El(round_card(1, "สาขา"), 540, 330, 0, anim="none", sfx=False),
        El(score("แล้วแต่คุณถนัด", (230, 160, 30, 255)), 540, 640, c.kw("ชนะ")),
        El(g.symbol("?", col=RED, size=140), 540, 860, c.kw("ถนัด"), bob=8),
        El(ch("girl", "think", "think", scale=0.6), 300, 1180, 0, anim="none", bob=4, sfx=False),
        El(ch("boy", "think", "think", flip=True, scale=0.6), 780, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def r2(c):
    t1m = c.kw("ล้าน")
    return bg("class"), [
        fly(round_card(2, "เงินปลอดภัยไหม"), 540, 300, 0.0, dy=-400),
        El(score("เสมอ", GREEN), 540, 470, c.kw("เสมอ")),
        El(chalk("อยู่ใต้แบงก์ชาติ เหมือนกัน", 60), 540, 610, c.kw("แบงก์ชาติ")),
        El(chalk("คุ้มครองเงินฝาก", 60), 540, 740, c.kw("คุ้มครอง")),
        El(chalk("สูงสุด ฿1,000,000", 96, YELLOW), 540, 870, t1m),
        El(chalk("ต่อคน ต่อธนาคาร (สคฝ.)", 40, CHALK, "Medium"), 540, 970, c.kw("ธนาคาร", frac=0.9), sfx=False),
        El(ch("officer", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def r3(c):
    t = c.kw("เวอร์ชวลแบงก์")
    return bg("room_q"), [
        fly(round_card(3, "กู้เงิน"), 540, 330, 0.0, dy=-400),
        El(corner("ธนาคารปกติ", TB, 360), 280, 520, 0.3, sfx=False),
        El(payslip(), 280, 800, c.kw("สลิป")),
        El(corner("virtual bank", VB, 360), 720, 520, t, sfx=False),
        El(g.pill("ไม่มีสลิปก็ได้", bg=WHITE, size=46), 720, 700, c.kw("สลิป", n=1)),
        El(ch("girl", "happy", "phone", scale=0.6), 700, 1180, c.kw("ฟรีแลนซ์"), sfx=False),
        El(g.label_text("ฟรีแลนซ์ / อาชีพอิสระ", 40, fill=BLACK), 700, 840, c.kw("ฟรีแลนซ์"), sfx=False),
    ]


def r3_data(c):
    return bg("room_q"), [
        El(corner("virtual bank", VB, 360), 540, 380, 0, anim="none", sfx=False),
        El(data_icons(), 560, 720, c.kw("ข้อมูล")),
        El(g.pill("ใช้ข้อมูลอื่นช่วยประเมิน", bg=YELLOW, size=52), 540, 1000, c.kw("ประเมิน")),
        El(ch("girl", "smile", "phone", scale=0.6), 170, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def r4(c):
    t4 = c.kw("สี่", n=1)
    return bg("class"), [
        fly(round_card(4, "ดอกเบี้ยเงินฝาก"), 540, 300, 0.0, dy=-400),
        El(chalk("ออมทรัพย์ทั่วไป", 52), 300, 480, c.kw("ออมทรัพย์")),
        El(chalk("~0.25%", 90, CHALK), 300, 610, c.kw("ห้า")),
        El(chalk("CLICX (โปร)", 52, YELLOW), 780, 480, c.kw("คลิกซ์")),
        El(chalk("สูงสุด 4%", 90, CHALK_GREEN), 780, 610, t4),
        El(g.stamp("มีเงื่อนไข อ่านก่อน!", size=62), 540, 820, c.kw("เงื่อนไข")),
        El(chalk("ข้อมูล: Thai PBS World", 28, CHALK, "Medium"), 540, 940, c.kw("เงื่อนไข") + 0.3, sfx=False),
        El(ch("grandma", "shock", "down", scale=0.55), 140, 1250, 0, anim="none", bob=3, sfx=False),
    ]


def warn(c):
    return bg("dark"), [
        El(g.label_text("ระวังกระแส \"สายบิด\"", 84, fill=YELLOW, stroke=8), 540, 330, c.kw("ระวัง")),
        El(g.phone(500, 780, group_chat()), 600, 840, c.kw("ชวน", frac=0.2)),
        El(g.pill("AI ปล่อยกู้ผิดพลาด", bg=RED, fg=WHITE, size=46), 540, 480, c.kw("ผิดพลาด")),
        El(g.symbol("!", col=RED, size=150), 140, 760, c.kw("ผิดพลาด") + 0.15, sfx=False),
        El(ch("boy", "shock", "phone", scale=0.55), 150, 1250, 0, anim="none", shake=3, sfx=False),
    ]


def warn_law(c):
    rows = (("ถูกกฎหมาย", "ธนาคารถูกกฎหมาย"), ("สัญญา", "สัญญากู้มีผลเต็มที่"), ("เครดิตบูโร", "ไม่จ่าย ติดเครดิตบูโร"), ("ฟ้อง", "ถูกฟ้องได้"))
    els = [top("กู้แล้ว บิดไม่ได้", col=RED, fg=WHITE, t0=0)]
    for i, (k, txt) in enumerate(rows):
        y = 470 + i * 120
        els.append(El(g.checkmark(36) if i < 2 else g.xmark(36), 200, y, c.kw(k)))
        els.append(El(chalk(txt, 56, YELLOW if i >= 2 else WHITE), 580, y, c.kw(k), sfx=False))
    els += [
        El(chalk("ข้อมูล: Thai PBS World", 28, CHALK, "Medium"), 540, 950, c.kw("ฟ้อง") + 0.3, sfx=False),
        El(ch("police", "angry", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("class"), els


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_j"), [
        top("คุณจะลองไหม?", t0=0),
        El(g.pill("จะลองเปิดบัญชี virtual bank ไหม?", bg=WHITE, size=46), 540, 760, c.kw("เปิดบัญชี")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1130, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1130, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1130, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เปิดแล้ว!", size=42, tail="left"), 300, 920, t_c),
        El(g.bubble("ขอไปสาขาดีกว่า", size=42, tail="right"), 780, 920, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, define, players, ring, r1, r1_result, r2, r3, r3_data, r4, warn, warn_law,
                                  question, follow]}
