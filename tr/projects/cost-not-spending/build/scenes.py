"""Scenes for ประหยัดผิดจุด (checkpoint-gates format, chibi A4, board B2, soft edit, ring R9+R15 w/ moods, summary card)."""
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


def bg_garage2():  # light garage corner: car lift sign, oil cans, tool board (top-right clear)
    im = base_room((234, 236, 238), (186, 140, 98))

    def draw(p):
        p.rect(60, 420, 360, 600, fill=(210, 180, 140, 255), width=6)
        for r in range(3):
            for k in range(6):
                p.circle(85 + k * 50, 450 + r * 60, 5, fill=(150, 120, 90, 255), outline=None)
        p.line([(110, 470), (110, 570)], fill=RED, width=10)
        p.circle(250, 520, 30, fill=None, outline=(120, 120, 130, 255), width=8)
        for i, col in enumerate(((230, 80, 70, 255), (250, 200, 60, 255), (60, 120, 200, 255))):
            x = 820 + i * 80
            p.rrect(x, 1090, x + 60, FLOOR_Y, 10, fill=col, width=5)
            p.rect(x + 18, 1074, x + 42, 1092, fill=(80, 80, 90, 255), width=3)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_clinic():  # mint clinic-style room: health poster, height chart, plant (top-right clear)
    im = base_room((222, 242, 236), (198, 152, 108))

    def draw(p):
        p.rect(80, 400, 300, 640, fill=WHITE, width=6)
        p.rect(170, 440, 210, 560, fill=(240, 90, 90, 255), outline=None)
        p.rect(130, 480, 250, 520, fill=(240, 90, 90, 255), outline=None)
        p.rect(880, 640, 940, FLOOR_Y, fill=WHITE, width=5)
        for k in range(10):
            p.line([(880, 680 + k * 50), (905 if k % 2 else 920, 680 + k * 50)], width=3)
        p.rrect(980, 1080, 1060, FLOOR_Y, 12, fill=(230, 160, 110, 255), width=5)
        p.ellipse(970, 980, 1070, 1090, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_p():  # peach living room: sofa left, side table + lamp right
    im = base_room((248, 232, 220), (204, 156, 110))

    def draw(p):
        p.rrect(40, 1000, 480, FLOOR_Y, 26, fill=(110, 160, 200, 255), width=6)
        p.rrect(40, 940, 480, 1030, 24, fill=(130, 180, 215, 255), width=6)
        p.rect(840, 1040, 1020, 1065, fill=WOOD, width=5)
        p.rect(860, 1065, 878, FLOOR_Y, fill=WOOD, width=4); p.rect(982, 1065, 1000, FLOOR_Y, fill=WOOD, width=4)
        p.line([(930, 1040), (930, 960)], width=6)
        p.poly([(890, 960), (970, 960), (950, 905), (910, 905)], fill=(250, 220, 150, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_gate():  # board B2 + checkpoint imagery: boom barrier, traffic cones, piggy bank (top-right clear)
    im = base_room((242, 236, 226), (190, 142, 98))

    def draw(p):
        p.rect(60, 250, 90, 320, fill=(200, 205, 215, 255), width=4)
        for k in range(6):
            col = RED if k % 2 == 0 else WHITE
            p.rect(90 + k * 60, 258, 150 + k * 60, 278, fill=col, outline=None)
        p.rect(90, 258, 450, 278, fill=None, width=4)
        for x in (560, 640):
            p.poly([(x - 26, 318), (x + 26, 318), (x + 8, 250), (x - 8, 250)], fill=(250, 140, 60, 255), width=4)
            p.rect(x - 16, 280, x + 16, 290, fill=WHITE, outline=None)
        chibi.board_b2(p)
        p.ellipse(860, 1090, 1010, FLOOR_Y + 6, fill=(245, 160, 180, 255), width=5)
        p.rrect(915, 1084, 955, 1094, 4, fill=BLACK, outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"dark": g.bg_dark, "class": bg_class_gate, "garage": bg_garage2, "clinic": bg_clinic, "living": bg_living_p}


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
def car(broken=False):
    def d(p):
        col = (150, 160, 175, 255) if broken else (90, 140, 210, 255)
        p.rrect(20, 90, 400, 190, 30, fill=col, width=7)
        p.poly([(90, 92), (140, 30), (290, 30), (340, 92)], fill=col, width=7)
        p.poly([(120, 88), (155, 45), (210, 45), (210, 88)], fill=(210, 235, 250, 255), width=5)
        p.poly([(225, 88), (225, 45), (280, 45), (315, 88)], fill=(210, 235, 250, 255), width=5)
        for x in (110, 310):
            p.circle(x, 195, 36, fill=BLACK, outline=None); p.circle(x, 195, 14, fill=GREY, outline=None)
        if broken:
            for i, (x, y) in enumerate(((330, 30), (360, 0), (310, -20))):
                p.circle(x, y + 40, 22 + i * 4, fill=(200, 200, 205, 220), outline=None)
    return g.sprite(420, 250, d)


def bars_cost():
    w, h = 820, 360

    def d(p):
        p.rrect(110, 250, 290, 320, 14, fill=GREEN, width=5)
        p.text(200, 285, "เช็กระยะ", 36, fill=WHITE)
        p.rrect(520, 40, 700, 320, 14, fill=(235, 90, 90, 255), width=5)
        p.text(610, 180, "ซ่อมใหญ่", 40, fill=WHITE)
        p.text(610, 230, "?", 60, fill=YELLOW)
        p.line([(300, 240), (500, 80)], fill=CHALK_Y, width=8)
        p.poly([(500, 80), (470, 84), (490, 108)], fill=CHALK_Y, outline=None)
    return g.sprite(w, h, d)


def stetho():
    def d(p):
        p.arc(30, 10, 190, 170, 200, 340, width=10)
        p.line([(110, 160), (110, 220)], width=10)
        p.circle(110, 240, 30, fill=(150, 200, 240, 255), width=6)
    return g.sprite(220, 290, d)


def clipboard(mark=False):
    def d(p):
        p.rrect(10, 30, 270, 360, 18, fill=WHITE, width=6)
        p.rrect(90, 10, 190, 50, 10, fill=(150, 155, 165, 255), width=5)
        for k in range(5):
            p.line([(40, 100 + k * 50), (240, 100 + k * 50)], fill=(200, 200, 210, 255), width=5)
        if mark:
            p.circle(200, 200, 38, fill=None, outline=RED, width=7)
            p.text(200, 202, "!", 50, fill=RED)
    return g.sprite(280, 370, d)


def book_stack():
    def d(p):
        for i, col in enumerate(((220, 90, 90, 255), (90, 140, 210, 255), (240, 190, 80, 255))):
            p.rrect(20 + i * 8, 180 - i * 60, 260 - i * 8, 236 - i * 60, 10, fill=col, width=5)
        p.poly([(140, 0), (240, 40), (140, 80), (40, 40)], fill=(60, 64, 80, 255), width=5)
    return g.sprite(280, 250, d)


def up_arrow_chart():
    def d(p):
        for i, hh in enumerate((60, 110, 170, 240)):
            p.rrect(30 + i * 80, 280 - hh, 90 + i * 80, 280, 10, fill=(90, 190, 120, 255), width=5)
        p.line([(40, 220), (330, 30)], fill=YELLOW, width=10)
        p.poly([(330, 30), (300, 34), (320, 60)], fill=YELLOW, outline=None)
    return g.sprite(360, 300, d)


def scale_triple():
    w, h = 860, 220
    items = (("เงิน", (245, 200, 60, 255)), ("เวลา", (150, 200, 240, 255)), ("สุขภาพ", (240, 120, 120, 255)), ("โอกาส", (120, 200, 140, 255)))

    def d(p):
        for i, (t, col) in enumerate(items):
            x = 110 + i * 215
            p.circle(x, 90, 70, fill=col, width=6)
            p.text(x, 92, t, 40, fill=BLACK)
    return g.sprite(w, h, d)


def gate_bar(n, label, open_=False):
    w, h = 900, 150

    def d(p):
        p.rrect(6, 10, 160, 140, 20, fill=YELLOW, width=6)
        p.text(83, 76, f"ด่าน {n}", 40, fill=BLACK)
        p.rrect(180, 20, w - 6, 130, 24, fill=WHITE, width=5)
        p.text(180 + (w - 186) / 2, 75, label, 38, fill=BLACK)
        if open_:
            p.circle(w - 40, 30, 26, fill=GREEN, width=4)
            p.line([(w - 54, 30), (w - 42, 42), (w - 24, 18)], fill=WHITE, width=7)
    return g.sprite(w, h, d)


def pots():
    w, h = 900, 380
    items = (("ใช้ชีวิต", "อาหาร เดินทาง ที่อยู่ หนี้", (240, 170, 90, 255)), ("ป้องกัน", "สุขภาพ บ้าน รถ เงินสำรอง", (90, 160, 220, 255)),
             ("อนาคต", "เกษียณ การศึกษา ทักษะ", (90, 190, 120, 255)), ("คุณภาพชีวิต", "พักผ่อน งานอดิเรก ครอบครัว", (240, 130, 160, 255)))

    def d(p):
        for i, (t, sub, col) in enumerate(items):
            x = 20 + i * 220
            p.rrect(x, 90, x + 200, 300, 30, fill=col, width=6)
            p.ellipse(x - 6, 60, x + 206, 120, fill=tuple(int(c * 0.85) for c in col[:3]) + (255,), width=6)
            p.text(x + 100, 180, t, 34, fill=WHITE)
            p.text(x + 100, 330, sub.split(" ")[0] + " " + sub.split(" ")[1], 28, fill=CHALK, weight="Medium")
            p.text(x + 100, 360, " ".join(sub.split(" ")[2:]), 28, fill=CHALK, weight="Medium")
    return g.sprite(w, h, d)


def summary_card():
    w, h = 920, 860
    rows = (("!", "บางรายจ่าย ยิ่งเลื่อน ยิ่งแพง", (240, 110, 110, 255)),
            ("?", "ถาม 3 ข้อก่อนตัดรายจ่าย", (250, 190, 60, 255)),
            ("✓", "แบ่งเงิน 4 กอง ไม่ต้องเท่ากัน", (90, 190, 120, 255)),
            ("✓", "เงินตึง: ของจำเป็น หนี้ เงินสำรอง ก่อน", (90, 190, 120, 255)))

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 40, fill=WHITE, width=8)
        p.rrect(6, 6, w - 6, 150, 40, fill=NAVY, width=8)
        p.rect(6, 100, w - 6, 150, fill=NAVY, outline=None)
        p.text(w / 2, 80, "สรุป: ประหยัดให้ถูกจุด", 56, fill=WHITE)
        for i, (ic, t, col) in enumerate(rows):
            y = 230 + i * 130
            p.circle(100, y, 40, fill=col, width=5)
            if ic == "✓":
                p.line([(80, y), (96, y + 18), (124, y - 18)], fill=WHITE, width=10)
            else:
                p.text(100, y + 2, ic, 56, fill=WHITE)
            p.text(535, y, t, 38, fill=BLACK)
        p.rrect(200, h - 130, w - 200, h - 40, 40, fill=YELLOW, width=6)
        p.text(w / 2, h - 85, "แคปเก็บไว้", 52, fill=BLACK)
    return g.sprite(w, h, d)


def piggy():
    def d(p):
        p.ellipse(30, 60, 330, 280, fill=(245, 160, 180, 255), width=7)
        p.ellipse(280, 130, 350, 200, fill=(235, 140, 160, 255), width=6)
        p.circle(305, 160, 6, fill=BLACK, outline=None); p.circle(325, 160, 6, fill=BLACK, outline=None)
        p.circle(240, 130, 10, fill=BLACK, outline=None)
        p.rrect(140, 50, 220, 66, 6, fill=BLACK, outline=None)
        for x in (90, 250):
            p.rect(x, 260, x + 40, 320, fill=(245, 160, 180, 255), width=6)
    return g.sprite(380, 330, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("แพง")
    return bg("dark"), [
        El(g.label_text("ประหยัดวันนี้ =", 120, fill=WHITE, stroke=12), 540, 420, 0, anim="none", sfx=False),
        El(g.label_text("แพงกว่าวันหน้า?", 120, fill=YELLOW, stroke=12), 540, 590, 0, anim="none", sfx=False),
        El(piggy(), 540, 850, 0, anim="none", bob=4, sfx=False),
        El(g.stamp("ประหยัดผิดจุด!", size=90), 540, 1100, t),
        *hit(t),
    ]


def trend(c):
    els = [top("ช่วงนี้คนระวังการใช้เงิน", t0=0)]
    for i, (txt, k) in enumerate((("ซื้อแต่ของจำเป็น", "จำเป็น"), ("รอโปร", "โปร"), ("หาที่ถูกกว่า", "ถูก"))):
        els.append(fly(g.pill(txt, bg=WHITE, size=52), 640, 470 + i * 120, c.kw(k), dx=700))
    els += [El(g.pill("แต่บางรายจ่าย ยิ่งตัด ยิ่งแพง", bg=RED, fg=WHITE, size=46), 660, 860, c.kw("ยิ่ง")),
            El(chalk("ที่มา: รายงานนโยบายการเงิน ธปท. ไตรมาส 3/2569", 30, (110, 110, 120, 255), "Medium"), 620, 1270, c.kw("ยิ่ง") + 0.3, sfx=False),
            El(person("girl", "think", "phone", s=0.8), 210, 1050, 0, anim="none", bob=3, sfx=False)]
    return bg("living"), els


def car_s(c):
    t_break = c.kw("พัง")
    return bg("garage"), [
        top("เรื่องที่ 1: เลื่อนเช็กรถ", col=(255, 170, 170, 255), t0=0),
        El(car(), 640, 680, 0.1, t1=t_break, sfx=False),
        El(car(broken=True), 640, 680, t_break, anim="none", shake=2),
        El(g.pill("เลื่อนเช็กระยะ", bg=WHITE, size=50), 640, 880, c.kw("เลื่อน")),
        El(g.pill("ค่าซ่อมอาจแพงกว่าหลายเท่า", bg=RED, fg=WHITE, size=50), 640, 1000, c.kw("หลายเท่า")),
        El(person("boy", "worry", "down", s=0.8), 200, 1050, 0, anim="none", bob=3, sfx=False),
    ]


def health(c):
    return bg("clinic"), [
        top("เรื่องที่ 2: เลื่อนตรวจสุขภาพ", col=(255, 170, 170, 255), t0=0),
        El(stetho(), 470, 640, c.kw("ตรวจ")),
        El(clipboard(mark=True), 700, 650, c.kw("ผิดปกติ")),
        El(g.pill("พลาดโอกาสเจอเร็ว", bg=RED, fg=WHITE, size=52), 660, 930, c.kw("เนิ่นๆ")),
        El(person("boy", "worry", "think", s=0.8), 200, 1050, 0, anim="none", bob=3, sfx=False),
    ]


def skill(c):
    return bg("living"), [
        top("เรื่องที่ 3: ไม่ลงทุนกับทักษะ", col=(255, 170, 170, 255), t0=0),
        El(book_stack(), 420, 640, c.kw("ทักษะ")),
        El(up_arrow_chart(), 760, 640, c.kw("โต")),
        El(g.xmark(56), 760, 640, c.kw("โต") + 0.4, sfx=False),
        El(g.pill("พลาดโอกาสเพิ่มรายได้", bg=RED, fg=WHITE, size=50), 660, 900, c.kw("รายได้")),
        El(person("boy", "think", "think", s=0.8), 200, 1050, 0, anim="none", bob=3, sfx=False),
    ]


def opp(c):
    return bg("class"), [
        El(chalk("ต้นทุนค่าเสียโอกาส", 90, CHALK_Y), 540, 470, c.kw("ต้นทุน")),
        El(chalk("(Opportunity Cost)", 40, CHALK, "Medium"), 540, 560, c.kw("ต้นทุน") + 0.3, sfx=False),
        El(chalk("สิ่งที่เสียไปจากการเลือกอีกทาง", 48, CHALK), 540, 660, c.kw("เลือก")),
        El(scale_triple(), 540, 860, c.kw("เวลา")),
        El(person("boy", "think", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def gates(c):
    t2, t3 = c.kw("ด่าน", 2), c.kw("ด่าน", 3)
    return bg("class"), [
        top("ผ่านด่าน 3 คำถาม ก่อนตัดรายจ่าย", t0=0),
        fly(gate_bar(1, "ไม่จ่ายวันนี้ วันหน้าเสียมากกว่าไหม?"), 540, 460, c.kw("ด่าน", 1), dx=-900),
        El(gate_bar(1, "ไม่จ่ายวันนี้ วันหน้าเสียมากกว่าไหม?", True), 540, 460, t2 - 0.3, anim="none", sfx=False),
        fly(gate_bar(2, "มีทางถูกกว่า ได้ผลใกล้เคียงไหม?"), 540, 640, t2, dx=900),
        El(chalk("เช่น ใช้สิทธิรักษาที่มี / คอร์สออนไลน์ฟรี", 38, CHALK_G), 540, 735, c.kw("เช่น")),
        El(gate_bar(2, "มีทางถูกกว่า ได้ผลใกล้เคียงไหม?", True), 540, 640, t3 - 0.3, anim="none", sfx=False),
        fly(gate_bar(3, "จ่ายแล้ว ยังพอค่าจำเป็น หนี้ เงินฉุกเฉินไหม?"), 540, 870, t3, dx=-900),
        El(g.pill("ไม่พอ → ค่อยๆ เก็บก่อน", bg=YELLOW, size=46), 540, 990, c.kw("ค่อยๆ")),
        El(person("boy", "smile", "point", s=0.72), 120, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def pots_s(c):
    return bg("class"), [
        top("แบ่งเงิน 4 กอง", col=GREEN, fg=WHITE, t0=0),
        El(pots(), 540, 620, c.kw("กอง")),
        El(chalk("ไม่ต้องเท่ากัน", 54, CHALK_Y), 540, 860, c.kw("เท่ากัน")),
        El(chalk("เงินตึง: ของจำเป็น + หนี้ + เงินสำรอง ก่อน", 42, CHALK), 540, 960, c.kw("ตึง")),
        El(person("boy", "happy", "up", s=0.72), 120, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def summary(c):
    return bg("living"), [El(summary_card(), 540, 720, 0.05)]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณเคยประหยัดผิดจุดไหม?", t0=0),
        El(piggy(), 540, 600, c.kw("ประหยัด")),
        El(person("girl", "smile", "phone", s=0.72), 300, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("boy", "smile", "wave", s=0.72), 540, 1060, 0, anim="none", bob=3, sfx=False),
        El(person("uncle", "smile", "down", s=0.72), 780, 1060, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เลื่อนเช็กรถ...", size=42, tail="left"), 300, 820, t_c),
        El(g.bubble("เคยเลย!", size=42, tail="right"), 790, 820, t_c + 0.4),
    ]


SCENES = {"hook": hook, "trend": trend, "car": car_s, "health": health, "skill": skill, "opp": opp,
          "gates": gates, "pots": pots_s, "summary": summary, "ask": ask}
