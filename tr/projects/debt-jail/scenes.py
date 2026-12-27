"""Scenes for ไม่มีเงินจ่ายหนี้ ติดคุกไหม."""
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
        for x in range(0, g.W + 300, 200):
            p.line([(x, FLOOR_Y), (x - 200, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_f():  # sky-blue study: two small windows top, bookcase low left, desk lamp right
    im = base_room((222, 236, 248), (196, 146, 100))

    def draw(p):
        p.rrect(860, 280, 1030, 470, 85, fill=(255, 245, 210, 255), width=7)
        p.line([(945, 280), (945, 470)], width=5)
        p.rect(40, 960, 400, FLOOR_Y, fill=(170, 115, 75, 255), width=7)
        p.line([(40, 1070), (400, 1070)], width=6)
        cols = [(240, 170, 190, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255)]
        for r, y in enumerate((1066, FLOOR_Y - 4)):
            for k in range(7):
                p.rrect(60 + k * 48, y - 90 + (k % 3) * 8, 96 + k * 48, y - 4, 6, fill=cols[(k + r) % 4], width=3)
        p.line([(990, FLOOR_Y), (990, 700)], width=8)
        p.line([(990, 700), (930, 640)], width=7)
        p.poly([(870, 600), (960, 610), (940, 670), (860, 660)], fill=(120, 200, 180, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_g():  # warm grey: framed certificate + side table with radio
    im = base_room((236, 232, 226), (176, 130, 92))

    def draw(p):
        p.rect(640, 380, 960, 600, fill=(250, 245, 230, 255), width=8)
        p.rect(670, 410, 930, 570, fill=None, outline=(200, 160, 80, 255), width=5)
        p.circle(800, 520, 24, fill=RED, width=4)
        for y in (450, 480):
            p.rrect(700, y, 900, y + 12, 6, fill=(190, 185, 175, 255), outline=None)
        p.rect(80, 1000, 340, 1030, fill=(140, 95, 60, 255), width=6)
        p.rect(110, 1030, 135, FLOOR_Y, fill=(140, 95, 60, 255), width=4)
        p.rect(285, 1030, 310, FLOOR_Y, fill=(140, 95, 60, 255), width=4)
        p.rrect(130, 900, 290, 998, 16, fill=(230, 120, 90, 255), width=6)
        p.circle(180, 950, 26, fill=(60, 60, 70, 255), width=4)
        p.rrect(225, 925, 270, 975, 8, fill=(250, 230, 180, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_office_e():  # light mint office: blinds window right, potted tall plant left
    im = base_room((226, 242, 236), (172, 186, 190))

    def draw(p):
        p.rect(700, 360, 1020, 680, fill=(190, 225, 245, 255), width=7)
        for y in range(380, 680, 34):
            p.line([(704, y), (1016, y)], fill=(245, 245, 240, 255), width=14)
        p.line([(860, 360), (860, 720)], fill=(120, 120, 130, 255), width=4)
        p.rrect(50, 1060, 170, FLOOR_Y, 14, fill=(90, 90, 100, 255), width=6)
        for dx, dy in ((-30, -60), (30, -120), (-10, -190), (40, -40), (-40, -150)):
            p.ellipse(110 + dx - 30, 1040 + dy - 60, 110 + dx + 30, 1040 + dy + 60, fill=(80, 165, 95, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_d():  # lavender-pink: shelf with photos, floor cushion corner, rug
    im = base_room((248, 230, 236), (212, 162, 118))

    def draw(p):
        p.rect(120, 470, 560, 488, fill=(150, 100, 70, 255), width=4)
        for x, c in ((150, (150, 200, 240, 255)), (280, (250, 210, 120, 255)), (420, (180, 225, 170, 255))):
            p.rect(x, 370, x + 100, 468, fill=WHITE, width=5)
            p.rect(x + 12, 382, x + 88, 456, fill=c, outline=None)
        p.circle(930, 430, 70, fill=(255, 220, 120, 255), width=6)
        p.ellipse(180, 1700, 900, 1860, fill=(200, 140, 170, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_d():  # earlier chalkboard; small bookshelf + clock beside it
    im = base_room((238, 234, 222), (188, 140, 96))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.circle(540, 220, 55, fill=WHITE, width=6)
        p.line([(540, 220), (540, 185)], width=5)
        p.line([(540, 220), (565, 232)], width=5)
        p.rect(920, 1100, 1060, 1290, fill=(160, 110, 70, 255), width=6)
        p.line([(920, 1195), (1060, 1195)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_d, "room_f": bg_room_f,
       "room_g": bg_room_g, "office_e": bg_office_e, "living_d": bg_living_d}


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


def threat_chat(lines):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "แชต: ฝ่ายติดตามหนี้", 36, fill=GREY, weight="SemiBold")
        p.rrect(x0 + 24, y0 + 90, x1 - 24, y0 + 120 + 70 * len(lines), 30, fill=(255, 230, 230, 255), outline=None)
        for i, l in enumerate(lines):
            p.text(cx, y0 + 145 + i * 70, l, 44, fill=RED)
    return screen


def contract():
    def d(p):
        p.rrect(6, 6, 474, 594, 20, fill=WHITE, width=7)
        p.text(240, 70, "สัญญากู้เงิน", 50, fill=BLACK)
        for y in (150, 210, 270, 330):
            p.rrect(50, y, 430, y + 18, 9, fill=(210, 212, 220, 255), outline=None)
        p.text(240, 430, "ไม่จ่าย = ติดคุก", 46, fill=RED)
        p.text(240, 530, "ลงชื่อ ................", 32, fill=GREY, weight="Medium")
    return g.sprite(480, 600, d)


def summons():
    def d(p):
        p.rrect(6, 40, 554, 374, 20, fill=(250, 240, 210, 255), width=7)
        p.poly([(10, 44), (280, 220), (550, 44)], fill=(240, 225, 185, 255), width=6)
        p.circle(280, 220, 46, fill=RED, width=6)
        p.text(280, 224, "ศาล", 34, fill=WHITE)
        p.text(280, 320, "หมายเรียก", 46, fill=BLACK)
    return g.sprite(560, 380, d)


def house_seized():
    def d(p):
        p.poly([(20, 160), (200, 20), (380, 160)], fill=(240, 120, 100, 255), width=7)
        p.rect(50, 160, 350, 360, fill=(250, 235, 210, 255), width=7)
        p.rect(170, 250, 230, 360, fill=(150, 100, 70, 255), width=5)
        p.rect(80, 200, 140, 250, fill=(170, 215, 240, 255), width=5)
    return g.sprite(400, 370, d)


def salary_bar():
    W_ = 860

    def d(p):
        p.rrect(6, 6, W_ * 0.62, 124, 30, fill=GREEN, width=6)
        p.text(W_ * 0.31, 66, "฿20,000 แรก ยึดไม่ได้", 40, fill=WHITE)
        p.rrect(W_ * 0.62 + 10, 6, W_ - 6, 124, 30, fill=RED, width=6)
        p.text(W_ * 0.81 + 4, 66, "ส่วนเกิน", 40, fill=WHITE)
    return g.sprite(W_, 130, d)


def scales(tilt=14):
    def d(p):
        p.line([(250, 60), (250, 380)], fill=(200, 170, 90, 255), width=14)
        p.rect(170, 380, 330, 400, fill=(200, 170, 90, 255), width=5)
        import math
        a = math.radians(tilt)
        lx, ly = 250 - 190 * math.cos(a), 90 + 190 * math.sin(a)
        rx, ry = 250 + 190 * math.cos(a), 90 - 190 * math.sin(a)
        p.line([(lx, ly), (rx, ry)], fill=(200, 170, 90, 255), width=12)
        for x, y, lab, col in ((lx, ly, "เจ้าหนี้", CHALK_RED), (rx, ry, "เรา", WHITE)):
            p.line([(x, y), (x - 50, y + 90)], fill=WHITE, width=3)
            p.line([(x, y), (x + 50, y + 90)], fill=WHITE, width=3)
            p.chord(x - 70, y + 50, x + 70, y + 130, 0, 180, fill=(220, 200, 130, 255), width=5)
            p.text(x, y + 160, lab, 40, fill=col)
    return g.sprite(500, 460, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("ติดคุก", frac=0.5)
    return bg("street"), [
        top("หนี้ใกล้ตัว", t0=0),
        El(ch("girl", "worry", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(g.phone(460, 820, threat_chat(["ไม่จ่ายวันนี้", "ติดคุกแน่!"])), 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("ติดคุกไหม?", size=100), 330, 520, t),
        El(g.symbol("?", col=RED, size=140), 990, 1190, t + 0.15, bob=10, sfx=False),
    ]


def four_points(c):
    els = [
        El(chalk("คำตอบคือ", 64), 540, 440, 0.0, sfx=False),
        El(chalk("ไม่ติดคุก", 130, YELLOW), 540, 580, c.kw("ติด")),
        El(chalk("แต่ต้องรู้ 4 ข้อนี้", 60), 540, 720, c.kw("แต่")),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 900, c.kw("สี่") + i * 0.12))
    return bg("class"), els


def s1_civil(c):
    t_a = c.kw("อาญา", frac=0.8)
    return bg("class"), [
        top("1  หนี้เงินกู้ / บัตรเครดิต", t0=0),
        El(chalk_pill("คดีแพ่ง", 90, YELLOW), 320, 560, 0.1),
        El(g.checkmark(50), 320, 720, c.kw("แพ่ง", frac=0.4) + 0.2),
        El(chalk_pill("ความผิดอาญา", 60, CHALK_RED), 760, 560, t_a),
        El(g.xmark(55), 760, 720, t_a + 0.2),
        El(chalk("ไม่มีเงินจ่าย ≠ ความผิดอาญา", 60), 540, 900, c.kw("มีเงิน")),
        El(ch("girl", "smile", "down", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def s1_contract(c):
    t = c.kw("สร้าง")
    return bg("room_f"), [
        El(contract(), 600, 760, 0.0, sfx=False),
        El(g.stamp("สร้างความผิดอาญาไม่ได้", size=56, angle=-8), 600, 1060, t),
        El(g.xmark(60), 860, 960, c.kw("ติดคุก")),
        El(ch("boy", "smile", "point", scale=0.65), 190, 1210, 0, anim="none", bob=4, sfx=False),
    ]


def s2_sue(c):
    els = header(2, "แต่เจ้าหนี้ฟ้องได้")
    els += [
        El(g.gavel(), 300, 640, c.kw("ฟ้อง")),
        El(house_seized(), 720, 640, c.kw("ยึดทรัพย์", frac=0.6)),
        El(g.stamp("ยึด", size=80), 760, 600, c.kw("ยึดทรัพย์", frac=0.6) + 0.2),
        El(g.pill("อายัดเงินเดือน", bg=RED, fg=WHITE, size=56), 540, 950, c.kw("อายัด")),
        El(ch("girl", "worry", "down", scale=0.6), 870, 1250, 0, anim="none", bob=3, sfx=False),
    ]
    return bg("room_g"), els


def s2_salary(c):
    t_gov = c.kw("ข้าราชการ")
    return bg("class"), [
        top("อายัดเงินเดือนได้แค่ไหน", t0=0),
        El(chalk("ลูกจ้างเอกชน", 60), 540, 450, c.kw("เอกชน")),
        El(scaled(salary_bar(), 0.95), 540, 580, c.kw("หมื่น"), anim="wipe"),
        El(chalk("ข้าราชการ: เงินเดือนยึดไม่ได้เลย", 58, YELLOW), 540, 760, t_gov),
        El(chalk("ป.วิ.พ. มาตรา 302 (ตัวเลขขึ้นกับเจ้าพนักงานบังคับคดี)", 30, CHALK, "Medium"), 540, 870, t_gov + 0.3, sfx=False),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s3_fraud(c):
    t = c.kw("โกง", frac=0.7)
    els = header(3, "ที่ติดคุกจริง คือการโกง")
    els += [
        El(handcuffs(), 540, 700, t),
        El(g.symbol("!", col=RED, size=150), 880, 560, t + 0.15, sfx=False),
        El(ch("boy", "shock", "down", scale=0.7), 220, 1160, 0, anim="none", shake=2, sfx=False),
    ]
    return bg("dark"), els


def s3_law(c):
    t2 = c.kw("จำคุก")
    return bg("class"), [
        El(chalk("โดนฟ้องแล้ว แอบโอน / ซ่อนทรัพย์", 56), 540, 430, 0.1),
        El(chalk("= โกงเจ้าหนี้  ป.อ. มาตรา 350", 56, YELLOW), 540, 530, c.kw("โกงเจ้าหนี้")),
        El(chalk("จำคุกสูงสุด 2 ปี", 90, CHALK_RED), 540, 660, t2),
        El(chalk("หลอกยืมเงินตั้งแต่แรก", 56), 540, 820, c.kw("หลอก")),
        El(chalk("= ฉ้อโกง", 80, YELLOW), 540, 930, c.kw("ฉ้อโกง", frac=0.85)),
        El(ch("police", "angry", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s4_summons(c):
    els = header(4, "อย่าหนีหมายศาล")
    els += [
        El(summons(), 560, 680, c.kw("หมายศาล", frac=0.5)),
        El(g.xmark(60), 860, 560, c.kw("หนี")),
        El(ch("girl", "worry", "down", scale=0.65), 180, 1210, 0, anim="none", bob=3, sfx=False),
    ]
    return bg("office_e"), els


def s4_default(c):
    return bg("class"), [
        top("ถ้าไม่ไปศาล", col=RED, fg=WHITE, t0=0),
        El(scales(), 540, 640, c.kw("ตัดสิน")),
        El(chalk("ศาลอาจตัดสินตามที่เจ้าหนี้ขอ", 56, YELLOW), 540, 880, c.kw("เจ้าหนี้")),
        El(g.stamp("เสียโอกาสต่อรอง", size=60), 540, 990, c.kw("เสียโอกาส")),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def todo(c):
    els = [top("ได้หมายศาลแล้ว ทำแบบนี้", col=GREEN, fg=WHITE, t0=0)]
    for i, (k, txt) in enumerate((("นัด", "ไปศาลตามนัด"), ("ไกล่เกลี่ย", "ขอไกล่เกลี่ย ผ่อนตามที่ไหว"))):
        y = 520 + i * 130
        els.append(El(g.checkmark(44), 140, y, c.kw(k)))
        els.append(El(g.label_text(txt, 54, fill=BLACK), 520, y, c.kw(k), sfx=False))
    els += [
        El(scaled(g.hotline("1213", "ปรึกษาหนี้ แบงก์ชาติ", col=BLUE), 0.85), 560, 900, c.kw("หนึ่ง", frac=0.6)),
        El(ch("girl", "happy", "phone", scale=0.6), 140, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room_f"), els


def threat(c):
    t = c.kw("หมายจับ")
    return bg("office_e"), [
        El(g.phone(500, 820, threat_chat(["จะให้ตำรวจ", "ไปจับถึงบ้าน!"])), 600, 800, c.kw("ขู่", frac=0.2)),
        El(g.stamp("ไม่ใช่หมายจับ", size=78), 600, 760, t),
        El(g.pill("เก็บข้อความไว้ แจ้งความได้", bg=YELLOW, size=50), 600, 1150, c.kw("เก็บ")),
        El(ch("boy", "angry", "hip", scale=0.6), 150, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_d"), [
        top("คุณเคยโดนไหม?", t0=0),
        El(g.pill("เคยโดนขู่ว่าไม่จ่ายจะติดคุกไหม?", bg=WHITE, size=46), 540, 640, c.kw("ขู่")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เคย! โดนทุกวัน", size=42, tail="left"), 330, 900, t_c),
        El(g.bubble("ตอนนี้ไม่กลัวแล้ว", size=42, tail="right"), 760, 900, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, four_points, s1_civil, s1_contract, s2_sue, s2_salary, s3_fraud, s3_law,
                                  s4_summons, s4_default, todo, threat, question, follow]}
