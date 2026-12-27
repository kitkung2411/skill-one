"""Scenes for บัญชีม้าคืออะไร: knowledge on the chalkboard, rooms with new furniture."""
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


def base_room(wall, floor):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-200, g.W, 180):
            p.line([(x, FLOOR_Y), (x + 160, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_d():  # warm yellow: round mirror + dresser left, coat rack right
    im = base_room((252, 238, 200), (200, 140, 90))

    def draw(p):
        p.circle(200, 520, 110, fill=(200, 230, 245, 255), width=8)
        p.line([(150, 470), (210, 430)], fill=WHITE, width=10)
        p.rect(60, 900, 340, FLOOR_Y, fill=(180, 120, 80, 255), width=7)
        for y in (950, 1060):
            p.rrect(85, y, 315, y + 85, 10, fill=(200, 140, 95, 255), width=5)
            p.circle(200, y + 42, 10, fill=YELLOW, width=3)
        p.rrect(110, 820, 170, 900, 10, fill=(150, 200, 240, 255), width=4)
        p.line([(980, 420), (980, FLOOR_Y)], fill=(120, 80, 50, 255), width=12)
        p.line([(930, FLOOR_Y), (1030, FLOOR_Y)], fill=(120, 80, 50, 255), width=12)
        for dx in (-50, 50):
            p.line([(980, 450), (980 + dx, 500)], fill=(120, 80, 50, 255), width=8)
        p.rrect(1000, 490, 1070, 680, 20, fill=(240, 120, 120, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_e():  # lilac: floating shelf with plants centre-top, armchair left
    im = base_room((236, 228, 248), (190, 150, 120))

    def draw(p):
        p.rect(330, 400, 750, 418, fill=(150, 110, 80, 255), width=4)
        for x, c in ((380, (90, 170, 100, 255)), (540, (110, 190, 120, 255)), (690, (80, 160, 95, 255))):
            p.rrect(x - 30, 340, x + 30, 400, 8, fill=(240, 170, 120, 255), width=4)
            p.circle(x, 315, 36, fill=c, width=4)
        p.rrect(20, 960, 300, 1110, 40, fill=(250, 170, 90, 255), width=7)
        p.rrect(40, 1060, 280, FLOOR_Y - 20, 24, fill=(235, 150, 75, 255), width=7)
        p.rrect(0, 1020, 60, FLOOR_Y - 20, 20, fill=(225, 140, 70, 255), width=6)
        p.rrect(260, 1020, 320, FLOOR_Y - 20, 20, fill=(225, 140, 70, 255), width=6)
        p.rect(880, 500, 1040, 700, fill=WHITE, width=6)
        p.rect(896, 516, 1024, 684, fill=(255, 210, 160, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_office_d():  # blue-grey office: wall map left, water cooler right
    im = base_room((222, 232, 242), (170, 182, 196))

    def draw(p):
        p.rect(60, 380, 380, 600, fill=(200, 230, 210, 255), width=7)
        for x, y, r in ((150, 470, 40), (260, 520, 50), (310, 440, 30)):
            p.circle(x, y, r, fill=(150, 200, 150, 255), outline=None)
        p.circle(260, 500, 12, fill=RED, width=3)
        p.rrect(930, 760, 1040, 900, 30, fill=(170, 215, 250, 200), width=6)
        p.rect(920, 900, 1050, FLOOR_Y, fill=(240, 240, 245, 255), width=7)
        p.rrect(950, 950, 990, 980, 6, fill=BLUE, width=3)
        p.rrect(1000, 950, 1040, 980, 6, fill=RED, width=3)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_c():  # peach: big curtained window centre, low sideboard
    im = base_room((252, 226, 210), (210, 160, 110))

    def draw(p):
        p.rect(300, 330, 780, 700, fill=(170, 215, 240, 255), width=8)
        p.line([(540, 330), (540, 700)], width=6)
        p.poly([(270, 310), (370, 310), (330, 720), (250, 720)], fill=(240, 130, 120, 255), width=5)
        p.poly([(710, 310), (810, 310), (830, 720), (750, 720)], fill=(240, 130, 120, 255), width=5)
        p.rect(240, 300, 840, 318, fill=(150, 100, 70, 255), width=4)
        p.circle(1000, 450, 50, fill=WHITE, width=6)
        p.line([(1000, 450), (1000, 415)], width=5)
        p.line([(1000, 450), (1025, 460)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_c():  # earlier chalkboard; globe + bin on the floor
    im = base_room((236, 232, 220), (186, 138, 96))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(340, 1046, 380, 1060, 5, fill=WHITE, width=2)
        p.rrect(400, 1046, 440, 1060, 5, fill=YELLOW, width=2)
        p.line([(990, 1200), (990, 1260)], width=8)
        p.circle(990, 1140, 60, fill=(120, 190, 240, 255), width=6)
        p.circle(970, 1120, 22, fill=(110, 190, 120, 255), outline=None)
        p.rect(940, 1260, 1040, 1272, fill=(120, 80, 50, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_c, "room_d": bg_room_d,
       "room_e": bg_room_e, "office_d": bg_office_d, "living_c": bg_living_c}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def chalk_pill(text, size=50, col=WHITE):
    tw = int(g.font(size).getlength(text))
    w, h = tw + 80, size + 44

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, (h - 12) // 2, fill=None, outline=col, width=5)
        p.text(w / 2, h / 2 + 2, text, size, fill=col)
    return g.sprite(w, h, d)


def gang_shadow():
    def d(p):
        p.circle(100, 80, 60, fill=(20, 25, 35, 255), outline=None)
        p.rrect(30, 140, 170, 300, 40, fill=(20, 25, 35, 255), outline=None)
        p.text(100, 80, "?", 70, fill=WHITE)
    return g.sprite(200, 310, d)


def chat_ad():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "แชต: ไม่รู้จัก", 38, fill=GREY, weight="SemiBold")
        p.rrect(x0 + 24, y0 + 90, x1 - 24, y0 + 360, 30, fill=(235, 236, 240, 255), outline=None)
        for i, l in enumerate(("รับเช่าบัญชี", "เดือนละ ฿3,000", "ไม่ต้องทำอะไรเลย")):
            p.text(cx, y0 + 150 + i * 70, l, 44, fill=BLACK if i != 1 else GREEN)
    return screen


def job_ad():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=BLUE, outline=None)
        p.text(cx, y0 + 57, "รับสมัครงานด่วน", 40, fill=WHITE)
        p.text(cx, y0 + 180, "แอดมินออนไลน์", 48, fill=BLACK)
        p.text(cx, y0 + 260, "เงินเดือน ฿25,000", 42, fill=GREEN)
        p.rrect(x0 + 30, y0 + 330, x1 - 30, y0 + 460, 24, fill=(255, 235, 235, 255), outline=None)
        p.text(cx, y0 + 375, "เปิดบัญชีให้ก่อน", 40, fill=RED)
        p.text(cx, y0 + 425, "3 ธนาคาร", 40, fill=RED)
    return screen


def way_card(n, title, sub, col):
    def d(p):
        p.rrect(6, 6, 294, 334, 30, fill=WHITE, width=7)
        p.circle(150, 80, 50, fill=col, width=6)
        p.text(150, 84, str(n), 56, fill=WHITE)
        p.text(150, 190, title, 46, fill=BLACK)
        p.text(150, 260, sub, 32, fill=GREY, weight="SemiBold")
    return g.sprite(300, 340, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("อะไร", frac=0.6)
    return bg("street"), [
        top("รู้ทันโจร", t0=0),
        El(ch("girl", "worry", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(g.phone(460, 820, chat_ad()), 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("บัญชีม้า?", size=96), 300, 520, t * 0.5),
        El(g.symbol("?", col=RED, size=140), 990, 1180, t, bob=10, sfx=False),
    ]


def four_points(c):
    els = [
        El(chalk("บัญชีม้า คืออะไร", 96, YELLOW), 540, 500, 0.0, sfx=False),
        El(chalk("4 ข้อ ต้องรู้", 72), 540, 650, c.kw("สี่")),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 850, c.kw("ข้อ") + i * 0.12))
    return bg("class"), els


def s1_what(c):
    els = header(1, "บัญชีชื่อเรา แต่คนอื่นใช้")
    els += [
        El(account_card("ชื่อบัญชี: เรา", "xxx-x-x2468"), 540, 600, c.kw("ชื่อ")),
        El(gang_shadow(), 760, 900, c.kw("คนอื่น")),
        El(arrow(160, col=RED, horizontal=True), 560, 900, c.kw("ใช้") - 0.1, sfx=False),
        El(ch("girl", "shock", "down", scale=0.65), 300, 1210, 0, anim="none", bob=3, sfx=False),
    ]
    return bg("room_d"), els


def s1_flow(c):
    nodes = (("เหยื่อ", "เหยื่อถูกโกง", CHALK_RED), ("รับ", "บัญชีม้า (ชื่อเรา)", YELLOW),
             ("โอน", "บัญชีม้าอื่นๆ", WHITE), ("เรื่อยๆ", "แก๊งมิจฉาชีพ", CHALK_RED))
    els = [top("เงินโกงไหลผ่านบัญชีม้า", t0=0)]
    for i, (k, txt, col) in enumerate(nodes):
        y = 450 + i * 175
        els.append(El(chalk_pill(txt, 50, col), 540, y, 0.1 if i == 0 else c.kw(k)))
        if i < 3:
            els.append(El(arrow(90, col=WHITE), 540, y + 88, c.kw(nodes[i + 1][0]) - 0.1, sfx=False))
    els.append(El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False))
    return bg("class"), els


def s1_trace(c):
    t_no = c.kw("ไม่")
    return bg("class"), [
        El(chalk("ตำรวจตามเงินมาเจอ", 64), 540, 450, 0.0, sfx=False),
        El(chalk_pill("ชื่อเรา", 80, YELLOW), 400, 640, c.kw("ชื่อ")),
        El(g.magnifier(), 640, 720, c.kw("ตาม"), sfx=False),
        El(gang_shadow(), 780, 820, t_no - 0.1, sfx=False),
        El(g.xmark(60), 860, 700, t_no),
        El(chalk("ไม่เจอตัวแก๊ง", 64, CHALK_RED), 540, 1000, c.kw("แก๊ง")),
        El(ch("police", "worry", "think", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s2_ways(c):
    els = header(2, "แก๊งหาบัญชีม้าได้หลายทาง")
    cards = (("เช่า", "เช่า / ซื้อ", "บัญชีตรงๆ", BLUE), ("หลอ", "งานหลอก", "ให้เปิดหลายธนาคาร", RED))
    for i, (k, t1, t2, col) in enumerate(cards):
        els.append(El(way_card(i + 1, t1, t2, col), 360 + i * 360, 620, c.kw(k)))
    els.append(El(ch("girl", "worry", "think", scale=0.62), 540, 1220, 0, anim="none", bob=4, sfx=False))
    return bg("room_e"), els


def s2_director(c):
    t30 = c.kw("หมื่น")
    return bg("class"), [
        El(chalk("ทางที่ 3: จ้างเป็นกรรมการบริษัท", 60), 540, 450, c.kw("กรรมการ")),
        El(chalk("เพื่อเปิดบัญชีบริษัทม้า", 44, CHALK), 540, 540, c.kw("บริษัท"), sfx=False),
        El(chalk("สูงสุด ฿30,000", 120, YELLOW), 540, 720, t30),
        El(chalk("จากคดีจริงที่ CIB จับกุม (Bangkok Post)", 32, CHALK, "Medium"), 540, 850, t30 + 0.3, sfx=False),
        El(g.bill(), 300, 960, t30 + 0.15, bob=12, sfx=False),
        El(g.bill(), 780, 960, t30 + 0.25, bob=12, sfx=False),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s3_law(c):
    t_j = c.kw("จำคุก")
    return bg("class"), [
        top("3  เจ้าของบัญชีโดนก่อน", t0=0),
        El(chalk("เปิดบัญชี / ยอมให้คนอื่นใช้", 64), 540, 470, 0.1),
        El(chalk("เพื่อทำผิด", 64), 540, 570, c.kw("ทำผิด"), sfx=False),
        El(chalk("จำคุกสูงสุด 3 ปี", 104, CHALK_RED), 540, 730, t_j),
        El(chalk("ปรับสูงสุด 300,000 บาท", 76, YELLOW), 540, 870, c.kw("ปรับ")),
        El(chalk("พ.ร.ก.ปราบปรามอาชญากรรมทางเทคโนโลยี", 34, CHALK, "Medium"), 540, 975, c.kw("ปรับ") + 0.3, sfx=False),
        El(g.gavel(), 880, 1210, t_j + 0.15),
    ]


def s4_victim(c):
    els = header(4, "ถูกหลอกมา ก็ยังลำบาก")
    els += [
        El(bankbook_locked(), 560, 700, 0.1),
        El(ch("girl", "worry", "down", scale=0.7), 220, 1180, 0, anim="none", shake=2, sfx=False),
        El(g.drop(), 300, 870, c.kw("ลำบาก")),
    ]
    return bg("dark"), els


def s4_case(c):
    return bg("class"), [
        top("กรณีจริง (Thai PBS Verify)", t0=0),
        El(chalk("ได้เงิน", 56), 300, 470, c.kw("ได้เงิน")),
        El(chalk("฿0", 140, YELLOW), 300, 620, c.kw("บาท")),
        El(chalk("ความเสียหาย", 56), 780, 470, 0.1),
        El(chalk("หลายล้าน", 100, CHALK_RED), 780, 620, c.kw("ล้าน")),
        El(g.stamp("ต้องพิสูจน์ตัวเองในศาล", size=60, angle=-5), 540, 880, c.kw("พิสูจน์")),
        El(ch("girl", "worry", "down", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def dont_lend(c):
    els = [top("อย่าให้ใครยืม", col=RED, fg=WHITE, t0=0)]
    for i, (k, txt) in enumerate((("บัญชี", "บัญชีธนาคาร"), ("เอทีเอ็ม", "บัตรเอทีเอ็ม"), ("รหัส", "รหัสแอปธนาคาร"))):
        y = 560 + i * 150
        els.append(El(g.xmark(46), 300, y, c.kw(k)))
        els.append(El(g.label_text(txt, 58, fill=BLACK), 560, y, c.kw(k), sfx=False))
    els.append(El(ch("boy", "angry", "hip", scale=0.65), 540, 1210, 0, anim="none", bob=3, sfx=False))
    return bg("room_e"), els


def job_warning(c):
    return bg("office_d"), [
        El(g.phone(520, 860, job_ad()), 600, 800, 0.0, sfx=False),
        El(g.stamp("สัญญาณอันตราย", size=72), 600, 1150, c.kw("สัญญาณอันตราย")),
        El(ch("girl", "shock", "phone", scale=0.6), 160, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def report(c):
    return bg("office_d"), [
        top("ถ้าเคยให้ไปแล้ว", col=RED, fg=WHITE, t0=0),
        El(g.pill("1. แจ้งธนาคาร ปิดบัญชี", bg=WHITE, size=54), 600, 660, c.kw("ธนาคาร")),
        El(scaled(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์"), 0.8), 600, 870, c.kw("หนึ่ง", frac=0.6)),
        El(g.pill("หรือแจ้งความทันที", bg=YELLOW, size=54), 600, 1080, c.kw("แจ้งความ")),
        El(ch("girl", "smile", "phone", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_c"), [
        top("คุณเคยเจอไหม?", t0=0),
        El(g.pill("เคยมีคนมาขอเช่าบัญชีไหม?", bg=WHITE, size=48), 540, 800, c.kw("เช่า")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เคย! ทักมาในไลน์", size=42, tail="left"), 330, 960, t_c),
        El(g.bubble("ไม่ให้เด็ดขาด", size=42, tail="right"), 760, 960, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("street"), [
        top("รู้ทันโจร ทุกเรื่องใกล้ตัว", t0=c.kw("โจร")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(g.follow_btn(), 1.5), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, four_points, s1_what, s1_flow, s1_trace, s2_ways, s2_director, s3_law,
                                  s4_victim, s4_case, dont_lend, job_warning, report, question, follow]}
