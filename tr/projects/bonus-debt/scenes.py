"""Scenes for ได้โบนัส 30,000 แต่มีหนี้ 30,000 (doors A/B/C format)."""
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
DOOR_COLS = {"A": (90, 140, 210, 255), "B": (235, 110, 90, 255), "C": (80, 175, 110, 255)}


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


def bg_room_p():  # peach wall: wall shelf with jars, side table + desk lamp right
    im = base_room((250, 228, 212), (196, 148, 102))

    def draw(p):
        p.rect(120, 470, 460, 490, fill=WOOD, width=5)
        for i, col in enumerate(((240, 200, 90, 255), (120, 180, 220, 255), (230, 120, 110, 255))):
            p.rrect(150 + i * 100, 390, 220 + i * 100, 470, 12, fill=col, width=5)
        p.rect(840, 1020, 1040, 1045, fill=WOOD, width=5)
        p.rect(860, 1045, 880, FLOOR_Y, fill=WOOD, width=4)
        p.rect(1000, 1045, 1020, FLOOR_Y, fill=WOOD, width=4)
        p.line([(940, 1020), (940, 930)], width=6)
        p.poly([(890, 930), (990, 930), (965, 870), (915, 870)], fill=(250, 220, 150, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_l():  # lavender-grey wall (not purple cover): hanging plant, low cabinet left
    im = base_room((232, 232, 240), (200, 152, 108))

    def draw(p):
        p.rect(40, 1000, 300, FLOOR_Y, fill=(230, 215, 190, 255), width=6)
        p.line([(170, 1000), (170, FLOOR_Y)], width=5)
        p.circle(140, 1090, 8, fill=BLACK, outline=None)
        p.circle(200, 1090, 8, fill=BLACK, outline=None)
        p.line([(900, 0), (900, 240)], width=4)
        p.rrect(850, 240, 950, 320, 14, fill=(230, 160, 110, 255), width=5)
        for dx in (-50, 0, 50):
            p.ellipse(900 + dx - 30, 300, 900 + dx + 30, 420, fill=(90, 170, 100, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_y():  # warm sand living room: two-seat sofa left, standing clock right
    im = base_room((244, 236, 220), (206, 160, 112))

    def draw(p):
        p.rrect(40, 1010, 340, FLOOR_Y, 26, fill=(90, 150, 200, 255), width=6)
        p.rrect(40, 950, 340, 1040, 24, fill=(110, 170, 215, 255), width=6)
        p.rect(940, 800, 1040, FLOOR_Y, fill=WOOD, width=6)
        p.circle(990, 870, 38, fill=WHITE, width=5)
        p.line([(990, 870), (990, 846)], width=4)
        p.line([(990, 870), (1008, 880)], width=4)
        p.rect(560, 380, 800, 540, fill=WHITE, width=6)
        p.rect(576, 396, 784, 524, fill=(250, 210, 150, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_c():  # same chalkboard; globe on right, ruler under the board
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.circle(930, 240, 60, fill=(110, 170, 220, 255), width=6)
        p.ellipse(900, 210, 950, 260, fill=(110, 190, 120, 255), outline=None)
        p.line([(930, 300), (930, 322)], width=8)
        p.rect(890, 318, 970, 330, fill=WOOD, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_c, "room_p": bg_room_p,
       "room_l": bg_room_l, "living_y": bg_living_y}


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
def door(letter, w=240, h=400, open_=False):
    col = DOOR_COLS[letter]

    def d(p):
        p.rect(6, 6, w - 6, h - 6, fill=WOOD, width=6)
        if open_:
            p.rect(22, 22, w - 22, h - 6, fill=(255, 245, 200, 255), width=5)
            p.poly([(22, 22), (70, 50), (70, h - 30), (22, h - 6)], fill=col, width=5)
        else:
            p.rect(22, 22, w - 22, h - 6, fill=col, width=5)
            p.circle(w - 55, h / 2 + 20, 12, fill=YELLOW, width=4)
            p.text(w / 2, h / 2 - 40, letter, 140, fill=WHITE, stroke=6)
    return g.sprite(w, h, d)


def envelope(amount="฿30,000", label="โบนัส"):
    w, h = 420, 280

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 16, fill=(250, 215, 110, 255), width=6)
        p.poly([(10, 10), (w / 2, 140), (w - 10, 10)], fill=(240, 195, 80, 255), width=6)
        p.text(w / 2, 180, label, 44, fill=BLACK)
        p.text(w / 2, 236, amount, 50, fill=(30, 120, 60, 255))
    return g.sprite(w, h, d)


def card_bill(amount="฿30,000"):
    w, h = 420, 280

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 24, fill=(70, 90, 140, 255), width=6)
        p.rect(6, 60, w - 6, 100, fill=BLACK, outline=None)
        p.text(w / 2, 160, "หนี้บัตรเครดิต", 40, fill=WHITE)
        p.text(w / 2, 225, amount, 54, fill=(255, 170, 170, 255))
    return g.sprite(w, h, d)


def cash_stack(label, col, w=300):
    h = 300

    def d(p):
        for i in range(5):
            y = 200 - i * 26
            p.rrect(30, y, w - 30, y + 50, 10, fill=(130, 200, 140, 255), width=5)
            p.circle(w / 2, y + 25, 14, fill=(90, 160, 100, 255), outline=None)
        p.rrect(10, 236, w - 10, 296, 20, fill=col, width=5)
        p.text(w / 2, 266, label, 34, fill=WHITE)
    return g.sprite(w, h, d)


def broken_car():
    def d(p):
        p.rrect(20, 90, 400, 190, 30, fill=(150, 160, 175, 255), width=7)
        p.poly([(90, 92), (140, 30), (290, 30), (340, 92)], fill=(150, 160, 175, 255), width=7)
        p.circle(110, 195, 36, fill=BLACK, outline=None)
        p.circle(310, 195, 36, fill=BLACK, outline=None)
        for i, (x, y) in enumerate(((330, 20), (360, -10), (310, -30))):
            p.circle(x, y + 40, 22 + i * 4, fill=(200, 200, 205, 220), outline=None)
    return g.sprite(420, 240, d)


def doors_row(c, opened=None, dim=(), y=640, t0s=(0, 0, 0), sfx=False):
    els = []
    for i, L in enumerate("ABC"):
        im = door(L, open_=(L == opened))
        if L in dim:
            im = im.copy()
            im.putalpha(im.getchannel("A").point(lambda v: v * 0.35))
        els.append(El(im, 220 + i * 320, y, t0s[i], sfx=sfx and t0s[i] > 0))
    return els


# ---------------------------------------------------------------- scenes
def hook(c):
    t_loss = c.kw("เกือบ")
    return bg("dark"), [
        El(g.label_text("โบนัส vs หนี้", 130, fill=YELLOW, stroke=12), 540, 300, 0, anim="none", sfx=False),
        fly(envelope(), 290, 640, 0.05, dx=-700),
        fly(card_bill(), 790, 640, c.kw("บัตร"), dx=700),
        El(g.label_text("=", 120, fill=WHITE, stroke=8), 540, 640, c.kw("บัตร") + 0.2, sfx=False),
        El(g.label_text("เก็บไว้เฉยๆ", 70, fill=WHITE, stroke=8), 540, 880, c.kw("เก็บ")),
        El(g.label_text("-฿4,700 / ปี", 140, fill=RED, stroke=12, stroke_fill=WHITE), 540, 1040, t_loss, shake=3),
        El(g.symbol("?", col=YELLOW, size=140), 960, 380, 0.4, bob=10, sfx=False),
    ]


def doors(c):
    t = c.kw("ทาย")
    return bg("room_p"), [
        top("ใช้หนี้ หรือ เก็บเงิน?", t0=0),
        *doors_row(c, t0s=(c.kw("ทางเลือก"), c.kw("ทางเลือก") + 0.2, c.kw("ทางเลือก") + 0.4), sfx=True),
        El(g.stamp("ทายก่อน!", size=80), 540, 960, t),
        El(ch("girl", "smile", "think", scale=0.6), 160, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def door_a(c):
    t_75 = c.kw("เจ็ด")
    return bg("class"), [
        El(g.pill("A  เก็บทั้งหมด", bg=DOOR_COLS["A"], fg=WHITE, size=54), 540, 470, 0.1),
        El(chalk("ออมทรัพย์ ~0.25% / ปี", 60), 540, 610, c.kw("ออมทรัพย์")),
        El(chalk("30,000 × 0.25%", 52, CHALK, "SemiBold"), 540, 790, c.kw("หมื่น")),
        El(chalk("ได้ดอก +฿75", 110, CHALK_GREEN), 540, 920, t_75),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def door_a2(c):
    t_loss = c.kw("สี่")
    return bg("class"), [
        El(g.pill("A  เก็บทั้งหมด", bg=DOOR_COLS["A"], fg=WHITE, size=54), 540, 300, 0, sfx=False),
        El(chalk("ได้ดอก +฿75", 70, CHALK_GREEN), 540, 470, 0, anim="none", sfx=False),
        El(chalk("หนี้บัตร ดอก 16% / ปี", 60), 540, 600, c.kw("สิบ")),
        El(chalk("เสียดอก ~฿4,800", 96, CHALK_RED), 540, 760, t_loss, shake=2),
        El(chalk("(ประมาณ ยอดหนี้คงที่ทั้งปี / ตัวอย่าง)", 34, CHALK, "Medium"), 540, 860, t_loss + 0.3, sfx=False),
        El(g.pill("ได้น้อย เสียเยอะ", bg=RED, fg=WHITE, size=60), 540, 980, c.kw("น้อย")),
        El(ch("boy", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def door_b(c):
    return bg("room_l"), [
        top("B  ปิดหนี้ทั้งหมด", col=DOOR_COLS["B"], fg=WHITE, t0=0),
        El(door("B", open_=True), 760, 640, 0.1),
        El(card_bill("฿0"), 420, 600, c.kw("ปิด")),
        El(g.checkmark(60), 600, 480, c.kw("หยุด")),
        El(g.pill("ดอกหยุดเดินทันที", bg=GREEN, fg=WHITE, size=54), 540, 900, c.kw("หยุด")),
        El(ch("girl", "happy", "up", scale=0.62), 420, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def door_b2(c):
    t_sw = c.kw("รูด")
    return bg("room_l"), [
        top("B  แต่...", col=DOOR_COLS["B"], fg=WHITE, t0=0),
        El(broken_car(), 720, 560, c.kw("รถ"), shake=2),
        El(g.bubble("ป่วยอีก!", size=46, tail="left"), 380, 520, c.kw("ป่วย")),
        El(g.pill("เงินสำรอง ฿0", bg=WHITE, fg=RED, size=56), 540, 760, c.kw("เงินสำรอง")),
        El(g.pill("รูดบัตรใหม่ → หนี้กลับมา", bg=RED, fg=WHITE, size=54), 540, 900, t_sw),
        El(ch("girl", "shock", "down", scale=0.62), 420, 1180, 0, anim="none", shake=2, sfx=False),
    ]


def door_c(c):
    t_pay = c.kw("โปะ")
    return bg("room_p"), [
        top("C  แบ่งเงิน", col=DOOR_COLS["C"], fg=WHITE, t0=0),
        El(envelope(), 540, 500, 0.1, sfx=False),
        El(arrow_split(), 540, 690, c.kw("แบ่ง"), anim="wipe"),
        El(cash_stack("สำรองฉุกเฉิน", (80, 175, 110, 255)), 320, 880, c.kw("ฉุกเฉิน")),
        El(cash_stack("โปะหนี้ดอกแพง", (235, 110, 90, 255)), 760, 880, t_pay),
        El(ch("boy", "smile", "point", scale=0.55), 120, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def arrow_split():
    w, h = 600, 140

    def d(p):
        p.line([(300, 10), (300, 50)], fill=YELLOW, width=16)
        p.line([(300, 50), (110, 110)], fill=YELLOW, width=16)
        p.line([(300, 50), (490, 110)], fill=YELLOW, width=16)
        p.poly([(80, 95), (130, 85), (105, 135)], fill=YELLOW, outline=None)
        p.poly([(520, 95), (470, 85), (495, 135)], fill=YELLOW, outline=None)
    return g.sprite(w, h, d)


def answer(c):
    t_c, t_b, t_a = c.kw("ซี"), c.kw("บี"), c.kw("เอ")
    return bg("class"), [
        top("เฉลย!", col=GREEN, fg=WHITE, t0=0),
        El(chalk("ยังไม่มีเงินสำรอง", 54), 380, 480, c.kw("เงินสำรอง")),
        El(g.pill("C ปลอดภัยสุด", bg=DOOR_COLS["C"], fg=WHITE, size=50), 790, 480, t_c),
        El(chalk("มีเงินสำรองแล้ว", 54), 380, 640, c.kw("อยู่แล้ว")),
        El(g.pill("B คุ้มสุด", bg=DOOR_COLS["B"], fg=WHITE, size=50), 790, 640, t_b),
        El(chalk("หนี้ยังดอกสูง", 54), 380, 800, c.kw("ส่วน")),
        El(g.pill("A ไม่คุ้ม", bg=GREY, fg=WHITE, size=50), 790, 800, t_a),
        El(ch("girl", "happy", "up", scale=0.6), 140, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def zero(c):
    return bg("living_y"), [
        top("ข้อยกเว้น", t0=0),
        El(g.label_text("ผ่อน 0%", 140, fill=GREEN, stroke=10, stroke_fill=WHITE), 540, 640, c.kw("ผ่อน")),
        El(g.pill("ไม่ต้องรีบโปะ", bg=WHITE, size=56), 540, 800, c.kw("รีบ")),
        El(g.pill("จ่ายตรงงวดก็พอ", bg=GREEN, fg=WHITE, size=56), 540, 920, c.kw("งวด")),
        El(ch("boy", "smile", "point", flip=True, scale=0.62), 820, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def todo(c):
    t_buy = c.kw("ซื้อ")
    rows = (("บัตรเครดิต 16%", CHALK_RED), ("สินเชื่อส่วนบุคคล", YELLOW), ("ผ่อน 0%", CHALK_GREEN))
    els = [top("ก่อนตัดสินใจ", t0=0),
           El(chalk("เรียงหนี้ ดอกแพง → ถูก", 64), 540, 460, c.kw("เรียง"))]
    for i, (t, col) in enumerate(rows):
        els.append(El(chalk(f"{i + 1}. {t}", 56, col), 540, 580 + i * 95, c.kw("แพง") + i * 0.25))
    els += [El(g.pill("โปะตัวแพงก่อน", bg=YELLOW, size=50), 540, 880, c.kw("โปะ")),
            El(chalk("อย่าเพิ่งใช้โบนัสช้อปจนหมด", 50, CHALK_RED), 540, 990, t_buy),
            El(ch("girl", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False)]
    return bg("class"), els


def hotline(c):
    return bg("living_y"), [
        top("หนี้เยอะ จ่ายไม่ไหว?", t0=0),
        El(g.hotline("1213", "ศูนย์คุ้มครองฯ แบงก์ชาติ"), 540, 800, c.kw("แบงก์ชาติ")),
        El(ch("girl", "smile", "phone", scale=0.62), 560, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("room_l"), [
        top("คุณเลือกทางไหน?", t0=0),
        *doors_row(c, y=700, t0s=(c.kw("เอ"), c.kw("บี"), c.kw("ซี")), sfx=True),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1170, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1170, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1170, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เลือก C!", size=42, tail="left"), 300, 900, t_c),
        El(g.bubble("ปิดหนี้เลย B!", size=42, tail="right"), 790, 900, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, doors, door_a, door_a2, door_b, door_b2, door_c, answer, zero,
                                  todo, hotline, ask, follow]}
