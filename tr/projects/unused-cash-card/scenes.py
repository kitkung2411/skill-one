"""Scenes for มีบัตรกดเงินสดแต่ไม่ได้ใช้ (balance-scale format, chibi A4, board B2, soft edit, progress P3/L2, summary card)."""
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



# ---------------------------------------------------------------- rooms: earlier style, new furniture
import chibi

FLOOR_Y = 1180
CHALK = (240, 240, 235, 255)
CHALK_Y = (250, 220, 110, 255)
CHALK_P = (255, 170, 180, 255)
CHALK_G = (170, 240, 190, 255)
WOOD = (150, 100, 70, 255)
SOFT_BLUE = (90, 140, 210, 255)
ORANGE = (245, 150, 60, 255)


def scaled(im, s):
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)


def base_room(wall, floor, dx=-120):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-100, g.W + 300, 175):
            p.line([(x, FLOOR_Y), (x + dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


import math as _m


def bg_room_bed():  # pale lilac-grey wall bedroom corner: drawer cabinet with wallet, small lamp, framed photo
    im = base_room((236, 234, 242), (198, 150, 106))

    def draw(p):
        p.rect(700, 960, 1040, FLOOR_Y, fill=(230, 210, 180, 255), width=6)
        for y in (1030, 1100):
            p.line([(700, y), (1040, y)], width=5)
            p.rrect(845, y - 40, 895, y - 28, 5, fill=BLACK, outline=None)
        p.rrect(740, 920, 860, 962, 10, fill=(140, 90, 55, 255), width=5)
        p.line([(980, 960), (980, 880)], width=6)
        p.poly([(940, 880), (1020, 880), (1000, 830), (960, 830)], fill=(250, 220, 150, 255), width=5)
        p.rect(60, 250, 200, 340, fill=WHITE, width=6)
        p.rect(74, 264, 186, 326, fill=(200, 225, 180, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_g2():  # soft green living room: wide sofa left, side table + plant right
    im = base_room((228, 240, 230), (204, 156, 110))

    def draw(p):
        p.rrect(40, 1000, 520, FLOOR_Y, 26, fill=(240, 170, 110, 255), width=6)
        p.rrect(40, 940, 520, 1030, 24, fill=(250, 190, 130, 255), width=6)
        p.ellipse(860, 1060, 1020, 1100, fill=WOOD, width=5)
        p.line([(940, 1100), (940, FLOOR_Y)], fill=WOOD, width=10)
        p.rrect(905, 990, 975, 1062, 10, fill=(230, 160, 110, 255), width=5)
        p.ellipse(890, 900, 990, 1000, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_scale():  # board B2 with themed imagery: hanging balance scale, ATM, padlock, report sheet
    im = base_room((242, 236, 226), (190, 142, 98))

    def draw(p):  # imagery kept between the progress bar (y~200) and the board top (y330)
        p.line([(160, 236), (160, 250)], width=4)
        p.line([(100, 252), (220, 252)], width=7)
        for x in (100, 220):
            p.line([(x, 252), (x - 24, 296)], width=3); p.line([(x, 252), (x + 24, 296)], width=3)
            p.chord(x - 32, 280, x + 32, 316, 0, 180, fill=(250, 210, 90, 255), width=4)
        p.rrect(490, 236, 590, 326, 12, fill=(80, 90, 110, 255), width=5)
        p.rect(504, 248, 576, 286, fill=(150, 220, 200, 255), outline=None)
        p.rect(512, 300, 568, 310, fill=BLACK, outline=None)
        p.arc(736, 228, 784, 276, 180, 360, width=9)
        p.rrect(726, 252, 794, 318, 10, fill=YELLOW, width=5)
        p.circle(760, 285, 8, fill=BLACK, outline=None)
        chibi.board_b2(p)
        p.rect(880, 1090, 1020, FLOOR_Y, fill=WHITE, width=5)
        for k in range(4):
            p.line([(900, 1110 + k * 16), (1000, 1110 + k * 16)], fill=(160, 160, 170, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"dark": g.bg_dark, "class": bg_class_scale, "bed": bg_room_bed, "living": bg_living_g2}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=CHALK, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def fly(img, x, y, t0, dx=0, dy=0, **kw):
    e = El(img, x, y, t0, anim="fly", **kw)
    e.dx, e.dy = dx, dy
    return e


# ---------------------------------------------------------------- soft edit effects (user: smooth, easy on the eyes)
def fx(kind, t0, amt, dur=0.35):
    e = El(None, 0, 0, t0, anim="fx", sfx=False)
    e.kind, e.amt, e.dur_ = kind, amt, dur
    return e


def hit(t0, big=False):
    """soft push-in only: no shake, no flash."""
    return [fx("punch", t0, 0.03 if big else 0.02)]


def counter(x, y, t0, start, end, size, col, pre="฿", post="", cdur=1.1, n=26, stroke=0, stroke_fill=BLACK):
    frames = []
    for i in range(n + 1):
        f = 1 - (1 - i / n) ** 3
        v = round(start + (end - start) * f)
        frames.append(g.label_text(f"{pre}{v:,}{post}", size, fill=col, stroke=stroke, stroke_fill=stroke_fill))
    e = El(frames[-1], x, y, t0, anim="count")
    e.frames, e.cdur = frames, cdur
    return e


def person(kind, expr="smile", pose="down", flip=False, s=0.8):
    return ch(kind, expr, pose, flip, s)



# ---------------------------------------------------------------- props
CASH = (240, 140, 60, 255)


@lru_cache(maxsize=None)
def cash_card(dusty=False, s=1.0):
    w, h = 460, 290

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 30, fill=CASH, width=7)
        p.rrect(40, 100, 120, 160, 10, fill=(235, 200, 90, 255), width=5)
        p.text(w / 2 + 40, 70, "บัตรกดเงินสด", 44, fill=WHITE)
        p.text(w / 2, 225, "1234  5678  9012", 34, fill=WHITE, weight="SemiBold")
        if dusty:
            for x, y in ((300, 130), (360, 170), (200, 200), (390, 110)):
                p.circle(x, y, 18, fill=(210, 200, 190, 200), outline=None)
            p.line([(w - 6, 6), (w - 90, 90)], fill=(230, 230, 230, 255), width=3)
            p.line([(w - 6, 50), (w - 60, 60)], fill=(230, 230, 230, 255), width=3)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


@lru_cache(maxsize=None)
def balance(tilt=0.0, left="", right="", s=1.0):
    """balance scale; tilt>0 = left pan down (cons heavier)."""
    w, h = 760, 560
    cx, cy, L = w / 2, 120, 300
    a = _m.radians(tilt)

    def d(p):
        p.poly([(cx - 110, h - 20), (cx + 110, h - 20), (cx + 40, h - 60), (cx - 40, h - 60)], fill=WOOD, width=6)
        p.line([(cx, h - 60), (cx, cy)], fill=(150, 110, 70, 255), width=16)
        lx, ly = cx - L * _m.cos(a), cy + L * _m.sin(a)
        rx, ry = cx + L * _m.cos(a), cy - L * _m.sin(a)
        p.line([(lx, ly), (rx, ry)], fill=(120, 90, 60, 255), width=16)
        p.circle(cx, cy, 20, fill=YELLOW, width=5)
        for x, y, lab, col in ((lx, ly, left, (255, 170, 170, 255)), (rx, ry, right, (170, 240, 190, 255))):
            p.line([(x, y), (x - 70, y + 140)], width=4); p.line([(x, y), (x + 70, y + 140)], width=4)
            p.chord(x - 110, y + 90, x + 110, y + 190, 0, 180, fill=col, width=6)
            if lab:
                p.text(x, y + 160, lab, 40, fill=BLACK)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


def slots(filled, w=760):
    h = 230

    def d(p):
        for i in range(3):
            x = 20 + i * 250
            p.rrect(x, 30, x + 220, 170, 22, fill=(60, 64, 70, 255), outline=CHALK, width=5)
            p.text(x + 110, 200, f"เจ้าที่ {i + 1}", 34, fill=CHALK)
    return g.sprite(w, h, d)


def house():
    def d(p):
        p.poly([(10, 130), (150, 20), (290, 130)], fill=(235, 110, 90, 255), width=6)
        p.rect(40, 130, 260, 300, fill=(250, 240, 220, 255), width=6)
        p.rect(120, 200, 180, 300, fill=(150, 100, 70, 255), width=5)
        p.rect(60, 160, 105, 200, fill=(150, 200, 240, 255), width=4)
    return g.sprite(300, 310, d)


def report():
    w, h = 440, 400
    rows = (("สินเชื่อบ้าน", "ขอใหม่"), ("บัตรกดเงินสด", "วงเงิน ฿40,000"), ("ยอดใช้", "฿0"))

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 18, fill=WHITE, width=6)
        p.rect(6, 6, w - 6, 80, fill=NAVY, width=6)
        p.text(w / 2, 44, "รายงานเครดิตบูโร", 40, fill=WHITE)
        for i, (a, b) in enumerate(rows):
            y = 130 + i * 90
            if i == 1:
                p.rrect(20, y - 34, w - 20, y + 34, 12, fill=(255, 236, 140, 255), outline=None)
            p.text(130, y, a, 32, fill=BLACK, weight="SemiBold")
            p.text(320, y, b, 32, fill=BLACK)
        p.text(w / 2, h - 30, "(ภาพจำลอง)", 26, fill=GREY, weight="Medium")
    return g.sprite(w, h, d)


def fee_slip():
    w, h = 380, 300

    def d(p):
        p.rect(6, 6, w - 6, h - 6, fill=WHITE, width=6)
        p.text(w / 2, 60, "ใบแจ้งยอด", 44, fill=NAVY)
        p.line([(30, 100), (w - 30, 100)], fill=GREY, width=3)
        p.text(w / 2, 150, "ค่าธรรมเนียมรายปี", 36, fill=BLACK, weight="SemiBold")
        p.text(w / 2, 220, "฿ ???", 60, fill=RED)
    return g.sprite(w, h, d)


def thief_hand():
    def d(p):
        p.rrect(20, 60, 140, 160, 40, fill=(70, 70, 80, 255), width=6)
        for k in range(4):
            p.rrect(30 + k * 28, 20, 52 + k * 28, 80, 10, fill=(70, 70, 80, 255), width=5)
        p.rrect(140, 90, 260, 130, 14, fill=(50, 50, 60, 255), width=5)
    return g.sprite(280, 180, d)


def meter(frac=0.0):
    w, h = 760, 120

    def d(p):
        p.rrect(4, 20, w - 4, 100, 30, fill=(70, 74, 80, 255), width=5)
        if frac > 0:
            p.rrect(4, 20, 4 + (w - 8) * frac, 100, 30, fill=(250, 200, 60, 255), width=5)
        p.text(w / 2, 60, "ยอดใช้ 0% ของวงเงิน", 40, fill=CHALK)
    return g.sprite(w, h, d)


def shield():
    def d(p):
        p.poly([(110, 10), (200, 40), (190, 140), (110, 210), (30, 140), (20, 40)], fill=(90, 190, 120, 255), width=6)
        p.line([(70, 110), (100, 140), (155, 80)], fill=WHITE, width=14)
    return g.sprite(220, 220, d)


def camera_icon():
    def d(p):
        p.rrect(10, 40, 150, 130, 18, fill=(60, 64, 80, 255), width=5)
        p.rect(50, 24, 100, 44, fill=(60, 64, 80, 255), width=4)
        p.circle(80, 86, 28, fill=(150, 200, 240, 255), width=5)
    return g.sprite(160, 140, d)


def summary_card():
    w, h = 920, 860
    rows = (("✓", "ไม่ทำให้คะแนนเครดิตเสีย", (90, 190, 120, 255)),
            ("!", "กินโควตา (นับเป็น 1 เจ้า)", (240, 110, 110, 255)),
            ("!", "บางบัตรมีค่าธรรมเนียมรายปี", (240, 110, 110, 255)),
            ("!", "บัตรหาย เสี่ยงโดนเอาไปกด", (240, 110, 110, 255)))

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 40, fill=WHITE, width=8)
        p.rrect(6, 6, w - 6, 150, 40, fill=NAVY, width=8)
        p.rect(6, 100, w - 6, 150, fill=NAVY, outline=None)
        p.text(w / 2, 80, "สรุป: บัตรกดเงินสดที่ไม่ได้ใช้", 52, fill=WHITE)
        for i, (ic, t, col) in enumerate(rows):
            y = 230 + i * 130
            p.circle(110, y, 40, fill=col, width=5)
            if ic == "✓":
                p.line([(90, y), (106, y + 18), (134, y - 18)], fill=WHITE, width=10)
            else:
                p.text(110, y + 2, "!", 56, fill=WHITE)
            p.text(510, y, t, 46, fill=BLACK)
        p.rrect(200, h - 130, w - 200, h - 40, 40, fill=YELLOW, width=6)
        p.text(w / 2 + 40, h - 85, "แคปเก็บไว้", 52, fill=BLACK)
    return g.sprite(w, h, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_no = c.kw("แปล")
    return bg("dark"), [
        # first frame: big text immediately (user request #1)
        El(g.label_text("ไม่ใช้ =", 150, fill=WHITE, stroke=12), 540, 420, 0, anim="none", sfx=False),
        El(g.label_text("ไม่เสียอะไร?", 150, fill=YELLOW, stroke=12), 540, 600, 0, anim="none", sfx=False),
        El(cash_card(dusty=True, s=0.9), 540, 880, 0, anim="none", bob=4, sfx=False),
        El(g.pill("ไม่เคยกดเลยสักบาท", bg=WHITE, size=50), 540, 1080, c.kw("กด", 1), t_no),
        El(g.stamp("มีผลนะ!", size=96), 540, 1190, t_no),
        *hit(t_no),
    ]


def scale(c):
    return bg("bed"), [
        top("ชั่งดู: ได้ หรือ เสีย?", t0=0),
        El(balance(0, "เสีย", "ได้"), 540, 680, c.kw("ชั่ง")),
        El(person("boy", "think", "think", s=0.85), 230, 1000, 0, anim="none", bob=3, sfx=False),
    ]


def d1(c):
    t3 = c.kw("สาม", 1)
    return bg("class"), [
        *header(1, "กินโควตาสินเชื่อ", col=(255, 170, 170, 255)),
        El(chalk("รายได้ต่ำกว่า ฿30,000", 54, CHALK), 540, 450, c.kw("รายได้")),
        El(slots(1), 540, 610, t3),
        El(cash_card(dusty=True, s=0.42), 290, 595, c.kw("นับ"), sfx=True),
        El(chalk("ไม่เกิน 3 เจ้า / วงเงินไม่เกิน 1.5 เท่าของรายได้", 40, CHALK_Y), 540, 800, c.kw("เท่าครึ่ง")),
        El(g.pill("ไม่ได้ใช้ ก็นับ 1 เจ้า", bg=CHALK_P, fg=BLACK, size=52), 540, 920, c.kw("นับ")),
        El(chalk("ที่มา: เกณฑ์ ธปท. สินเชื่อส่วนบุคคลภายใต้การกำกับ", 30, CHALK, "Medium"), 540, 1010, c.kw("นับ") + 0.3, sfx=False),
        *hit(c.kw("นับ")),
        El(person("boy", "worry", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def d2(c):
    return bg("class"), [
        *header(2, "ตอนกู้ก้อนใหญ่", col=(255, 170, 170, 255)),
        El(scaled(house(), 0.9), 250, 640, c.kw("บ้าน")),
        El(report(), 700, 650, c.kw("เครดิตบูโร")),
        El(chalk("บางที่อาจมองว่า", 44, CHALK), 540, 900, c.kw("มองว่า")),
        El(chalk("วงเงิน = หนี้ที่เกิดได้ทุกเมื่อ", 56, CHALK_P), 540, 980, c.kw("ทุกเมื่อ")),
        El(person("boy", "worry", "think", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def d3(c):
    t_lost = c.kw("หาย")
    return bg("class"), [
        *header(3, "ค่าธรรมเนียม / บัตรหาย", col=(255, 170, 170, 255)),
        El(fee_slip(), 290, 620, c.kw("ค่าธรรมเนียม")),
        El(chalk("บางบัตร", 40, CHALK_Y), 290, 800, c.kw("ค่าธรรมเนียม") + 0.2, sfx=False),
        El(cash_card(s=0.55), 760, 600, t_lost),
        fly(thief_hand(), 780, 800, c.kw("คนอื่น"), dx=500),
        El(chalk("บัตรหาย เสี่ยงโดนเอาไปกด", 52, CHALK_P), 540, 970, c.kw("กด")),
        El(person("boy", "shock", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def pro(c):
    return bg("class"), [
        top("แต่ก็มีข้อดี", col=GREEN, fg=WHITE, t0=0),
        El(chalk("เครดิตบูโรดู ยอดใช้เทียบวงเงิน", 50, CHALK), 540, 450, c.kw("เทียบ")),
        El(meter(0.0), 540, 590, c.kw("วงเงิน")),
        El(g.pill("ไม่ได้ทำให้คะแนนเสีย", bg=GREEN, fg=WHITE, size=56), 540, 730, c.kw("คะแนน")),
        El(shield(), 300, 900, c.kw("สำรอง")),
        El(chalk("สำรองตอนฉุกเฉิน", 56, CHALK_G), 650, 900, c.kw("ฉุกเฉิน")),
        El(person("boy", "happy", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def todo(c):
    t_close, t_keep = c.kw("ปิด"), c.kw("เก็บ", 1)
    return bg("bed"), [
        top("ควรทำยังไง?", col=GREEN, fg=WHITE, t0=0),
        fly(g.pill("จะกู้ก้อนใหญ่ / มีค่าธรรมเนียม", bg=WHITE, size=46), 540, 440, c.kw("ก้อน"), dx=-700),
        El(g.stamp("ปิดไปเลย", size=70, angle=-4), 540, 550, t_close),
        fly(g.pill("ไม่มีค่าธรรมเนียม + อยากเก็บ", bg=WHITE, size=46), 540, 690, t_keep, dx=700),
        El(g.pill("เก็บได้", bg=GREEN, fg=WHITE, size=56), 540, 790, c.kw("ได้", after=t_keep)),
        El(g.pill("เช็กสเตทเมนต์ทุกเดือน", bg=YELLOW, size=46), 560, 890, c.kw("สเตทเมนต์")),
        El(g.pill("เก็บบัตรให้ดี", bg=YELLOW, size=46), 560, 980, c.kw("บัตร", after=c.kw("สเตทเมนต์"))),
        El(person("boy", "smile", "point", s=0.7), 150, 1100, 0, anim="none", bob=3, sfx=False),
    ]


def summary(c):
    # summary card before the closing question (user request #2)
    return bg("living"), [
        El(summary_card(), 540, 720, 0.05),
        El(camera_icon(), 870, 1060, c.kw("หาย"), bob=4),
    ]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณมีบัตรไม่ได้ใช้กี่ใบ?", t0=0),
        El(cash_card(dusty=True, s=0.5), 540, 560, c.kw("บัตร")),
        El(person("girl", "smile", "phone", s=0.72), 300, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "smile", "wave", s=0.72), 540, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("grandma", "smile", "down", s=0.72), 780, 1060, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("2 ใบ!", size=44, tail="left"), 300, 820, t_c),
        El(g.bubble("ปิดไปแล้ว", size=42, tail="right"), 790, 820, t_c + 0.4),
    ]


SCENES = {f.__name__: f for f in [hook, scale, d1, d2, d3, pro, todo, summary, ask]}
