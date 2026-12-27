"""Scenes for หนี้บัตร 50,000 จ่ายขั้นต่ำ (two-runner race format, chibi A4, board B2, soft edit, ring R9+R15, summary card)."""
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


def bg_room_sport():  # pale sky wall: trophy shelf, sneaker rack, wall clock (top-right kept clear for the ring)
    im = base_room((226, 236, 246), (196, 148, 104))

    def draw(p):
        p.rect(80, 520, 420, 545, fill=WOOD, width=5)
        for i, x in enumerate((130, 230, 330)):
            col = (250, 200, 60, 255) if i != 1 else (200, 205, 215, 255)
            p.chord(x - 34, 440, x + 34, 500, 0, 180, fill=col, width=4)
            p.rect(x - 8, 470, x + 8, 505, fill=col, width=3)
            p.rect(x - 24, 505, x + 24, 520, fill=WOOD, width=3)
        p.rect(760, 1060, 1050, FLOOR_Y, fill=(230, 210, 180, 255), width=6)
        for x, col in ((800, (240, 90, 90, 255)), (900, (90, 140, 210, 255)), (990, (120, 200, 120, 255))):
            p.rrect(x - 36, 1110, x + 36, 1150, 14, fill=col, width=4)
            p.rect(x - 36, 1142, x + 36, 1152, fill=WHITE, outline=None)
        p.circle(620, 470, 46, fill=WHITE, width=6)
        p.line([(620, 470), (620, 440)], width=5); p.line([(620, 470), (644, 482)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_r():  # warm living room: bookshelf right, beanbag left
    im = base_room((248, 236, 222), (204, 156, 110))

    def draw(p):
        p.rect(800, 880, 1050, FLOOR_Y, fill=WOOD, width=6)
        for y in (960, 1040, 1120):
            p.line([(800, y), (1050, y)], width=5)
        for r, y in enumerate((960, 1040, 1120)):
            for k in range(4):
                col = [(220, 90, 90, 255), (90, 140, 210, 255), (240, 190, 80, 255), (110, 180, 120, 255)][(k + r) % 4]
                p.rect(820 + k * 52, y - 70 + (k % 2) * 8, 858 + k * 52, y, fill=col, width=3)
        p.ellipse(40, 1060, 300, FLOOR_Y + 30, fill=(110, 170, 210, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_race():  # board B2; finish-line chequered strip, stopwatch, sneakers (top-right kept clear)
    im = base_room((242, 236, 226), (190, 142, 98))

    def draw(p):
        for k in range(14):
            for r in range(2):
                col = BLACK if (k + r) % 2 == 0 else WHITE
                p.rect(60 + k * 50, 250 + r * 25, 110 + k * 50, 275 + r * 25, fill=col, outline=None)
        p.rect(60, 250, 760, 300, fill=None, width=4)
        chibi.board_b2(p)
        p.circle(960, 1120, 50, fill=WHITE, width=6)
        p.rect(950, 1056, 970, 1072, fill=BLACK, outline=None)
        p.line([(960, 1120), (960, 1086)], fill=RED, width=5)
        p.rrect(860, FLOOR_Y - 40, 940, FLOOR_Y, 16, fill=(240, 90, 90, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"dark": g.bg_dark, "class": bg_class_race, "room": bg_room_sport, "living": bg_living_r}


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
SLOW = (240, 140, 60, 255)   # minimum-payer lane colour
FAST = (90, 190, 120, 255)   # fixed-payer lane colour


def head_icon(kind, expr="smile", size=110):
    im = ch(kind, expr, "down", False, 1.0).crop((30, 110, 310, 390))
    return im.resize((size, size), Image.LANCZOS)


def lanes(fs, fm, w=880, labels=("จ่ายขั้นต่ำ", "จ่ายเท่าเดิม")):
    """two lanes; fs/fm = progress 0..1 of the slow (min) and fast (fixed) runner."""
    h = 330

    def d(p):
        for i, (lab, col) in enumerate(zip(labels, (SLOW, FAST))):
            y = 70 + i * 150
            p.rrect(10, y, w - 10, y + 110, 20, fill=(60, 64, 70, 255), width=5)
            for x in range(60, w - 120, 70):
                p.rect(x, y + 50, x + 34, y + 60, fill=(150, 150, 155, 255), outline=None)
            p.rrect(20, y - 50, 260, y - 6, 14, fill=col, width=4)
            p.text(140, y - 28, lab, 32, fill=WHITE)
        p.line([(w - 90, 50), (w - 90, 310)], fill=WHITE, width=8)
        p.text(w - 50, 40, "หนี้หมด", 30, fill=CHALK_Y)
    im = g.sprite(w, h, d)
    for i, (f, kind, expr) in enumerate(((fs, "girl", "worry" if fs < 1 else "happy"), (fm, "boy", "happy"))):
        hd = head_icon(kind, expr, 96)
        x = int(30 + (w - 200) * max(0, min(1, f)))
        im.alpha_composite(hd, (x, 70 + i * 150 + 7))
    return im


def pay_split(w=820):
    h = 150

    def d(p):
        tot = 4053
        wi = (w - 20) * 667 / tot
        p.rrect(10, 30, w - 10, 110, 20, fill=FAST, width=5)
        p.rrect(10, 30, 10 + wi, 110, 20, fill=(240, 100, 100, 255), width=5)
        p.text(10 + wi / 2, 70, "ดอก", 30, fill=WHITE)
        p.text(10 + wi + (w - 20 - wi) / 2, 70, "ตัดเงินต้น ~฿3,390", 34, fill=WHITE)
        p.text(10 + wi / 2, 135, "~฿667", 28, fill=CHALK_P)
    return g.sprite(w, h, d)


def pay_bars():
    vals = ((1, 4053), (12, 1874), (24, 808), (36, 500), (44, 500))
    w, h = 860, 380

    def d(p):
        for i, (m, v) in enumerate(vals):
            x = 60 + i * 165
            hh = 280 * v / 4053
            p.rrect(x, 300 - hh, x + 110, 300, 14, fill=SLOW, width=5)
            p.text(x + 55, 300 - hh - 24, f"฿{v:,}", 28, fill=CHALK)
            p.text(x + 55, 336, f"เดือน {m}", 28, fill=CHALK)
    return g.sprite(w, h, d)


def loop_arrow():
    def d(p):
        p.arc(20, 20, 280, 280, 40, 340, fill=(240, 100, 100, 255), width=18)
        p.poly([(250, 70), (290, 120), (220, 125)], fill=(240, 100, 100, 255), outline=None)
    return g.sprite(300, 300, d)


def credit_card_icon(s=1.0):
    w, h = 300, 190

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 22, fill=(90, 140, 210, 255), width=6)
        p.rrect(30, 60, 90, 105, 8, fill=(235, 200, 90, 255), width=4)
        p.text(w / 2 + 30, 40, "บัตรเครดิต", 30, fill=WHITE)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


def summary_card():
    w, h = 920, 860
    rows = (("!", "ขั้นต่ำคิดจากยอดที่เหลือ ลดลงทุกเดือน", (240, 110, 110, 255)),
            ("!", "จ่ายขั้นต่ำ: 44 เดือน ดอก ~฿9,200", (240, 110, 110, 255)),
            ("✓", "จ่ายเท่าเดิม ฿4,000: 14 เดือน ดอก ~฿5,000", (90, 190, 120, 255)),
            ("✓", "ล็อกยอดจ่าย + หยุดรูดเพิ่ม", (90, 190, 120, 255)))

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 40, fill=WHITE, width=8)
        p.rrect(6, 6, w - 6, 150, 40, fill=NAVY, width=8)
        p.rect(6, 100, w - 6, 150, fill=NAVY, outline=None)
        p.text(w / 2, 80, "สรุป: หนี้บัตร ฿50,000", 54, fill=WHITE)
        for i, (ic, t, col) in enumerate(rows):
            y = 230 + i * 130
            p.circle(100, y, 40, fill=col, width=5)
            if ic == "✓":
                p.line([(80, y), (96, y + 18), (124, y - 18)], fill=WHITE, width=10)
            else:
                p.text(100, y + 2, "!", 56, fill=WHITE)
            p.text(535, y, t, 36, fill=BLACK)
        p.rrect(200, h - 130, w - 200, h - 40, 40, fill=YELLOW, width=6)
        p.text(w / 2, h - 85, "แคปเก็บไว้", 52, fill=BLACK)
    return g.sprite(w, h, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t4, t1 = c.kw("สี่"), c.kw("ปี", 1)
    return bg("dark"), [
        # first frame: big text immediately
        El(g.label_text("หนี้บัตร ฿50,000", 120, fill=WHITE, stroke=12), 540, 430, 0, anim="none", sfx=False),
        El(g.label_text("จ่ายขั้นต่ำ = กี่ปี?", 120, fill=YELLOW, stroke=12), 540, 600, 0, anim="none", sfx=False),
        El(credit_card_icon(1.1), 540, 830, 0, anim="none", bob=4, sfx=False),
        El(g.pill("จ่ายขั้นต่ำ: เกือบ 4 ปี", bg=SLOW, fg=WHITE, size=58), 540, 1030, t4),
        El(g.pill("จ่ายเท่าเดิม: ปีกว่า", bg=FAST, fg=WHITE, size=58), 540, 1150, t1),
        *hit(t4),
    ]


def race(c):
    return bg("class"), [
        top("แข่งวิ่งไปเส้นชัย หนี้หมด", t0=0),
        El(chalk("หนี้ ฿50,000 เท่ากัน", 60, CHALK), 540, 430, c.kw("หมื่น")),
        El(lanes(0, 0), 540, 720, c.kw("วิ่งแข่ง")),
        El(person("boy", "smile", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def rules(c):
    return bg("class"), [
        top("กติกาก่อน", t0=0),
        El(chalk("ขั้นต่ำบัตรเครดิต", 54, CHALK), 540, 450, c.kw("ขั้นต่ำ")),
        counter(540, 590, c.kw("แปด"), 0, 8, 130, CHALK_Y, pre="≥ ", post="%", cdur=0.6),
        El(chalk("ของยอดค้าง (ถึงสิ้นปี 2571)", 44, CHALK), 540, 700, c.kw("สิ้นปี")),
        El(chalk("ดอกไม่เกิน 16% / ปี", 66, CHALK_P), 540, 840, c.kw("สิบ")),
        El(chalk("ที่มา: ธปท.", 30, CHALK, "Medium"), 540, 930, c.kw("สิบ") + 0.3, sfx=False),
        El(person("boy", "think", "think", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def month1(c):
    return bg("class"), [
        top("เดือนแรก", t0=0),
        El(lanes(0.1, 0.1), 540, 560, 0.1, sfx=False),
        El(chalk("จ่ายราว ฿4,000", 64, CHALK), 540, 790, c.kw("สี่")),
        El(pay_split(), 540, 920, c.kw("ดอก")),
        El(person("boy", "happy", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def trap(c):
    t44 = c.kw("สี่", 0)
    return bg("class"), [
        top("กับดัก!", col=(255, 170, 170, 255), t0=0),
        El(chalk("ขั้นต่ำคิดจากยอดที่เหลือ → ค่างวดลดทุกเดือน", 40, CHALK), 540, 430, c.kw("คิด")),
        El(pay_bars(), 540, 650, c.kw("ค่างวด"), anim="grow"),
        counter(330, 920, t44, 0, 44, 90, SLOW, pre="", post=" เดือน", cdur=0.8),
        counter(760, 920, c.kw("ดอก"), 0, 9244, 70, CHALK_P, pre="ดอก ฿", cdur=0.9),
        El(chalk("(ตัวอย่าง ขั้นต่ำไม่ต่ำกว่า ฿500)", 30, CHALK, "Medium"), 540, 1010, c.kw("ดอก") + 0.3, sfx=False),
        *hit(t44 + 0.8),
        El(person("boy", "worry", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def rabbit(c):
    t14 = c.kw("สิบ")
    return bg("class"), [
        top("จ่ายเท่าเดิม ฿4,000", col=(170, 240, 190, 255), t0=0),
        El(lanes(0.1, 0.3), 540, 560, 0.1, t1=t14, sfx=False),
        El(lanes(0.32, 1.0), 540, 560, t14, anim="none"),
        counter(330, 790, t14, 0, 14, 90, FAST, pre="", post=" เดือน", cdur=0.6),
        counter(760, 790, c.kw("ห้า"), 0, 5065, 70, CHALK_G, pre="ดอก ฿", cdur=0.8),
        El(g.pill("เร็วกว่าเกือบ 2 ปีครึ่ง", bg=GREEN, fg=WHITE, size=52), 540, 910, c.kw("ครึ่ง")),
        El(g.pill("ประหยัดดอก ~฿4,200", bg=YELLOW, size=52), 540, 1010, c.kw("ประหยัด")),
        *hit(c.kw("ครึ่ง")),
        El(person("boy", "happy", "up", s=0.72), 120, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def swipe(c):
    return bg("room"), [
        top("ถ้ายังรูดเพิ่ม...", col=(255, 170, 170, 255), t0=0),
        El(loop_arrow(), 560, 700, c.kw("รูด"), anim="pop"),
        El(credit_card_icon(0.7), 560, 700, c.kw("รูด") + 0.2, sfx=False),
        El(g.pill("ไม่มีวันถึงเส้นชัย", bg=RED, fg=WHITE, size=56), 560, 930, c.kw("เส้นชัย")),
        El(person("girl", "shock", "phone", s=0.8), 220, 1060, 0, anim="none", bob=3, sfx=False),
    ]


def fix(c):
    items = (("ล็อกยอดจ่ายเท่าเดิมทุกเดือน", "ล็อก"), ("ตั้งตัดบัญชีจำนวนคงที่", "ตัด"),
             ("หยุดรูดเพิ่มจนหนี้หมด", "หยุด"), ("จ่ายขั้นต่ำมานาน: คุยธนาคาร", "คุย"))
    els = [top("ทางออก", col=GREEN, fg=WHITE, t0=0)]
    for i, (t, k) in enumerate(items):
        y = 450 + i * 115
        els += [El(g.checkmark(36), 150, y, c.kw(k), sfx=False), fly(g.pill(t, bg=WHITE, size=46), 560, y, c.kw(k), dx=700)]
    els.append(El(g.pill("ขอเปลี่ยนเป็นผ่อนรายเดือนดอกต่ำกว่า", bg=YELLOW, size=40), 560, 920, c.kw("เปลี่ยนเป็น")))
    els.append(El(person("boy", "happy", "point", s=0.7), 420, 1100, 0, anim="none", bob=3, sfx=False))
    return bg("living"), els


def summary(c):
    return bg("living"), [El(summary_card(), 540, 720, 0.05)]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณจ่ายแบบไหน?", t0=0),
        El(credit_card_icon(0.6), 540, 560, c.kw("บัตร")),
        El(person("girl", "smile", "phone", s=0.72), 300, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "smile", "wave", s=0.72), 540, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("uncle", "smile", "down", s=0.72), 780, 1060, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("จ่ายเต็มตลอด!", size=42, tail="left"), 300, 820, t_c),
        El(g.bubble("ขั้นต่ำอยู่...", size=42, tail="right"), 790, 820, t_c + 0.4),
    ]


SCENES = {f.__name__: f for f in [hook, race, rules, month1, trap, rabbit, swipe, fix, summary, ask]}
