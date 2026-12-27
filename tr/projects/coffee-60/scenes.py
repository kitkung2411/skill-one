"""Scenes for กาแฟวันละ 60 บาท ปีหนึ่งเสียเท่าไหร่ (zoom-out format)."""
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
COFFEE = (140, 90, 55, 255)
CREAM = (235, 205, 160, 255)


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


def bg_room_k():  # cream wall, kitchen corner: counter right with kettle, hanging mugs
    im = base_room((246, 238, 224), (196, 146, 100))

    def draw(p):
        p.rect(720, 980, 1080, FLOOR_Y, fill=(230, 220, 200, 255), width=6)
        p.rect(700, 960, 1080, 985, fill=WOOD, width=5)
        p.line([(900, 985), (900, FLOOR_Y)], width=4)
        p.rrect(780, 880, 860, 960, 16, fill=(200, 205, 215, 255), width=5)
        p.line([(860, 900), (890, 880)], width=6)
        p.line([(760, 600), (1040, 600)], fill=WOOD, width=8)
        for i, col in enumerate(((230, 120, 110, 255), (120, 180, 220, 255), (240, 200, 90, 255))):
            x = 800 + i * 90
            p.line([(x, 600), (x, 630)], width=4)
            p.rrect(x - 28, 630, x + 28, 690, 10, fill=col, width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_o():  # sage wall: work desk left with laptop, wall clock right
    im = base_room((226, 236, 222), (192, 146, 104))

    def draw(p):
        p.rect(30, 960, 400, 985, fill=WOOD, width=5)
        p.rect(50, 985, 70, FLOOR_Y, fill=WOOD, width=4)
        p.rect(360, 985, 380, FLOOR_Y, fill=WOOD, width=4)
        p.rrect(110, 870, 290, 960, 8, fill=(80, 90, 110, 255), width=5)
        p.rect(90, 950, 310, 962, fill=(150, 155, 170, 255), width=3)
        p.circle(930, 420, 60, fill=WHITE, width=6)
        p.line([(930, 420), (930, 380)], width=5)
        p.line([(930, 420), (960, 435)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_t():  # light terracotta living room: beanbag, rug, floor plant
    im = base_room((246, 228, 216), (204, 156, 110))

    def draw(p):
        p.ellipse(180, 1220, 900, 1300, fill=(240, 210, 150, 255), width=5)
        p.ellipse(60, 1040, 280, FLOOR_Y + 20, fill=(90, 150, 200, 255), width=6)
        p.rrect(900, 1080, 1010, FLOOR_Y, 14, fill=(230, 160, 110, 255), width=5)
        for dx, dy in ((-40, -60), (40, -120), (0, -200)):
            p.ellipse(955 + dx - 36, 1060 + dy - 64, 955 + dx + 36, 1060 + dy + 64, fill=(80, 165, 95, 255), width=5)
        p.rect(420, 380, 660, 540, fill=WHITE, width=6)
        p.rect(436, 396, 644, 524, fill=(200, 225, 170, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_z():  # same chalkboard; mug + calendar block on the right
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.rect(860, 210, 990, 322, fill=WHITE, width=6)
        p.rect(860, 210, 990, 245, fill=RED, width=6)
        p.text(925, 286, "365", 44, fill=BLACK)
        p.rrect(140, 250, 210, 322, 10, fill=WHITE, width=5)
        p.arc(195, 265, 235, 305, 270, 90, width=6)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_z, "room_k": bg_room_k,
       "room_o": bg_room_o, "living_t": bg_living_t}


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
@lru_cache(maxsize=None)
def cup(s=1.0, price=True):
    w, h = 260, 380

    def d(p):
        p.poly([(40, 90), (220, 90), (195, 360), (65, 360)], fill=WHITE, width=7)
        p.poly([(52, 150), (208, 150), (198, 260), (62, 260)], fill=COFFEE, outline=None)
        p.rrect(20, 55, 240, 100, 16, fill=(90, 60, 40, 255), width=6)
        p.rrect(90, 30, 170, 60, 10, fill=(90, 60, 40, 255), width=5)
        p.line([(200, 0), (170, 32)], fill=RED, width=10)
        if price:
            p.text(130, 310, "฿60", 50, fill=BLACK)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


def cup_grid(n, cols, s=0.25, gap=8):
    c = cup(s, False)
    rows = (n + cols - 1) // cols
    W_, H_ = cols * (c.width + gap), rows * (c.height + gap)
    im = Image.new("RGBA", (W_, H_))
    for i in range(n):
        r, k = divmod(i, cols)
        im.alpha_composite(c, (k * (c.width + gap), r * (c.height + gap)))
    return im


def money_pile(levels):
    w, h = 520, 70 * levels + 40

    def d(p):
        for i in range(levels):
            y = h - 70 - i * 60
            for k in range(3 - (i % 2)):
                x = 40 + k * 150 + (i % 2) * 75
                p.rrect(x, y, x + 140, y + 56, 10, fill=(130, 200, 140, 255), width=5)
                p.circle(x + 70, y + 28, 12, fill=(90, 160, 100, 255), outline=None)
    return g.sprite(w, h, d)


def notebook():
    w, h = 460, 560
    rows = ["กาแฟ  ฿60", "ชานม  ฿45", "ขนม  ฿35", "ค่าส่ง  ฿20"]

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 18, fill=WHITE, width=6)
        p.rect(6, 6, 60, h - 6, fill=(240, 150, 120, 255), width=6)
        p.text(w / 2 + 25, 70, "จด 1 สัปดาห์", 46, fill=NAVY)
        for i, r in enumerate(rows):
            y = 160 + i * 95
            p.line([(90, y + 40), (w - 30, y + 40)], fill=(200, 200, 210, 255), width=3)
            p.text(w / 2 + 25, y, r, 42, fill=BLACK, weight="SemiBold")
    return g.sprite(w, h, d)


def piggy():
    def d(p):
        p.ellipse(30, 60, 330, 280, fill=(245, 160, 180, 255), width=7)
        p.ellipse(280, 130, 350, 200, fill=(235, 140, 160, 255), width=6)
        p.circle(305, 160, 6, fill=BLACK, outline=None)
        p.circle(325, 160, 6, fill=BLACK, outline=None)
        p.circle(240, 130, 10, fill=BLACK, outline=None)
        p.rrect(140, 50, 220, 66, 6, fill=BLACK, outline=None)
        for x in (90, 250):
            p.rect(x, 260, x + 40, 320, fill=(245, 160, 180, 255), width=6)
    return g.sprite(380, 330, d)


def step_badge(n, label):
    b, p = g.badge(n), g.pill(label, bg=YELLOW)
    x0 = 540 - (b.width + 16 + p.width) / 2
    return [El(b, x0 + b.width / 2, 300, 0.0, sfx=False), El(p, x0 + b.width + 16 + p.width / 2, 300, 0.12, sfx=False)]


# ---------------------------------------------------------------- scenes
def hook(c):
    t_yr = c.kw("ปี")
    return bg("dark"), [
        El(g.label_text("กาแฟวันละ ฿60", 120, fill=YELLOW, stroke=12), 540, 300, 0, anim="none", sfx=False),
        El(cup(1.2), 540, 700, 0.05),
        El(g.pill("ดูไม่เยอะ...", bg=WHITE, size=52), 540, 960, c.kw("เยอะ")),
        El(g.label_text("1 ปี = ฿20,000+", 120, fill=RED, stroke=12, stroke_fill=WHITE), 540, 1130, t_yr, shake=3),
        El(g.symbol("!", col=RED, size=150), 160, 620, t_yr + 0.2, bob=10, sfx=False),
        El(g.symbol("?", col=YELLOW, size=140), 920, 600, 0.4, bob=10, sfx=False),
    ]


def zoom(c):
    steps = (("1 วัน", "หนึ่ง"), ("1 เดือน", None), ("1 ปี", None), ("10 ปี", "สิบ"))
    els = [top("ซูมออกทีละขั้น", t0=0), El(cup(0.6), 540, 560, 0.1, sfx=False)]
    t_base = c.kw("ซูม")
    for i, (txt, _) in enumerate(steps):
        sz = 44 + i * 14
        els.append(El(g.pill(txt, bg=WHITE if i < 3 else RED, fg=BLACK if i < 3 else WHITE, size=sz),
                      540, 760 + i * 95, t_base + 0.3 + i * 0.35))
    els.append(El(ch("girl", "smile", "point", scale=0.6), 150, 1240, 0, anim="none", bob=4, sfx=False))
    return bg("room_k"), els


def day(c):
    return bg("room_k"), [
        *step_badge(1, "หนึ่งวัน"),
        El(cup(0.9), 540, 620, 0.1, sfx=False),
        El(g.label_text("฿60", 140, fill=BLACK, stroke=10, stroke_fill=WHITE), 540, 900, c.kw("หกสิบ")),
        El(g.bubble("จ่ายแป๊บเดียว ลืมแล้ว", size=44, tail="left"), 580, 1040, c.kw("ลืม")),
        El(ch("girl", "happy", "phone", scale=0.62), 200, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def month(c):
    t = c.kw("พัน")
    return bg("class"), [
        *step_badge(2, "หนึ่งเดือน"),
        El(cup_grid(30, 10, s=0.22), 540, 560, c.kw("สามสิบ")),
        El(chalk("฿60 × 30 วัน", 64), 540, 780, c.kw("วัน")),
        El(chalk("= ฿1,800", 130, YELLOW), 540, 910, t),
        El(chalk("เริ่มเป็นค่าใช้จ่ายประจำ", 44, CHALK, "Medium"), 540, 1010, c.kw("ประจำ"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def year(c):
    t_y = c.kw("หมื่น")
    t_w = c.kw("วันทำงาน")
    return bg("class"), [
        *step_badge(3, "หนึ่งปี"),
        El(chalk("฿60 × 365 วัน", 66), 540, 470, c.kw("สิบห้า")),
        El(chalk("= ฿21,900", 140, YELLOW), 540, 620, t_y),
        El(money_pile(2), 540, 770, t_y + 0.3, sfx=False),
        El(chalk("ซื้อแค่วันทำงาน (264 วัน)", 46, CHALK), 540, 930, t_w),
        El(chalk("ยังเสีย ฿15,840", 66, CHALK_RED), 540, 1010, c.kw("หมื่น", 1)),
        El(ch("boy", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def decade(c):
    t = c.kw("แสน")
    return bg("class"), [
        *step_badge(4, "สิบปี"),
        El(chalk("฿21,900 × 10 ปี", 66), 540, 460, c.kw("สิบ")),
        El(chalk("= ฿219,000", 140, CHALK_RED), 540, 610, t, shake=2),
        El(money_pile(4), 540, 820, t + 0.3, sfx=False),
        El(chalk("ยังไม่นับราคากาแฟที่อาจขึ้น", 44, CHALK, "Medium"), 540, 1010, c.kw("ราคา"), sfx=False),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def twist(c):
    t_real = c.kw("ปัญหา")
    return bg("room_o"), [
        top("แต่...", t0=0),
        El(g.stamp("ไม่ได้บอกให้เลิก!", col=GREEN, size=76, angle=-8), 560, 540, c.kw("เลิก")),
        El(cup(0.7), 700, 790, c.kw("ดีขึ้น"), bob=4),
        El(g.heart(s=80), 820, 680, c.kw("ดีขึ้น") + 0.2, bob=8, sfx=False),
        El(g.pill("ปัญหาจริง = จ่ายโดยไม่ได้คิด", bg=YELLOW, size=50), 600, 960, t_real),
        El(ch("girl", "happy", "phone", scale=0.62), 170, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def track(c):
    t_cut = c.kw("เจ็ด")
    return bg("room_o"), [
        top("ลองแบบนี้", col=GREEN, fg=WHITE, t0=0),
        El(notebook(), 640, 640, c.kw("จด")),
        El(g.pill("กาแฟ 7 วัน → 5 วัน", bg=WHITE, size=52), 640, 1000, t_cut),
        El(g.checkmark(48), 330, 1000, c.kw("ห้า", after=t_cut)),
        El(ch("boy", "smile", "point", scale=0.6), 170, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def save(c):
    t = c.kw("พัน")
    return bg("class"), [
        top("โอนเข้าออมทันที", col=GREEN, fg=WHITE, t0=0),
        El(chalk("2 แก้ว × ฿60 × 52 สัปดาห์", 60), 540, 480, c.kw("แก้ว")),
        El(chalk("= ฿6,240 / ปี", 120, CHALK_GREEN), 540, 630, t),
        El(piggy(), 540, 880, c.kw("ออม"), bob=4),
        El(ch("girl", "happy", "up", scale=0.6), 140, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_t"), [
        top("คุณจ่ายอะไรทุกวัน?", t0=0),
        El(g.pill("ค่าใช้จ่ายเล็กๆ ของคุณคือ?", bg=WHITE, size=52), 540, 720, c.kw("เล็ก")),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ชานมไข่มุก!", size=42, tail="left"), 310, 900, t_c),
        El(g.bubble("ค่าส่งอาหาร...", size=42, tail="right"), 790, 900, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, zoom, day, month, year, decade, twist, track, save, ask, follow]}
