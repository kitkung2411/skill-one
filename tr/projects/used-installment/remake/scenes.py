"""Scenes for มอเตอร์ไซค์มือสอง remake (equation format, new rules: chibi A4, board B2, soft edit, no follow)."""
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


def bg_room_g2():  # garage-style room: light grey wall, tool pegboard, tyre stack
    im = base_room((232, 234, 236), (186, 140, 98))

    def draw(p):
        p.rect(640, 330, 1000, 560, fill=(210, 180, 140, 255), width=6)
        for r in range(4):
            for k in range(7):
                p.circle(670 + k * 50, 360 + r * 55, 5, fill=(150, 120, 90, 255), outline=None)
        p.line([(700, 400), (700, 500)], fill=RED, width=10)
        p.rect(780, 420, 840, 450, fill=BLUE, width=4)
        p.line([(900, 380), (950, 520)], fill=(120, 120, 130, 255), width=10)
        p.rrect(60, 380, 300, 470, 14, fill=RED, width=6)
        p.rect(140, 350, 220, 384, fill=None, width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_m():  # mint office corner: tall window blinds, standing fan
    im = base_room((222, 240, 230), (196, 148, 104))

    def draw(p):
        p.rect(440, 150, 640, 250, fill=(210, 232, 250, 255), width=6)
        for y in range(170, 250, 26):
            p.line([(444, y), (636, y)], fill=(240, 240, 240, 255), width=8)
        p.line([(960, 860), (960, FLOOR_Y)], width=8)
        p.ellipse(920, FLOOR_Y - 12, 1000, FLOOR_Y + 8, fill=BLACK, outline=None)
        p.circle(960, 800, 70, fill=(200, 230, 240, 255), width=6)
        p.circle(960, 800, 14, fill=BLUE, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_c():  # coral living room: bookcase low, armchair left, round mirror
    im = base_room((250, 230, 224), (204, 156, 110))

    def draw(p):
        p.rrect(40, 990, 300, FLOOR_Y, 26, fill=(240, 190, 80, 255), width=6)
        p.rrect(40, 930, 300, 1020, 24, fill=(250, 205, 100, 255), width=6)
        p.circle(540, 470, 90, fill=(220, 235, 245, 255), width=7)
        p.rect(800, 1040, 1060, FLOOR_Y, fill=WOOD, width=6)
        for i, col in enumerate(((220, 90, 90, 255), (90, 140, 210, 255), (110, 180, 120, 255), (240, 190, 80, 255))):
            p.rect(820 + i * 56, 960, 864 + i * 56, 1040, fill=col, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_moto():  # board B2 inside a garage-themed room: helmet shelf, tyres, wrench pegboard strip, fuel can
    im = base_room((232, 234, 236), (186, 140, 98))

    def draw(p):
        p.rect(0, 170, 380, 196, fill=WOOD, width=5); p.rect(700, 170, g.W, 196, fill=WOOD, width=5)
        for x, col in ((110, (230, 80, 70, 255)), (260, (60, 120, 200, 255)), (820, (250, 200, 60, 255)), (970, (230, 80, 70, 255))):
            p.chord(x - 60, 50, x + 60, 190, 180, 360, fill=col, width=5)
            p.rect(x - 60, 118, x + 60, 132, fill=(40, 40, 50, 255), outline=None)
            p.rrect(x - 10, 80, x + 50, 110, 8, fill=(150, 200, 240, 255), width=3)
        p.rect(400, 140, 680, 300, fill=(210, 180, 140, 255), width=5)
        for r in range(3):
            for k in range(6):
                p.circle(425 + k * 46, 165 + r * 50, 5, fill=(150, 120, 90, 255), outline=None)
        p.line([(450, 190), (450, 280)], fill=RED, width=10)
        p.line([(520, 200), (580, 270)], fill=(120, 120, 130, 255), width=10)
        p.circle(630, 220, 26, fill=None, outline=(120, 120, 130, 255), width=8)
        chibi.board_b2(p)
        for i in range(2):
            p.ellipse(880, FLOOR_Y - 60 - i * 54, 1060, FLOOR_Y - i * 54, fill=(60, 60, 66, 255), width=6)
            p.ellipse(940, FLOOR_Y - 44 - i * 54, 1000, FLOOR_Y - 16 - i * 54, fill=(140, 140, 150, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"dark": g.bg_dark, "class": bg_class_moto, "garage": bg_room_g2, "room_m": bg_room_m, "living_c": bg_living_c}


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
def scooter(col=(90, 140, 210, 255), used=False, s=1.0):
    w, h = 520, 360

    def d(p):
        body = tuple(int(c * 0.8) for c in col[:3]) + (255,) if used else col
        p.circle(110, 280, 66, fill=BLACK, outline=None)
        p.circle(410, 280, 66, fill=BLACK, outline=None)
        p.circle(110, 280, 26, fill=(170, 170, 180, 255), outline=None)
        p.circle(410, 280, 26, fill=(170, 170, 180, 255), outline=None)
        p.poly([(150, 250), (190, 160), (330, 150), (430, 210), (400, 260), (170, 270)], fill=body, width=7)
        p.rrect(180, 120, 340, 165, 20, fill=(60, 60, 70, 255), width=6)
        p.line([(400, 210), (430, 70)], width=12)
        p.line([(400, 70), (470, 70)], width=12)
        p.rrect(440, 90, 490, 125, 10, fill=YELLOW, width=5)
        if used:
            p.line([(220, 200), (260, 230)], fill=(60, 60, 60, 255), width=5)
            p.line([(300, 190), (330, 215)], fill=(60, 60, 60, 255), width=5)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


@lru_cache(maxsize=None)
def price_tag(top_txt, price, col=YELLOW, fg=BLACK, w=340):
    h = 190

    def d(p):
        p.poly([(40, 6), (w - 6, 6), (w - 6, h - 6), (40, h - 6), (6, h / 2)], fill=col, width=6)
        p.circle(42, h / 2, 12, fill=WHITE, width=4)
        p.text(w / 2 + 20, 56, top_txt, 38, fill=fg, weight="SemiBold")
        p.text(w / 2 + 20, 130, price, 62, fill=fg)
    return g.sprite(w, h, d)


def slash(w=360):
    def d(p):
        p.line([(10, 70), (w - 10, 10)], fill=RED, width=16)
    return g.sprite(w, 80, d)


def eq_box(text, col=WHITE, fg=BLACK, size=46):
    return g.pill(text, bg=col, fg=fg, size=size, pad=26)


def bar(w, h, col, label, val):
    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 18, fill=col, width=6)
    im = g.sprite(w, h, d)
    return im


def hbar(w, col, h=90):
    def d(p):
        p.rrect(4, 4, w - 4, h - 4, 20, fill=col, width=6)
    return g.sprite(w, h, d)


def vbar(h, col, w=130):
    def d(p):
        p.rrect(4, 4, w - 4, h - 4, 16, fill=col, width=6)
    return g.sprite(w, h, d)


def hook_icon():
    def d(p):
        p.line([(60, 10), (60, 150)], width=12)
        p.arc(10, 110, 110, 210, 0, 180, width=12)
        p.poly([(10, 160), (0, 130), (30, 145)], fill=BLACK, outline=None)
    return g.sprite(130, 220, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_cheap, t_but, t_more = c.kw("ถูก"), c.kw("แต่"), c.kw("แพง")
    return bg("dark"), [
        fly(scooter(used=True, s=1.05), 540, 640, 0.0, dx=-1100),
        El(price_tag("มือสอง", "฿39,900", col=GREEN, fg=WHITE), 790, 400, c.kw("มือสอง"), anim="pop"),
        El(g.pill("ถูกกว่ารถใหม่ ฿13,000", bg=WHITE, fg=GREEN, size=54), 540, 930, t_cheap, t_more),
        El(g.stamp("ผ่อนจบ แพงกว่า!", size=96), 540, 930, t_more),
        counter(540, 1110, t_more + 0.1, 0, 8485, 130, RED, pre="+฿", cdur=1.0, stroke_fill=WHITE),
        *hit(t_more, big=True),
        *hit(t_but),
    ]


def intro(c):
    t_eq = c.kw("สมการ")
    return bg("class"), [
        El(chalk("มือสองประหยัด?", 80, CHALK), 540, 470, c.kw("ประหยัด")),
        El(g.xmark(50), 860, 470, c.kw("หนี้"), sfx=False),
        El(chalk("มาดูฝั่งหนี้", 60, CHALK_P), 540, 580, c.kw("หนี้")),
        fly(eq_box("ราคาป้าย", YELLOW), 230, 760, t_eq, dx=-700),
        fly(chalk("+", 90, WHITE), 395, 760, t_eq + 0.15, dy=-400),
        fly(eq_box("ดอกผ่อน", ORANGE), 560, 760, t_eq + 0.25, dy=600),
        fly(chalk("=", 90, WHITE), 725, 760, t_eq + 0.4, dy=-400),
        fly(eq_box(" ? ", RED, WHITE, size=60), 860, 760, t_eq + 0.5, dx=700),
        *hit(t_eq + 0.5),
        El(person("boy", "smile", "point", s=0.72), 120, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def tag(c):
    t_used, t_new = c.kw("สาม"), c.kw("ห้า")
    return bg("garage"), [
        top("ตัวที่ 1: ราคาป้าย", t0=0),
        fly(scooter(used=True, s=0.75), 340, 940, 0.1, dx=-900),
        fly(scooter((220, 80, 80, 255), s=0.75), 790, 900, t_new - 0.2, dx=900),
        El(price_tag("มือสอง", "฿39,900", col=GREEN, fg=WHITE), 300, 700, t_used),
        El(price_tag("ใหม่ (สด)", "฿52,900"), 790, 700, t_new),
        El(g.pill("ถูกกว่า ฿13,000!", bg=GREEN, fg=WHITE, size=56), 540, 470, c.kw("คุ้ม")),
        *hit(c.kw("คุ้ม")),
    ]


def plus1(c):
    t_23 = c.kw("ยี่สิบ")
    return bg("class"), [
        top("ตัวที่ 2: + ผ่อนดอกแพง", col=ORANGE, t0=0),
        El(eq_box("฿39,900", GREEN, WHITE, 60), 300, 470, 0.1, sfx=False),
        El(chalk("+", 90), 520, 470, c.kw("บวก")),
        El(eq_box("ดาวน์ ฿0", WHITE, RED, 54), 760, 470, c.kw("เงินดาวน์")),
        counter(540, 680, t_23, 0, 23, 170, YELLOW, pre="ดอก ", post="%", cdur=0.7),
        El(chalk("ต่อปี = เพดานสูงสุดเช่าซื้อมอเตอร์ไซค์", 44, CHALK), 540, 830, c.kw("เพดาน")),
        El(chalk("(สคบ. มีผล 9 ม.ค. 2566 / effective rate)", 32, CHALK, "Medium"), 540, 900, c.kw("เพดาน") + 0.3, sfx=False),
        *hit(t_23 + 0.7),
        El(person("girl", "worry", "think", s=0.72), 120, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def plus2(c):
    t48 = c.kw("สี่")
    t_pm = c.kw("งวด")
    t_day = c.kw("วัน")
    return bg("room_m"), [
        top("ยืดเป็น 48 เดือน", col=ORANGE, t0=0),
        counter(540, 520, t48, 12, 48, 150, BLACK, pre="", post=" เดือน", cdur=0.6, stroke=8, stroke_fill=WHITE),
        El(g.pill("งวดละ ฿1,279", bg=WHITE, size=64), 540, 720, t_pm),
        El(g.pill("ตกวันละ ~฿42", bg=YELLOW, size=64), 540, 860, t_day),
        El(g.bubble("เบามาก~", size=50, tail="left"), 480, 1000, c.kw("เบา"), bob=6),
        El(person("girl", "happy", "phone", s=0.75), 210, 1050, 0, anim="none", bob=4, sfx=False),
    ]


def equals(c):
    t_tot = c.kw("รวม")
    t_more = c.kw("แพง")
    t_gone = c.kw("หาย")
    return bg("class"), [
        top("ตัวที่ 3: = ราคาจริง", col=RED, fg=WHITE, t0=0),
        counter(540, 470, t_tot, 39900, 61385, 140, CHALK_P, cdur=1.6, stroke=0),
        El(chalk("รถใหม่สด", 38, CHALK), 220, 610, t_more - 0.3, sfx=False),
        El(hbar(530, (120, 200, 140, 255)), 640, 610, t_more - 0.3, anim="wipe", sfx=False),
        El(chalk("฿52,900", 44, BLACK), 640, 610, t_more - 0.1, sfx=False),
        El(chalk("มือสองผ่อน", 38, CHALK), 220, 720, t_more, sfx=False),
        El(hbar(615, (235, 90, 90, 255)), 682, 720, t_more, anim="wipe"),
        El(chalk("฿61,385", 44, WHITE), 682, 720, t_more + 0.2, sfx=False),
        El(g.stamp("+฿8,485", size=96), 540, 870, c.kw("กว่า", after=t_more + 0.5)),
        El(chalk("ส่วนลด ฿13,000 หายหมด", 54, YELLOW), 540, 1000, t_gone),
        *hit(c.kw("กว่า", after=t_more + 0.5), big=True),
        El(person("boy", "shock", "down", s=0.72), 120, 1180, 0, anim="none", shake=2, sfx=False),
    ]


def bloom(c):
    t12, t48 = c.kw("สิบสอง"), c.kw("สี่")
    t_x4, t_bait = c.kw("เท่า"), c.kw("เหยื่อ")
    rows = ((12, 5144, 80, t12), (24, 10253, 160, t12 + 0.5), (36, 15703, 240, t12 + 1.0), (48, 21485, 330, t48))
    els = [top("ดอกบานได้ยังไง?", col=(255, 170, 170, 255), t0=0)]
    base_y = 990
    for i, (m, v, hpx, t0) in enumerate(rows):
        x = 230 + i * 205
        col = (120, 200, 140, 255) if i == 0 else ((240, 180, 80, 255) if i < 3 else (235, 90, 90, 255))
        els.append(El(vbar(hpx, col), x, base_y - hpx / 2, t0, anim="grow", sfx=i in (0, 3)))
        els.append(El(chalk(f"฿{v:,}", 38, WHITE), x, base_y - hpx - 34, t0 + 0.3, sfx=False))
        els.append(El(chalk(f"{m} ด.", 40, CHALK), x, base_y + 36, t0, sfx=False))
    els += [El(g.stamp("×4 เท่า!", size=90), 330, 470, t_x4), *hit(t_x4, big=True),
            El(hook_icon(), 860, 470, t_bait, bob=8),
            El(g.pill("ค่างวดเบา = เหยื่อล่อ", bg=YELLOW, size=50), 540, 580, t_bait),
            El(person("girl", "shock", "down", s=0.72), 120, 1180, 0, anim="none", shake=2, sfx=False)]
    return bg("class"), els


def fix(c):
    items = (("ดูยอดรวม ไม่ใช่ค่างวด", "ยอดรวม"), ("ดาวน์ให้เยอะ", "เงินดาวน์"), ("ผ่อนให้สั้นที่สุดที่ไหว", "สั้น"),
             ("ขอตารางผ่อน", "ตาราง"), ("ลดต้นลดดอก ≤ 23%", "ลด"), ("เทียบกับราคารถใหม่", "เทียบ"))
    els = [top("ทางออก", col=GREEN, fg=WHITE, t0=0)]
    for i, (txt, k) in enumerate(items):
        t0 = c.kw(k)
        y = 450 + i * 105
        els.append(El(g.checkmark(36), 200, y, t0, sfx=False))
        els.append(fly(g.pill(txt, bg=WHITE if i else YELLOW, size=48), 560, y, t0, dx=800))
    els.append(El(person("boy", "happy", "up", s=0.72), 120, 1180, 0, anim="none", bob=5, sfx=False))
    return bg("room_m"), els


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_c"), [
        top("คุณเคยไหม?", t0=0),
        El(g.pill("ผ่อนรถมือสอง จ่ายรวมเท่าไหร่?", bg=WHITE, size=50), 540, 720, c.kw("ผ่อน")),
        El(person("grandma", "smile", "down", s=0.72), 300, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("girl", "smile", "phone", s=0.72), 540, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "smile", "wave", s=0.72), 780, 1060, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ผ่อน 4 ปี เลย!", size=42, tail="left"), 310, 900, t_c),
        El(g.bubble("ซื้อสดดีกว่า", size=42, tail="right"), 790, 900, t_c + 0.4),
    ]


SCENES = {f.__name__: f for f in [hook, intro, tag, plus1, plus2, equals, bloom, fix, ask]}
