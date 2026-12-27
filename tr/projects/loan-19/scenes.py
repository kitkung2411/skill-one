"""Scenes for กู้ 100,000 ดอก 19% (receipt line-by-line format)."""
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
FLOOR_Y = 1180
CHALK = (220, 230, 225, 255)
CHALK_RED = (255, 170, 170, 255)
CHALK_GREEN = (170, 240, 190, 255)
WOOD = (150, 100, 70, 255)
PAPER = (255, 252, 240, 255)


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


def bg_room_d():  # pale aqua wall: filing cabinet left, potted palm right, wall shelf
    im = base_room((222, 238, 236), (194, 146, 102))

    def draw(p):
        p.rect(40, 880, 230, FLOOR_Y, fill=(180, 190, 200, 255), width=6)
        for y in (950, 1040, 1120):
            p.line([(40, y), (230, y)], width=5)
            p.rrect(110, y - 40, 160, y - 26, 5, fill=BLACK, outline=None)
        p.rrect(900, 1070, 1010, FLOOR_Y, 14, fill=(230, 160, 110, 255), width=5)
        for ang in (-60, -20, 20, 60):
            import math
            x2, y2 = 955 + 120 * math.sin(math.radians(ang)), 1070 - 160 * math.cos(math.radians(ang))
            p.line([(955, 1070), (x2, y2)], fill=(80, 165, 95, 255), width=22)
        p.rect(400, 470, 700, 490, fill=WOOD, width=5)
        for i, col in enumerate(((240, 200, 90, 255), (230, 120, 110, 255), (120, 180, 220, 255))):
            p.rect(430 + i * 90, 380 + (i % 2) * 20, 490 + i * 90, 470, fill=col, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_s():  # soft yellow living room: L-shaped sofa, round side table, frame
    im = base_room((248, 240, 210), (204, 156, 110))

    def draw(p):
        p.rrect(620, 1000, 1070, FLOOR_Y, 24, fill=(110, 160, 140, 255), width=6)
        p.rrect(620, 940, 1070, 1030, 22, fill=(130, 180, 160, 255), width=6)
        p.ellipse(60, 1060, 220, 1100, fill=WOOD, width=5)
        p.line([(140, 1100), (140, FLOOR_Y)], fill=WOOD, width=10)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_r():  # same chalkboard; abacus-ish counter + paper roll on the right
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.rrect(850, 220, 990, 322, 12, fill=(80, 90, 110, 255), width=6)
        for r in range(3):
            for k in range(3):
                p.rect(868 + k * 40, 240 + r * 26, 896 + k * 40, 258 + r * 26, fill=WHITE, width=2)
        p.circle(170, 280, 40, fill=WHITE, width=6)
        p.circle(170, 280, 14, fill=(200, 200, 205, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_r, "room_d": bg_room_d,
       "living_s": bg_living_s}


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


# ---------------------------------------------------------------- props
def receipt_head(w=640):
    h = 170

    def d(p):
        p.rect(6, 6, w - 6, h, fill=PAPER, width=6)
        p.text(w / 2, 60, "ใบเสร็จเงินกู้", 54, fill=BLACK)
        p.text(w / 2, 120, "เงินต้น ฿100,000  ดอก 19%/ปี", 36, fill=GREY, weight="SemiBold")
    return g.sprite(w, h + 6, d)


def receipt_line(label, value, col=BLACK, w=640, h=110):
    def d(p):
        p.rect(6, 0, w - 6, h, fill=PAPER, outline=None)
        p.line([(6, 0), (6, h)], width=6)
        p.line([(w - 6, 0), (w - 6, h)], width=6)
        for x in range(30, w - 30, 28):
            p.line([(x, 6), (x + 14, 6)], fill=(190, 190, 200, 255), width=3)
        p.text(200, h / 2 + 4, label, 40, fill=BLACK, weight="SemiBold")
        p.text(w - 160, h / 2 + 4, value, 46, fill=col)
    return g.sprite(w, h, d)


def receipt_tail(w=640):
    def d(p):
        pts = [(6, 0)]
        for i, x in enumerate(range(6, w, 32)):
            pts.append((x, 0 if i % 2 == 0 else 26))
        pts += [(w - 6, 0)]
        p.poly(pts, fill=PAPER, width=5)
    return g.sprite(w, 34, d)


def receipt(rows, upto, t_list, x=540, y0=440):
    """rows: [(label,value,col)], show first `upto` already, others pop at t_list."""
    els = [El(receipt_head(), x, y0, 0, anim="none", sfx=False)]
    y = y0 + 88 + 55
    for i, (lab, val, col) in enumerate(rows):
        t0 = 0 if i < upto else t_list[i - upto]
        els.append(El(receipt_line(lab, val, col), x, y, t0, anim="wipe" if t0 > 0 else "none", sfx=t0 > 0))
        y += 110
    els.append(El(receipt_tail(), x, y - 55 + 17, 0, anim="none", sfx=False))
    return els


def schedule_sheet():
    w, h = 520, 600
    rows = ["งวด 1   ฿3,666", "งวด 2   ฿3,666", "งวด 3   ฿3,666", "...", "รวม  ฿131,962"]

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 18, fill=WHITE, width=6)
        p.text(w / 2, 70, "ตารางผ่อน", 50, fill=NAVY)
        for i, r in enumerate(rows):
            y = 170 + i * 85
            if i == 4:
                p.rrect(30, y - 34, w - 30, y + 34, 12, fill=(255, 236, 140, 255), outline=None)
            p.text(w / 2, y, r, 42, fill=BLACK, weight="SemiBold")
    return g.sprite(w, h, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t1, t2 = c.kw("สอง"), c.kw("เจ็ด")
    return bg("dark"), [
        El(g.label_text("กู้ ฿100,000 ดอก 19%", 92, fill=YELLOW, stroke=12), 540, 300, 0, anim="none", sfx=False),
        El(ch("girl", "smile", "down", scale=0.85), 300, 760, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "worry", "down", flip=True, scale=0.85), 780, 760, 0, anim="none", bob=3, sfx=False),
        El(g.pill("ดอก ฿32,000", bg=GREEN, fg=WHITE, size=60), 300, 1020, t1),
        El(g.pill("ดอก ฿57,000", bg=RED, fg=WHITE, size=60), 780, 1020, t2, shake=3),
        El(g.label_text("ทำไม?", 110, fill=WHITE, stroke=10), 540, 470, t2 + 0.4),
    ]


def receipt_open(c):
    return bg("room_d"), [
        top("อ่านใบเสร็จทีละบรรทัด", t0=0),
        fly(receipt_head(), 540, 520, c.kw("ใบเสร็จ"), dy=-600),
        El(receipt_tail(), 540, 625, c.kw("ใบเสร็จ"), sfx=False),
        El(g.magnifier(), 780, 700, c.kw("ไหน"), bob=6),
        El(ch("girl", "worry", "think", scale=0.62), 320, 1180, 0, anim="none", bob=3, sfx=False),
    ]


L1 = ("ลดต้นลดดอก 3 ปี", "฿3,666/ด.", BLACK)


def line1(c):
    return bg("class"), [
        *receipt([L1], 0, [c.kw("ลด")]),
        El(chalk("ดอกคิดจากเงินต้นที่เหลือ", 52, CHALK_GREEN), 540, 800, c.kw("ผ่อน")),
        El(chalk("จ่ายไปเรื่อยๆ ดอกก็ลดลง", 44, CHALK, "Medium"), 540, 880, c.kw("งวด"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def line1_total(c):
    rows = [L1, ("รวมจ่าย", "฿131,962", BLACK), ("ดอกเบี้ย", "฿31,962", RED)]
    return bg("class"), [
        *receipt(rows, 1, [c.kw("รวม"), c.kw("ดอกเบี้ย")]),
        El(chalk("(ประมาณ ไม่รวมค่าธรรมเนียม)", 36, CHALK, "Medium"), 540, 940, c.kw("ดอกเบี้ย") + 0.3, sfx=False),
        El(ch("boy", "worry", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def line2(c):
    t5 = c.kw("ห้า")
    return bg("class"), [
        top("ยิ่งผ่อนนาน ยิ่งเสียเยอะ", col=(255, 170, 170, 255), t0=0),
        El(chalk("ผ่อน", 44, CHALK, "Medium"), 220, 470, 0.1, sfx=False),
        El(chalk("งวด/เดือน", 44, CHALK, "Medium"), 520, 470, 0.1, sfx=False),
        El(chalk("ดอกรวม", 44, CHALK, "Medium"), 820, 470, 0.1, sfx=False),
        El(chalk("1 ปี", 60), 220, 570, c.kw("หนึ่ง")),
        El(chalk("฿9,216", 60), 520, 570, c.kw("หนึ่ง") + 0.1, sfx=False),
        El(chalk("฿10,588", 60, CHALK_GREEN), 820, 570, c.kw("หมื่น")),
        El(chalk("3 ปี", 60), 220, 670, c.kw("หมื่น") + 0.3, sfx=False),
        El(chalk("฿3,666", 60), 520, 670, c.kw("หมื่น") + 0.3, sfx=False),
        El(chalk("฿31,962", 60, YELLOW), 820, 670, c.kw("หมื่น") + 0.4, sfx=False),
        El(chalk("5 ปี", 60), 220, 770, t5),
        El(chalk("฿2,594", 60), 520, 770, c.kw("เบา")),
        El(chalk("฿55,643", 72, CHALK_RED), 820, 775, c.kw("พุ่ง"), shake=2),
        El(chalk("งวดเบา ≠ ถูก", 70, YELLOW), 540, 930, c.kw("พุ่ง") + 0.5),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def line3(c):
    return bg("room_d"), [
        top("ระวัง! ดอกคงที่ (Flat Rate)", col=RED, fg=WHITE, t0=0),
        El(g.stamp("ดอกคงที่ 19%", size=80), 540, 620, c.kw("คงที่")),
        El(g.pill("คิดจากเงินต้นเต็ม ฿100,000", bg=WHITE, size=52), 540, 800, c.kw("เต็ม")),
        El(g.pill("ทุกปี แม้จ่ายไปแล้ว", bg=YELLOW, size=52), 540, 920, c.kw("ทุกปี")),
        El(ch("officer", "smile", "point", flip=True, scale=0.62), 820, 1180, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "worry", "think", scale=0.62), 300, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def line3_total(c):
    rows = [L1[:2] + (GREEN,), ("ดอกลดต้นลดดอก", "฿31,962", GREEN), ("ดอกคงที่ 3 ปี", "฿57,000", RED)]
    return bg("class"), [
        *receipt(rows[1:], 1, [c.kw("เจ็ด")]),
        El(chalk("เทียบเท่าดอกจริง ~32% / ปี", 64, CHALK_RED), 540, 780, c.kw("สิบสอง")),
        El(chalk("(ผ่อน 3 ปี งวดละ ฿4,361)", 38, CHALK, "Medium"), 540, 870, c.kw("สิบสอง") + 0.3, sfx=False),
        El(ch("boy", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def line4(c):
    t_save = c.kw("ลดลง")
    return bg("class"), [
        top("ข่าวดี: โปะเพิ่ม", col=GREEN, fg=WHITE, t0=0),
        El(chalk("โปะเพิ่ม ฿1,000 / เดือน", 70), 540, 480, c.kw("โปะ")),
        El(chalk("36 งวด → 27 งวด", 80, YELLOW), 540, 620, c.kw("จบ")),
        El(chalk("จบเร็วขึ้น 9 เดือน", 50, CHALK), 540, 710, c.kw("เดือน", 1), sfx=False),
        El(chalk("ดอกลด ~฿8,800", 110, CHALK_GREEN), 540, 860, t_save),
        El(ch("girl", "happy", "up", scale=0.6), 140, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def before_sign(c):
    return bg("living_s"), [
        top("ก่อนเซ็น", t0=0),
        El(g.pill("1. ดอกแบบไหน?", bg=WHITE, size=50), 330, 480, c.kw("ดอก")),
        El(g.pill("2. ขอตารางผ่อน", bg=WHITE, size=50), 330, 600, c.kw("ตาราง")),
        El(g.pill("3. ดูยอดรวม", bg=YELLOW, size=50), 330, 720, c.kw("ยอดรวม")),
        El(scaled(schedule_sheet(), 0.8), 800, 640, c.kw("ตาราง"), sfx=False),
        El(g.xmark(44), 470, 850, c.kw("ค่างวด")),
        El(g.pill("ไม่ใช่ดูแค่ค่างวด", bg=RED, fg=WHITE, size=46), 720, 850, c.kw("ค่างวด"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 300, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def cap(c):
    t_h = c.kw("โทร")
    return bg("class"), [
        top("เพดานดอกเบี้ย", t0=0),
        El(chalk("สินเชื่อส่วนบุคคลที่แบงก์ชาติกำกับ", 50), 540, 450, c.kw("แบงก์ชาติ")),
        El(chalk("ดอก + ค่าธรรมเนียม ≤ 25% / ปี", 56, YELLOW), 540, 560, c.kw("ยี่สิบห้า")),
        El(chalk("ที่มา: ธปท.", 34, CHALK, "Medium"), 540, 640, c.kw("ยี่สิบห้า") + 0.3, sfx=False),
        El(scaled(g.hotline("1213", "ศูนย์คุ้มครองฯ แบงก์ชาติ"), 0.85), 540, 850, t_h),
        El(ch("girl", "smile", "phone", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_s"), [
        top("หนี้คุณดอกแบบไหน?", t0=0),
        El(g.pill("ลดต้นลดดอก หรือ ดอกคงที่?", bg=WHITE, size=50), 540, 720, c.kw("แบบ")),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ไม่เคยเช็กเลย!", size=42, tail="left"), 310, 900, t_c),
        El(g.bubble("ลดต้นลดดอก", size=42, tail="right"), 790, 900, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, receipt_open, line1, line1_total, line2, line3, line3_total, line4,
                                  before_sign, cap, ask, follow]}
