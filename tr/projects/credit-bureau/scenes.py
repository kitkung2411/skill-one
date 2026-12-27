"""Scenes for เครดิตบูโรคืออะไร (Q&A format)."""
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


def base_room(wall, floor, dx=-40):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-200, g.W + 300, 170):
            p.line([(x, FLOOR_Y), (x + dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_p():  # rose study: corner bookshelf right, round window left, stool
    im = base_room((248, 228, 230), (196, 146, 102))

    def draw(p):
        p.circle(200, 460, 110, fill=(185, 225, 245, 255), width=8)
        p.line([(90, 460), (310, 460)], width=5)
        p.line([(200, 350), (200, 570)], width=5)
        p.rect(840, 460, 1040, FLOOR_Y, fill=(160, 112, 76, 255), width=7)
        cols = [(240, 150, 150, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255)]
        for r, y in enumerate((600, 780, 960)):
            p.line([(840, y), (1040, y)], width=6)
            for k in range(3):
                p.rrect(860 + k * 58, y - 110 + (k % 2) * 12, 900 + k * 58, y - 4, 6, fill=cols[(k + r) % 4], width=3)
        p.ellipse(560, 1090, 700, 1120, fill=(150, 100, 70, 255), width=5)
        p.line([(590, 1110), (580, FLOOR_Y)], fill=(150, 100, 70, 255), width=8)
        p.line([(670, 1110), (680, FLOOR_Y)], fill=(150, 100, 70, 255), width=8)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_office_h():  # cream office with desk + computer centre-back, wall certificates
    im = base_room((240, 236, 222), (170, 180, 186), dx=40)

    def draw(p):
        for x in (180, 360):
            p.rect(x - 70, 360, x + 70, 460, fill=WHITE, width=6)
            p.circle(x, 410, 20, fill=YELLOW, width=4)
        p.rect(560, 980, 1040, 1010, fill=(150, 100, 70, 255), width=6)
        p.rect(580, 1010, 600, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.rect(1000, 1010, 1020, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.rrect(700, 850, 900, 975, 10, fill=(40, 40, 50, 255), width=6)
        p.rrect(715, 865, 885, 960, 6, fill=(120, 200, 255, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_i():  # sand living room: wide window with plants on sill, low cabinet
    im = base_room((246, 238, 220), (200, 152, 108))

    def draw(p):
        p.rect(260, 330, 820, 650, fill=(185, 225, 245, 255), width=8)
        p.line([(540, 330), (540, 650)], width=6)
        p.rect(240, 650, 840, 675, fill=(150, 100, 70, 255), width=5)
        for x in (320, 760):
            p.rrect(x - 35, 595, x + 35, 650, 8, fill=(230, 160, 110, 255), width=4)
            p.circle(x, 570, 34, fill=(90, 170, 100, 255), width=4)
        p.rect(40, 1060, 260, FLOOR_Y, fill=(170, 120, 85, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_i():  # earlier chalkboard; tall plant left, wall clock top right
    im = base_room((236, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(170, 240, 190, 255), width=2)
        p.circle(940, 220, 50, fill=WHITE, width=6)
        p.line([(940, 220), (940, 185)], width=5)
        p.line([(940, 220), (965, 232)], width=5)
        p.rrect(980, 1180, 1060, 1290, 10, fill=(230, 160, 110, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_i, "room_p": bg_room_p,
       "office_h": bg_office_h, "living_i": bg_living_i}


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


def person_icon(col):
    def d(p):
        p.circle(50, 40, 32, fill=col, width=5)
        p.rrect(14, 80, 86, 170, 30, fill=col, width=5)
    return g.sprite(100, 180, d)


def qcard(n, text):
    def d(p):
        p.rrect(6, 6, 894, 344, 36, fill=WHITE, width=8)
        p.circle(100, 100, 62, fill=BLUE, width=7)
        p.text(100, 104, "Q%d" % n, 52, fill=WHITE)
        p.text(520, 100, "คำถามที่ %d" % n, 42, fill=GREY, weight="SemiBold")
        for i, l in enumerate(text.split("\n")):
            p.text(450, 210 + i * 76, l, 56, fill=BLACK)
    return g.sprite(900, 350, d)


def report_card():
    def d(p):
        p.rrect(6, 6, 594, 534, 24, fill=(250, 246, 230, 255), width=7)
        p.rect(6, 6, 80, 534, fill=NAVY, width=7)
        p.text(340, 70, "สมุดพกเรื่องเงิน", 46, fill=NAVY)
        rows = (("กู้อะไร", "บัตรเครดิต, ผ่อนรถ"), ("กู้กับใคร", "ธนาคาร A, B"), ("จ่ายตรงไหม", "ตรงเวลา 24/24 งวด"))
        for i, (k, v) in enumerate(rows):
            y = 170 + i * 120
            p.text(220, y, k, 36, fill=GREY, weight="SemiBold")
            p.text(440, y, v, 32, fill=BLACK)
            p.line([(110, y + 45), (570, y + 45)], fill=(210, 210, 210, 255), width=3)
        p.text(340, 500, "ตัวอย่าง", 26, fill=GREY, weight="Medium")
    return g.sprite(600, 540, d)


def empty_folder():
    def d(p):
        p.rrect(8, 40, 200, 110, 18, fill=(240, 190, 80, 255), width=6)
        p.rrect(8, 80, 492, 392, 24, fill=(250, 205, 95, 255), width=7)
        p.text(250, 220, "ประวัติเครดิต", 48, fill=(130, 90, 30, 255))
        p.text(250, 300, "(ว่างเปล่า)", 40, fill=(160, 120, 60, 255), weight="SemiBold")
    return g.sprite(500, 400, d)


def grade_bar():
    grades = ["AA", "BB", "CC", "DD", "EE", "FF", "GG", "HH"]

    def d(p):
        for i, gr in enumerate(grades):
            x = 20 + i * 95
            r = int(46 + i * 26); gg = int(170 - i * 14); b = int(110 - i * 8)
            p.rrect(x, 20, x + 88, 110, 14, fill=(r, gg, b, 255), width=4)
            p.text(x + 44, 66, gr, 38, fill=WHITE)
        p.text(64, 150, "753–900", 28, fill=CHALK_GREEN, weight="SemiBold")
        p.text(710, 150, "300–615", 28, fill=CHALK_RED, weight="SemiBold")
    return g.sprite(800, 180, d)


def score_up():
    def d(p):
        pts = [(40, 300), (160, 280), (280, 240), (400, 200), (520, 140), (640, 80)]
        p.line([(30, 330), (680, 330)], width=5)
        p.line(pts, fill=GREEN, width=10)
        for x, y in pts:
            p.circle(x, y, 12, fill=GREEN, outline=None)
        p.text(560, 40, "คะแนนค่อยๆ ดีขึ้น", 32, fill=GREEN)
    return g.sprite(700, 350, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t40 = c.kw("สี่", frac=0.3)
    els = [
        El(g.label_text("เครดิตบูโร คืออะไร?", 100, fill=YELLOW, stroke=10), 540, 330, 0, anim="none", sfx=False),
        El(g.label_text("40%", 220, fill=WHITE, stroke=14), 540, 560, 0, anim="none", sfx=False),
    ]
    for i in range(10):
        x = 140 + (i % 5) * 200
        y = 820 + (i // 5) * 220
        grey = i >= 6
        els.append(fly(person_icon((150, 150, 160, 255) if grey else (46, 196, 182, 255)), x, y,
                       0.05 + i * 0.07, dy=-300, sfx=(i % 3 == 0)))
    els.append(El(g.pill("ไม่มีประวัติในเครดิตบูโร", bg=RED, fg=WHITE, size=48), 540, 1290 - 60, t40))
    els.append(El(g.label_text("ของคนวัยทำงานไทย", 54, fill=WHITE, weight="SemiBold"), 540, 700, 0.6, sfx=False))
    return bg("dark"), els


def five_q(c):
    els = [El(chalk("ถามตอบ", 130, YELLOW), 540, 460, 0.0, sfx=False),
           El(chalk("5 คำถามเรื่องเครดิตบูโร", 62), 540, 610, c.kw("คำถาม"))]
    for i in range(5):
        els.append(fly(g.pill("Q%d" % (i + 1), bg=WHITE, size=60), 220 + i * 160, 800, c.kw("ตอบ") + i * 0.12, dy=300))
    els.append(El(ch("girl", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False))
    return bg("class"), els


def q_scene(n, text, bgname="room_p", expr="think"):
    def scene(c):
        return bg(bgname), [
            fly(qcard(n, text), 540, 560, 0.05, dx=-900),
            El(g.symbol("?", col=BLUE, size=130), 940, 380, 0.4, bob=8, sfx=False),
            El(ch("girl", expr, "think", scale=0.62), 300, 1230, 0, anim="none", bob=4, sfx=False),
            El(ch("officer", "smile", "down", flip=True, scale=0.62), 780, 1230, 0, anim="none", bob=4, sfx=False),
        ]
    return scene


def q1(c):
    return bg("room_p"), [
        fly(qcard(1, "เครดิตบูโรคืออะไร?"), 540, 500, 0.05, dx=-900),
        El(g.pill("บริษัทข้อมูลเครดิตแห่งชาติ", bg=YELLOW, size=56), 540, 790, c.kw("บริษัทข้อมูลเครดิต")),
        El(ch("girl", "think", "think", scale=0.62), 300, 1230, 0, anim="none", bob=4, sfx=False),
        El(ch("officer", "smile", "point", flip=True, scale=0.62), 780, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def a1(c):
    return bg("room_p"), [
        El(report_card(), 540, 700, c.kw("ประวัติ", frac=0.1)),
        El(g.checkmark(48), 790, 920, c.kw("ตรงเวลา")),
        El(g.pill("= สมุดพกเรื่องเงินของเรา", bg=YELLOW, size=52), 540, 1060, c.kw("สมุดพก")),
        El(ch("officer", "smile", "point", flip=True, scale=0.6), 920, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def q2(c):
    t_bank = c.kw("ธนาคาร")
    return bg("class"), [
        top("Q2: ใครตัดสินว่ากู้ผ่าน?", t0=0),
        El(chalk_pill_("เครดิตบูโร", CHALK), 540, 460, 0.1),
        El(chalk("ส่งข้อมูลให้ดู", 44, CHALK, "Medium"), 540, 545, c.kw("ส่ง"), sfx=False),
        El(arrow(110, col=WHITE), 540, 640, t_bank - 0.1, sfx=False),
        El(chalk_pill_("ธนาคาร = คนตัดสิน", YELLOW), 540, 760, t_bank),
        El(chalk("ผ่าน / ไม่ผ่าน", 60, CHALK_GREEN), 540, 900, c.kw("ตัดสิน", n=1, frac=0.8)),
        El(g.stamp("ไม่ใช่", size=80), 860, 440, c.kw("ไม่")),
        El(ch("officer", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def chalk_pill_(text, col, size=60):
    tw = int(g.font(size).getlength(text))
    w, h = tw + 80, size + 44

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, (h - 12) // 2, fill=None, outline=col, width=5)
        p.text(w / 2, h / 2 + 2, text, size, fill=col)
    return g.sprite(w, h, d)


def a2(c):
    t = c.kw("เจ็ดสิบ")
    return bg("class"), [
        El(chalk("ผู้ยื่นกู้บ้าน", 70), 540, 460, 0.1),
        El(chalk("77%", 200, YELLOW), 540, 660, t),
        El(chalk("มีประวัติเครดิตบูโรมาก่อนแล้ว", 56), 540, 850, c.kw("มีประวัติ")),
        El(chalk("ข้อมูล: ttb (ไทยรัฐ)", 30, CHALK, "Medium"), 540, 950, t + 0.3, sfx=False),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


q3 = q_scene(3, "ไม่เคยกู้เลย ดีกว่าไหม?")


def a3(c):
    return bg("office_h"), [
        El(empty_folder(), 540, 620, c.kw("มีประวัติ")),
        El(g.stamp("ไม่มีข้อมูล", size=80), 560, 640, c.kw("รู้")),
        El(g.pill("กู้บ้าน / รถ อาจยากขึ้น", bg=RED, fg=WHITE, size=52), 540, 920, c.kw("ยาก")),
        El(ch("officer", "worry", "think", scale=0.6), 300, 1250, 0, anim="none", bob=4, sfx=False),
        El(ch("girl", "worry", "down", scale=0.6), 780, 1250, 0, anim="none", bob=4, sfx=False),
    ]


q4 = q_scene(4, "คะแนนเครดิตคิดจากอะไร?", "office_h")


def a4(c):
    rows = (("จ่าย", "1. จ่ายตรงเวลาไหม"), ("วงเงิน", "2. ใช้วงเงินเยอะไหม"), ("นาน", "3. มีประวัตินานแค่ไหน"),
            ("กี่", "4. มีสินเชื่อกี่แบบ"), ("ถี่", "5. สมัครใหม่ถี่ไหม"))
    els = [top("5 เรื่องที่ใช้คิดคะแนน", t0=0)]
    for i, (k, txt) in enumerate(rows):
        els.append(El(chalk(txt, 48, YELLOW if i == 0 else WHITE), 540, 420 + i * 82, c.kw(k)))
    els += [
        El(scaled(grade_bar(), 0.95), 540, 900, c.kw("เกรด"), anim="wipe"),
        El(chalk("ข้อมูล: เครดิตบูโร (ไทยรัฐ)", 28, CHALK, "Medium"), 540, 1015, c.kw("เกรด") + 0.3, sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("class"), els


q5 = q_scene(5, "ประวัติเสียแล้ว ทำยังไง?", "room_p", "worry")


def a5(c):
    return bg("living_i"), [
        top("เริ่มใหม่ได้", col=GREEN, fg=WHITE, t0=0),
        El(score_up(), 540, 960, c.kw("จ่าย"), anim="wipe"),
        El(g.pill("จ่ายตรงเวลา ต่อเนื่อง", bg=WHITE, size=56), 540, 740, c.kw("ตรงเวลา")),
        El(ch("girl", "happy", "down", scale=0.6), 160, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def a5_help(c):
    return bg("living_i"), [
        El(g.pill("หนี้เสียไม่เกิน ฿100,000", bg=YELLOW, size=56), 540, 760, c.kw("แสน")),
        El(g.label_text("เคยมีโครงการช่วยปิดหนี้ไว (รัฐ + แบงก์ชาติ)", 40, fill=BLACK, weight="SemiBold"), 540, 860, c.kw("โครงการ"), sfx=False),
        El(scaled(g.hotline("1213", "ถามโครงการแก้หนี้ แบงก์ชาติ", col=BLUE), 0.8), 540, 1040, c.kw("หนึ่ง", frac=0.6)),
        El(ch("officer", "smile", "wave", flip=True, scale=0.55), 940, 1270, 0.1, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_i"), [
        top("คุณเช็กหรือยัง?", t0=0),
        El(g.pill("เคยเช็กเครดิตบูโรตัวเองไหม?", bg=WHITE, size=48), 540, 760, c.kw("เช็ก")),
        El(ch("grandma", "smile", "down", scale=0.62), 340, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 560, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เช็กแล้ว ได้ AA!", size=40, tail="left"), 330, 930, t_c),
        El(g.bubble("ยังเลย", size=40, tail="right"), 790, 930, t_c + 0.4),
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


SCENES = {"hook": hook, "five_q": five_q, "q1": q1, "a1": a1, "q2": q2, "a2": a2, "q3": q3, "a3": a3, "q4": q4,
          "a4": a4, "q5": q5, "a5": a5, "a5_help": a5_help, "question": question, "follow": follow}
