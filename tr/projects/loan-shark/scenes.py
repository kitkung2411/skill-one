"""Scenes for เงินกู้นอกระบบ อันตรายยังไง (true-or-false format)."""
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


def base_room(wall, floor, dx=-90):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-200, g.W + 300, 150):
            p.line([(x, FLOOR_Y), (x + dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_l():  # teal entry: door left, coat hooks, shoe bench right
    im = base_room((214, 236, 236), (190, 142, 100))

    def draw(p):
        p.rect(60, 560, 330, FLOOR_Y, fill=(170, 120, 80, 255), width=7)
        p.circle(290, 880, 14, fill=YELLOW, width=4)
        p.rect(100, 610, 290, 760, fill=(190, 140, 95, 255), width=4)
        p.rect(620, 470, 1000, 490, fill=(150, 100, 70, 255), width=4)
        for x, c in ((680, (240, 120, 110, 255)), (800, (110, 160, 220, 255)), (920, None)):
            p.circle(x, 500, 10, fill=BLACK, outline=None)
            if c:
                p.rrect(x - 40, 510, x + 40, 690, 24, fill=c, width=5)
        p.rect(660, 1060, 1020, 1090, fill=(150, 100, 70, 255), width=5)
        p.rect(680, 1090, 700, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.rect(980, 1090, 1000, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_m():  # warm beige: arched doorway centre-right, plant stand left
    im = base_room((246, 234, 214), (204, 150, 104))

    def draw(p):
        p.rrect(640, 520, 940, FLOOR_Y + 20, 150, fill=(228, 212, 190, 255), width=7)
        p.rect(60, 980, 260, 1000, fill=(120, 80, 50, 255), width=4)
        for x in (80, 240):
            p.line([(x, 1000), (x, FLOOR_Y)], fill=(120, 80, 50, 255), width=8)
        p.rrect(110, 900, 210, 980, 12, fill=(230, 160, 110, 255), width=5)
        for dx, dy in ((-30, -20), (25, -50), (0, -90)):
            p.circle(160 + dx, 870 + dy, 38, fill=(90, 170, 100, 255), width=5)
        p.rect(140, 380, 420, 560, fill=WHITE, width=6)
        p.rect(156, 396, 404, 544, fill=(255, 220, 170, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_office_f():  # district office: service sign, counter, chairs row
    im = base_room((236, 238, 226), (176, 184, 176), dx=0)

    def draw(p):
        p.rrect(220, 300, 860, 420, 16, fill=(70, 90, 140, 255), width=7)
        p.text(540, 360, "ที่ว่าการอำเภอ (ตัวอย่าง)", 48, fill=WHITE)
        p.rect(0, 960, g.W, FLOOR_Y, fill=(200, 170, 120, 255), width=7)
        p.rect(0, 935, g.W, 965, fill=(240, 240, 235, 255), width=6)
        p.rrect(840, 470, 1030, 590, 14, fill=(30, 40, 50, 255), width=6)
        p.text(935, 530, "คิว 15", 44, fill=(120, 255, 170, 255))
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_g():  # blue-grey living: wide low bookshelf, hanging plant pots
    im = base_room((226, 232, 244), (200, 156, 112))

    def draw(p):
        p.rect(60, 1000, 1020, FLOOR_Y, fill=(160, 115, 80, 255), width=7)
        cols = [(240, 150, 150, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255)]
        for k in range(16):
            p.rrect(90 + k * 56, 1030 + (k % 3) * 10, 130 + k * 56, FLOOR_Y - 10, 5, fill=cols[k % 4], width=3)
        for x, l in ((200, 360), (880, 420)):
            p.line([(x, 0), (x, l)], width=4)
            p.chord(x - 60, l - 20, x + 60, l + 80, 0, 180, fill=(230, 160, 110, 255))
            for dx in (-40, 0, 40):
                p.circle(x + dx, l - 10, 28, fill=(90, 170, 100, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_g():  # earlier chalkboard; teacher desk on the right
    im = base_room((238, 232, 220), (190, 140, 96))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.rect(820, 1130, 1060, 1160, fill=(140, 95, 60, 255), width=5)
        p.rect(840, 1160, 1040, 1300, fill=(160, 110, 70, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_street_pole():
    im = g.bg_street()

    def draw(p):
        p.rect(880, 560, 910, 1300, fill=(120, 125, 135, 255), width=5)
        p.line([(895, 570), (1000, 570)], fill=(120, 125, 135, 255), width=12)
        p.rrect(960, 560, 1050, 600, 10, fill=(255, 240, 180, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "street_pole": bg_street_pole, "dark": g.bg_dark, "class": bg_class_g,
       "room_l": bg_room_l, "room_m": bg_room_m, "office_f": bg_office_f, "living_g": bg_living_g}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def loan_card():
    def d(p):
        p.rrect(6, 6, 394, 234, 16, fill=(255, 235, 80, 255), width=6)
        p.text(200, 60, "เงินด่วน!", 54, fill=RED)
        p.text(200, 125, "ไม่เช็กบูโร", 38, fill=BLACK)
        p.text(200, 180, "โทร 08x-xxx-xxxx", 30, fill=BLACK, weight="SemiBold")
    return g.sprite(400, 240, d)


def verdict(true=True):
    return g.stamp("จริง" if true else "มั่ว", col=GREEN if true else RED, size=120, angle=-10)


def qcard(n, text):
    def d(p):
        p.rrect(6, 6, 894, 414, 36, fill=WHITE, width=8)
        p.circle(110, 110, 62, fill=YELLOW, width=7)
        p.text(110, 116, str(n), 72, fill=BLACK)
        p.text(520, 110, "ความเชื่อข้อ %d" % n, 44, fill=GREY, weight="SemiBold")
        for i, l in enumerate(text.split("\n")):
            p.text(450, 230 + i * 80, l, 58, fill=BLACK)
    return g.sprite(900, 420, d)


def tf_buttons():
    def d(p):
        p.rrect(6, 6, 374, 134, 60, fill=GREEN, width=7)
        p.text(190, 72, "จริง", 64, fill=WHITE)
        p.rrect(426, 6, 794, 134, 60, fill=RED, width=7)
        p.text(610, 72, "มั่ว", 64, fill=WHITE)
        p.text(400, 72, "?", 70, fill=BLACK)
    return g.sprite(800, 140, d)


def float_bars():
    def d(p):
        base = 420
        p.line([(40, base), (720, base)], fill=WHITE, width=5)
        for i in range(5):
            x = 90 + i * 130
            p.rect(x, base - 120, x + 80, base, fill=(150, 200, 240, 255), width=4)
            h = 40 + i * 50
            p.rect(x, base - 120 - h, x + 80, base - 120, fill=RED, width=4)
            p.text(x + 40, base + 36, f"วัน {i + 1}", 28, fill=WHITE, weight="SemiBold")
        p.text(160, 60, "■ ดอกที่จ่ายไป", 30, fill=CHALK_RED)
        p.text(500, 60, "■ เงินต้น (ไม่ลด)", 30, fill=(150, 200, 240, 255))
    return g.sprite(760, 480, d)


def lender(name, x, y, t0):
    return El(g.pill(name, bg=WHITE, size=46), x, y, t0)


def shadow_man():
    def d(p):
        p.circle(130, 90, 70, fill=(15, 15, 25, 255), outline=None)
        p.rrect(40, 160, 220, 420, 50, fill=(15, 15, 25, 255), outline=None)
        p.rect(60, 420, 100, 560, fill=(15, 15, 25, 255), outline=None)
        p.rect(160, 420, 200, 560, fill=(15, 15, 25, 255), outline=None)
    return g.sprite(260, 560, d)


def door():
    def d(p):
        p.rect(6, 6, 294, 594, fill=(170, 120, 80, 255), width=7)
        p.circle(250, 320, 14, fill=YELLOW, width=4)
        p.rect(50, 60, 250, 250, fill=(190, 140, 95, 255), width=4)
    return g.sprite(300, 600, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("อันตราย")
    return bg("street_pole"), [
        top("รู้ทันโจร", t0=0),
        El(ch("girl", "worry", "think"), 330, 1010, 0, anim="none", bob=5, sfx=False),
        El(scaled(loan_card(), 0.85), 830, 760, 0.1, sfx=False),
        El(scaled(loan_card(), 0.75), 840, 990, 0.35),
        El(g.stamp("อันตรายยังไง?", size=86), 380, 520, t),
        El(g.symbol("!", col=RED, size=140), 140, 760, t + 0.15, bob=8, sfx=False),
    ]


def game(c):
    return bg("class"), [
        El(chalk("จริงหรือมั่ว?", 130, YELLOW), 540, 500, c.kw("จริง")),
        El(chalk("เงินกู้นอกระบบ 4 ความเชื่อ", 60), 540, 650, c.kw("เล่น")),
        El(tf_buttons(), 540, 840, c.kw("เดา")),
        El(ch("boy", "smile", "point", flip=True, scale=0.62), 940, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def q_scene(n, text, room, char, expr="think"):
    def scene(c):
        return bg(room), [
            El(qcard(n, text), 540, 620, 0.05),
            El(tf_buttons(), 540, 930, c.kw("จริง", frac=0.8)),
            El(ch(char, expr, "think", scale=0.65), 540, 1220, 0, anim="none", bob=4, sfx=False),
        ]
    return scene


q1 = q_scene(1, "ง่าย ไม่ต้องใช้เอกสาร", "room_l", "girl")
q2 = q_scene(2, "ส่งดอกทุกวัน\nเดี๋ยวหนี้ก็หมด", "room_m", "boy")
q4 = q_scene(4, "เป็นหนี้นอกระบบแล้ว\nไม่มีใครช่วยได้", "room_l", "grandma", "worry")


def q3(c):
    return bg("dark"), [
        El(qcard(3, "ไม่จ่ายโดนทำร้าย\nต้องยอมจ่ายทุกบาท"), 540, 560, 0.05),
        El(door(), 260, 1000, 0.0, anim="none", sfx=False),
        El(shadow_man(), 560, 1000, c.kw("ทำร้าย"), shake=3),
        El(g.symbol("!", col=RED, size=140), 820, 820, c.kw("ทำร้าย") + 0.15, sfx=False),
        El(ch("girl", "shock", "down", scale=0.6), 900, 1160, 0, anim="none", shake=2, sfx=False),
    ]


def a1(c):
    t20 = c.kw("ยี่สิบ")
    return bg("class"), [
        El(verdict(True), 540, 450, 0.05),
        El(chalk("แต่ ง่าย = แพงที่สุด", 66), 540, 600, c.kw("แพง")),
        El(chalk("เครือข่ายที่ตำรวจไซเบอร์จับ (พิษณุโลก)", 44, CHALK), 540, 700, c.kw("ตำรวจ")),
        El(chalk("ดอกวันละ 20%", 130, CHALK_RED), 540, 850, t20),
        El(chalk("ข่าว: ไทยรัฐ", 30, CHALK, "Medium"), 540, 960, t20 + 0.3, sfx=False),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def a1_math(c):
    t = c.kw("แซง")
    return bg("class"), [
        top("ตัวอย่าง: กู้ ฿10,000", t0=0),
        El(chalk("ดอกวันละ ฿2,000", 90, YELLOW), 540, 470, c.kw("พัน")),
        El(chalk("วันที่ 1  2  3  4  5", 60), 540, 620, c.kw("อาทิตย์", frac=0.2)),
        El(chalk("ดอกรวม ฿10,000 = เท่าเงินต้น", 62, CHALK_RED), 540, 760, t),
        El(g.stamp("ไม่ถึงอาทิตย์!", size=76), 560, 920, t + 0.2),
        El(ch("boy", "shock", "point", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def a2(c):
    t = c.kw("ดอกลอย", frac=0.3)
    return bg("class"), [
        El(verdict(False), 540, 440, 0.05),
        El(chalk("จ่ายแต่ดอก = เงินต้นไม่ลด", 60), 540, 580, c.kw("จ่าย")),
        El(scaled(float_bars(), 0.8), 540, 800, c.kw("จ่าย") + 0.2, anim="grow"),
        El(chalk("ดอกลอย", 90, YELLOW), 540, 1010, t),
        El(ch("girl", "worry", "down", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def a2_loop(c):
    t_new = c.kw("ใหม่")
    return bg("dark"), [
        top("กู้ใหม่ โปะเก่า", col=RED, fg=WHITE, t0=0),
        lender("เจ้าที่ 1", 300, 520, 0.1),
        El(arrow(200, col=RED, horizontal=True), 540, 520, t_new - 0.1, sfx=False),
        lender("เจ้าที่ 2", 780, 520, t_new),
        El(arrow(140, col=RED), 780, 660, c.kw("โปะ"), sfx=False),
        lender("เจ้าที่ 3", 780, 800, c.kw("โปะ") + 0.3),
        El(arrow(200, col=RED, horizontal=True).transpose(Image.FLIP_LEFT_RIGHT), 540, 800, c.kw("งอก") - 0.1, sfx=False),
        lender("เจ้าที่ 4", 300, 800, c.kw("งอก")),
        El(g.pill("หนี้งอกเป็นหลายเจ้า", bg=YELLOW, size=56), 540, 990, c.kw("งอก") + 0.4),
        El(ch("boy", "shock", "down", scale=0.62), 380, 1220, 0, anim="none", shake=2, sfx=False),
    ]


def a3(c):
    t_j = c.kw("จำคุก")
    return bg("class"), [
        El(verdict(False), 540, 430, 0.05),
        El(chalk("ขู่ / ทำร้าย ให้จ่ายดอกเถื่อน", 56), 540, 570, c.kw("ขู่")),
        El(chalk("= อาจผิดฐานกรรโชก", 60, YELLOW), 540, 660, c.kw("กรรโชก")),
        El(chalk("คิดดอกเกินกฎหมาย จำคุกสูงสุด 2 ปี", 52, CHALK_RED), 540, 760, t_j),
        El(scaled(g.hotline("191", "โดนขู่ถึงบ้าน แจ้งตำรวจ"), 0.66), 540, 935, c.kw("เก้า", frac=0.5)),
        El(ch("police", "angry", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def a4(c):
    t21 = c.kw("หมื่น")
    return bg("office_f"), [
        El(verdict(False), 460, 540, 0.05),
        El(g.pill("ลงทะเบียนแก้หนี้นอกระบบที่อำเภอ", bg=WHITE, size=42), 470, 690, c.kw("ลงทะเบียน")),
        El(scaled(g.hotline("1567", "ศูนย์ดำรงธรรม ไกล่เกลี่ยหนี้", col=BLUE), 0.72), 540, 860, c.kw("ศูนย์")),
        El(g.pill("ไกล่เกลี่ยสำเร็จแล้ว 21,000+ ราย", bg=GREEN, fg=WHITE, size=44), 540, 1010, t21),
        El(ch("officer", "smile", "wave", flip=True, scale=0.6), 820, 1250, c.kw("เจ้าหน้าที่"), sfx=False),
        El(ch("grandma", "happy", "down", scale=0.6), 300, 1250, 0, anim="none", bob=3, sfx=False),
    ]


def a4_pico(c):
    t36 = c.kw("สามสิบ")
    return bg("class"), [
        top("ถ้าจำเป็นต้องกู้จริงๆ", col=GREEN, fg=WHITE, t0=0),
        El(chalk("พิโกไฟแนนซ์ ที่มีใบอนุญาต", 66, YELLOW), 540, 470, 0.15),
        El(chalk("ไม่เกิน 36% ต่อปี", 110, CHALK_GREEN), 540, 630, t36),
        El(chalk("(รวมดอกเบี้ยและค่าธรรมเนียม)", 40, CHALK, "Medium"), 540, 740, c.kw("ค่าธรรมเนียม"), sfx=False),
        El(chalk("นอกระบบ: 20% ต่อ \"วัน\"", 64, CHALK_RED), 540, 880, t36 + 0.4),
        El(chalk("ข้อมูล: The Nation", 28, CHALK, "Medium"), 540, 980, t36 + 0.5, sfx=False),
        El(ch("girl", "happy", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_g"), [
        top("คุณเดาผิดข้อไหน?", t0=0),
        El(tf_buttons(), 540, 620, c.kw("เดา")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1000, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ผิดข้อ 2!", size=42, tail="left"), 300, 790, t_c),
        El(g.bubble("ถูกหมดเลย", size=42, tail="right"), 780, 790, t_c + 0.4),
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


SCENES = {"hook": hook, "game": game, "q1": q1, "a1": a1, "a1_math": a1_math, "q2": q2, "a2": a2,
          "a2_loop": a2_loop, "q3": q3, "a3": a3, "q4": q4, "a4": a4, "a4_pico": a4_pico,
          "question": question, "follow": follow}
