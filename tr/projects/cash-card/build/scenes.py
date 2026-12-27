"""Scenes for ทำไมบัตรกดเงินสดผ่อน 0% ได้นานกว่าบัตรเครดิต (peel-the-promo format, soft edit, chibi A4 + board B2)."""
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


def phone_icon(p, x, y, w=60, h=110, col=(60, 64, 80, 255)):
    p.rrect(x, y, x + w, y + h, 12, fill=col, width=4)
    p.rect(x + 8, y + 12, x + w - 8, y + h - 16, fill=(150, 200, 240, 255), outline=None)


def bg_shop():  # mint wall phone-shop corner: display shelf with phones, promo flags, plant
    im = base_room((226, 242, 236), (196, 148, 104))

    def draw(p):
        p.rect(620, 760, 1040, FLOOR_Y, fill=(240, 236, 228, 255), width=6)
        p.rect(600, 740, 1060, 770, fill=WOOD, width=5)
        for i in range(4):
            phone_icon(p, 650 + i * 95, 790)
        for i in range(3):
            p.rect(660 + i * 120, 950, 740 + i * 120, 1000, fill=YELLOW, width=4)
        p.line([(0, 120), (g.W, 160)], width=4)
        for i, x in enumerate(range(30, g.W, 110)):
            col = (240, 90, 90, 255) if i % 2 else (250, 200, 70, 255)
            yy = 120 + 40 * x / g.W
            p.poly([(x, yy), (x + 80, yy + 3), (x + 40, yy + 80)], fill=col, width=4)
        p.rrect(60, 1070, 160, FLOOR_Y, 12, fill=(230, 160, 110, 255), width=5)
        p.ellipse(50, 950, 170, 1080, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_w():  # warm white living room: low TV bench, floor cushion, round wall clock
    im = base_room((248, 242, 232), (204, 156, 110))

    def draw(p):
        p.rect(560, 1070, 1050, FLOOR_Y, fill=WOOD, width=6)
        p.ellipse(60, 1120, 300, FLOOR_Y + 30, fill=(240, 170, 120, 255), width=6)
        p.circle(980, 300, 50, fill=WHITE, width=6)
        p.line([(980, 300), (980, 266)], width=5); p.line([(980, 300), (1002, 314)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_promo():  # board B2 surrounded by sale imagery: price tags, shopping bags, phone poster
    im = base_room((244, 232, 222), (190, 142, 98))

    def draw(p):
        for i, (x, col) in enumerate(((120, (250, 200, 70, 255)), (330, (240, 110, 110, 255)), (750, (120, 200, 170, 255)), (960, (250, 200, 70, 255)))):
            p.line([(x, 0), (x, 170)], width=4)
            p.poly([(x - 50, 170), (x + 50, 170), (x + 50, 270), (x - 50, 270), (x - 70, 220)], fill=col, width=5)
            p.circle(x - 40, 220, 9, fill=WHITE, width=3)
            p.text(x + 10, 222, "0%" if i % 2 == 0 else "SALE", 34, fill=BLACK)
        p.rrect(470, 120, 610, 300, 16, fill=(60, 64, 80, 255), width=5)
        p.rect(484, 140, 596, 270, fill=(150, 200, 240, 255), outline=None)
        chibi.board_b2(p)
        for x, col in ((900, (240, 110, 110, 255)), (990, (90, 140, 210, 255))):
            p.rrect(x - 40, 1100, x + 40, FLOOR_Y + 10, 8, fill=col, width=5)
            p.arc(x - 22, 1075, x + 22, 1120, 180, 360, width=6)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"dark": g.bg_dark, "class": bg_class_promo, "shop": bg_shop, "living": bg_living_w}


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
@lru_cache(maxsize=None)
def promo_sign(peel=0.0, w=620, h=420):
    """'ผ่อน 0% 24 เดือน' sign; peel 0..1 folds the bottom-right corner up to reveal the dark back."""
    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 30, fill=(240, 70, 80, 255), width=7)
        p.rrect(30, 30, w - 30, h - 30, 22, fill=None, outline=YELLOW, width=6)
        p.text(w / 2, 110, "ผ่อน", 70, fill=WHITE)
        p.text(w / 2, 215, "0%", 130, fill=YELLOW, stroke=6)
        p.text(w / 2, 330, "นาน 24 เดือน!", 60, fill=WHITE)
        if peel > 0:
            k = 80 + peel * 300
            p.poly([(w - 6, h - 6 - k), (w - 6, h - 6), (w - 6 - k, h - 6)], fill=(40, 44, 48, 255), outline=None)
            p.poly([(w - 6, h - 6 - k), (w - 6 - k, h - 6), (w - 6 - k * 0.9, h - 6 - k * 0.9)], fill=(255, 235, 235, 255), width=5)
            p.text(w - 6 - k * 0.32, h - 6 - k * 0.2, "?", int(30 + peel * 50), fill=YELLOW)
    return g.sprite(w, h, d)


@lru_cache(maxsize=None)
def card(label, col, s=1.0):
    w, h = 460, 290

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 30, fill=col, width=7)
        p.rrect(40, 100, 120, 160, 10, fill=(235, 200, 90, 255), width=5)
        p.text(w / 2 + 40, 70, label, 44, fill=WHITE)
        p.text(w / 2, 225, "1234  5678  9012", 34, fill=WHITE, weight="SemiBold")
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


def shop_icon():
    def d(p):
        p.rect(20, 100, 260, 280, fill=WHITE, width=6)
        p.poly([(0, 100), (280, 100), (250, 30), (30, 30)], fill=RED, width=6)
        for x in range(40, 260, 44):
            p.rect(x, 30, x + 22, 100, fill=WHITE, outline=None)
        p.rect(100, 180, 180, 280, fill=(120, 180, 220, 255), width=5)
        p.text(140, 140, "ร้านค้า", 34, fill=BLACK)
    return g.sprite(280, 290, d)


def company_icon():
    def d(p):
        p.rect(30, 40, 250, 280, fill=(200, 210, 225, 255), width=6)
        for r in range(4):
            for k in range(3):
                p.rect(60 + k * 60, 70 + r * 50, 90 + k * 60, 100 + r * 50, fill=(150, 200, 240, 255), width=3)
        p.text(140, 300, "บริษัทบัตร", 34, fill=CHALK)
    return g.sprite(280, 330, d)


def coin_stream(w=300):
    def d(p):
        p.line([(10, 60), (w - 60, 60)], fill=CHALK_Y, width=12)
        p.poly([(w - 70, 26), (w - 6, 60), (w - 70, 94)], fill=CHALK_Y, outline=None)
        for x in (60, 140, 220):
            p.circle(x, 60, 26, fill=(245, 200, 60, 255), width=5)
            p.text(x, 62, "฿", 30, fill=BLACK)
    return g.sprite(w, 120, d)


def month_blocks(n, col, cell=30, gap=6, per_row=12):
    rows = (n + per_row - 1) // per_row
    w, h = per_row * (cell + gap), rows * (cell + gap)

    def d(p):
        for i in range(n):
            r, k = divmod(i, per_row)
            p.rrect(k * (cell + gap) + 3, r * (cell + gap) + 3, k * (cell + gap) + cell, r * (cell + gap) + cell, 6, fill=col, width=3)
    return g.sprite(w, h, d)


def phone_big():
    def d(p):
        p.rrect(10, 10, 170, 300, 26, fill=(60, 64, 80, 255), width=6)
        p.rect(26, 40, 154, 260, fill=(150, 200, 240, 255), outline=None)
        p.circle(90, 280, 9, fill=WHITE, outline=None)
    return g.sprite(180, 310, d)


def limit_bar(locked_frac=0.8, w=760):
    h = 90

    def d(p):
        p.rrect(4, 4, w - 4, h - 4, 22, fill=(90, 190, 120, 255), width=5)
        p.rrect(4, 4, int(w * locked_frac), h - 4, 22, fill=(120, 120, 130, 255), width=5)
        p.text(w * locked_frac / 2, h / 2, "วงเงินถูกกันไว้", 34, fill=WHITE)
    return g.sprite(w, h, d)


def lock_icon():
    def d(p):
        p.arc(20, 0, 100, 90, 180, 360, width=12)
        p.rrect(6, 44, 114, 130, 14, fill=YELLOW, width=6)
        p.circle(60, 86, 12, fill=BLACK, outline=None)
    return g.sprite(120, 136, d)


def vbar(h, col, w=150):
    def d(p):
        p.rrect(4, 4, w - 4, h - 4, 16, fill=col, width=6)
    return g.sprite(w, h, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_gone, t_who = c.kw("หาย"), c.kw("แทนคุณ")
    return bg("dark"), [
        fly(promo_sign(), 540, 520, 0.05, dy=-500),
        El(g.pill("ดีกว่า 10 เดือน?", bg=WHITE, size=54), 540, 820, c.kw("ดีกว่า")),
        El(g.label_text("ดอกไม่ได้หายไปไหน", 84, fill=YELLOW, stroke=10), 540, 960, t_gone),
        El(scaled(shop_icon(), 0.75), 300, 1130, t_who),
        El(scaled(coin_stream(260), 1.0), 640, 1130, t_who + 0.3, anim="wipe", sfx=False),
        El(g.pill("มีคนจ่ายแทน", bg=GREEN, fg=WHITE, size=50), 760, 1060, t_who + 0.4),
        *hit(t_gone, big=True),
    ]


def peel(c):
    t = c.kw("ชั้น")
    return bg("shop"), [
        top("เปิดหลังป้ายโปร", t0=0),
        El(promo_sign(0.0), 540, 520, 0, t1=t, anim="none", sfx=False),
        El(promo_sign(0.25), 540, 520, t, t1=t + 0.25, anim="none", sfx=False),
        El(promo_sign(0.5), 540, 520, t + 0.25, anim="none", sfx=True),
        El(person("boy", "smile", "point", s=0.85), 230, 1000, 0, anim="none", bob=3, sfx=False),
    ]


def l1(c):
    t_who, t_pay = c.kw("ใคร"), c.kw("ร้านค้า")
    return bg("class"), [
        *header(1, "ใครจ่ายดอก?"),
        El(chalk("0% ≠ ไม่มีดอก", 90, CHALK_Y), 540, 470, c.kw("แปล")),
        El(scaled(shop_icon(), 0.8), 240, 720, t_pay),
        El(coin_stream(300), 540, 720, t_pay + 0.3, anim="wipe", sfx=False),
        El(scaled(company_icon(), 0.8), 840, 730, c.kw("บริษัท")),
        El(chalk("ร้านค้า / แบรนด์ จ่ายดอกแทน", 52, CHALK), 540, 880, c.kw("แทน")),
        El(g.pill("บางร้านไม่ลดราคาให้คนจ่ายเงินสด", bg=CHALK_P, fg=BLACK, size=44), 540, 990, c.kw("ลดราคา")),
        *hit(c.kw("แปล")),
        El(person("boy", "smile", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def l2a(c):
    t10, t24 = c.kw("สิบ"), c.kw("ยี่สิบ")
    return bg("class"), [
        *header(2, "ทำไมบัตรกดเงินสดผ่อนนานกว่า?"),
        El(chalk("ร้านเดียวกันบางที่", 50, CHALK), 540, 450, c.kw("ร้าน")),
        El(scaled(card("บัตรเครดิต", SOFT_BLUE), 0.42), 230, 590, c.kw("บัตรเครดิต")),
        El(month_blocks(10, SOFT_BLUE), 680, 590, t10, anim="wipe"),
        counter(680, 660, t10, 0, 10, 46, CHALK, pre="0% สูงสุด ", post=" เดือน", cdur=0.6),
        El(scaled(card("บัตรกดเงินสด", ORANGE), 0.42), 230, 820, c.kw("กด", 1)),
        El(month_blocks(24, ORANGE), 680, 820, t24, anim="wipe"),
        counter(680, 920, t24, 0, 24, 56, CHALK_Y, pre="0% ได้ถึง ", post=" เดือน", cdur=0.8),
        *hit(t24 + 0.8),
        El(person("boy", "shock", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def l2b(c):
    return bg("shop"), [
        top("บัตรกดเงินสด = สินเชื่อส่วนบุคคล", col=ORANGE, t0=0),
        fly(g.pill("แข่งกันที่งวดเบา", bg=WHITE, size=52), 540, 440, c.kw("แข่ง"), dx=700),
        fly(g.pill("ใช้โปรหาลูกค้าใหม่", bg=WHITE, size=52), 540, 560, c.kw("ลูกค้า"), dx=-700),
        El(g.bubble("สมัครหน้าร้าน อนุมัติไว!", size=46, tail="right"), 640, 700, c.kw("สมัคร")),
        El(person("vendor", "grin", "phone", flip=True, s=0.85), 820, 1000, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "think", "think", s=0.85), 280, 1000, 0, anim="none", bob=3, sfx=False),
    ]


def l3(c):
    t10, t24 = c.kw("สิบ"), c.kw("ยี่สิบ")
    t_lock = c.kw("วงเงิน")
    return bg("class"), [
        *header(3, "งวดเบา แต่ผูกนาน"),
        El(scaled(phone_big(), 0.7), 200, 520, c.kw("มือถือ")),
        counter(470, 520, c.kw("มือถือ"), 0, 24000, 70, CHALK, cdur=0.8),
        El(chalk("(ตัวอย่าง)", 32, CHALK, "Medium"), 470, 590, c.kw("มือถือ") + 0.3, sfx=False),
        El(chalk("10 เดือน", 52, CHALK), 300, 690, t10),
        El(chalk("฿2,400 / งวด", 56, CHALK), 690, 690, t10 + 0.2, sfx=False),
        El(chalk("24 เดือน", 52, CHALK_Y), 300, 790, t24),
        El(chalk("฿1,000 / งวด", 56, CHALK_Y), 690, 790, t24 + 0.2, sfx=False),
        El(limit_bar(), 540, 910, t_lock, anim="wipe"),
        El(lock_icon(), 940, 900, t_lock + 0.3, sfx=False),
        El(chalk("ผูกไปเกือบ 2 ปี", 54, CHALK_P), 540, 1005, c.kw("เกือบ")),
        El(person("boy", "worry", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def l4(c):
    t25, t16 = c.kw("ยี่สิบห้า"), c.kw("สิบ", after=c.kw("บัตรเครดิต"))
    return bg("class"), [
        *header(4, "หลุดโปร แพงกว่า", col=(255, 170, 170, 255)),
        El(g.stamp("จ่ายช้า = หลุดโปร", size=70), 540, 460, c.kw("ช้า")),
        El(chalk("ค่าปรับ + ดอก", 54, CHALK), 540, 580, c.kw("ค่าปรับ")),
        El(vbar(320, ORANGE), 380, 1000 - 160, t25, anim="grow"),
        El(chalk("สูงสุด 25%", 48, CHALK_Y), 380, 640, t25 + 0.3, sfx=False),
        El(chalk("บัตรกดเงินสด", 40, CHALK), 380, 1020, t25, sfx=False),
        El(vbar(205, SOFT_BLUE), 700, 1000 - 102, t16, anim="grow"),
        El(chalk("ไม่เกิน 16%", 48, CHALK), 700, 755, t16 + 0.3, sfx=False),
        El(chalk("บัตรเครดิต", 40, CHALK), 700, 1020, t16, sfx=False),
        *hit(t25),
        El(person("boy", "shock", "down", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def todo(c):
    items = (("ถามราคาเงินสดก่อน", "ราคา"), ("เลือกระยะสั้นที่สุดที่จ่ายไหว", "ระยะสั้น"),
             ("ตั้งตัดบัญชีอัตโนมัติ", "อัตโนมัติ"), ("อ่านเงื่อนไขหลุดโปร", "เงื่อนไข"))
    els = [top("ก่อนกดผ่อน", col=GREEN, fg=WHITE, t0=0)]
    for i, (t, k) in enumerate(items):
        y = 450 + i * 110
        els += [El(g.checkmark(38), 190, y, c.kw(k), sfx=False), fly(g.pill(t, bg=WHITE, size=50), 580, y, c.kw(k), dx=700)]
    els.append(El(person("boy", "happy", "up", s=0.7), 900, 1090, 0, anim="none", bob=4, sfx=False))
    return bg("living"), els


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณเคยผ่อนนานสุดกี่เดือน?", t0=0),
        El(promo_sign(), 540, 560, c.kw("ผ่อน"), sfx=True),
        El(person("girl", "smile", "phone", s=0.72), 300, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "smile", "wave", s=0.72), 540, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("uncle", "smile", "down", s=0.72), 780, 1060, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("10 เดือนพอ", size=42, tail="left"), 300, 820, t_c),
        El(g.bubble("24 เดือน!", size=42, tail="right"), 790, 820, t_c + 0.4),
    ]


SCENES = {f.__name__: f for f in [hook, peel, l1, l2a, l2b, l3, l4, todo, ask]}
