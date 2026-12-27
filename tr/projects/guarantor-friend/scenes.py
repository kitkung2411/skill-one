"""Scenes for ค้ำประกันให้เพื่อน เสี่ยงแค่ไหน (domino format)."""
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


def bg_room_g():  # pale butter wall: tall bookshelf left, floor lamp right
    im = base_room((248, 240, 212), (200, 150, 104))

    def draw(p):
        p.rect(30, 700, 230, FLOOR_Y, fill=WOOD, width=6)
        for y in (800, 900, 1000, 1100):
            p.line([(30, y), (230, y)], width=5)
        cols = [(220, 90, 90, 255), (90, 140, 210, 255), (240, 190, 80, 255), (110, 180, 120, 255)]
        for r, y in enumerate((800, 900, 1000)):
            for k in range(4):
                x = 50 + k * 42
                p.rect(x, y - 78 + (k % 2) * 10, x + 32, y, fill=cols[(k + r) % 4], width=3)
        p.line([(960, 760), (960, FLOOR_Y - 10)], width=8)
        p.rect(920, FLOOR_Y - 14, 1000, FLOOR_Y, fill=BLACK, outline=None)
        p.poly([(900, 760), (1020, 760), (990, 680), (930, 680)], fill=(250, 220, 150, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_s():  # soft sky wall: window with curtains, coat rack, small stool
    im = base_room((226, 236, 246), (190, 144, 100))

    def draw(p):
        p.rect(380, 640, 700, 900, fill=(200, 230, 250, 255), width=7)
        p.line([(540, 640), (540, 900)], width=6)
        p.line([(380, 770), (700, 770)], width=6)
        p.rect(340, 620, 400, 930, fill=(240, 150, 120, 255), width=5)
        p.rect(680, 620, 740, 930, fill=(240, 150, 120, 255), width=5)
        p.line([(320, 620), (760, 620)], width=8)
        p.line([(990, 820), (990, FLOOR_Y)], fill=WOOD, width=10)
        p.line([(950, 860), (1030, 860)], fill=WOOD, width=8)
        p.ellipse(1010, 870, 1060, 960, fill=(90, 120, 180, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_m():  # mint living room: armchair right, round rug, two frames
    im = base_room((226, 242, 232), (204, 158, 110))

    def draw(p):
        p.rect(130, 380, 330, 540, fill=WHITE, width=6)
        p.rect(146, 396, 314, 524, fill=(250, 200, 150, 255), outline=None)
        p.rect(750, 400, 930, 520, fill=WHITE, width=6)
        p.rect(766, 416, 914, 504, fill=(170, 200, 240, 255), outline=None)
        p.ellipse(220, 1210, 860, 1290, fill=(240, 180, 120, 255), width=5)
        p.rrect(900, 980, 1070, FLOOR_Y, 24, fill=(230, 120, 100, 255), width=6)
        p.rrect(880, 1030, 940, FLOOR_Y, 18, fill=(210, 100, 85, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_m():  # same chalkboard; plant + book stack on right instead of the clock
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        for i, col in enumerate(((220, 90, 90, 255), (90, 140, 210, 255), (240, 190, 80, 255))):
            p.rect(860 - i * 6, 290 - i * 34, 980 + i * 4, 322 - i * 34, fill=col, width=4)
        p.rrect(140, 230, 210, 322, 10, fill=(230, 160, 110, 255), width=5)
        p.ellipse(125, 160, 225, 240, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_m, "room_g": bg_room_g,
       "room_s": bg_room_s, "living_m": bg_living_m}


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
DOM_COLS = [(250, 250, 250, 255), (255, 214, 90, 255)]


@lru_cache(maxsize=None)
def domino(n, col=0):
    w, h = 76, 180

    def d(p):
        p.rrect(5, 5, w - 5, h - 5, 14, fill=DOM_COLS[col], width=6)
        p.line([(14, h / 2), (w - 14, h / 2)], width=5)
        p.text(w / 2, h * 0.27, str(n), 46, fill=BLACK)
        p.circle(w / 2, h * 0.73, 10, fill=RED, outline=None)
    return g.sprite(w, h, d)


def domino_row(c, fallen, falling_t=None, y=560, x0=330, gap=118, n=5, stop5=False):
    """fallen: how many already down; the next one (index `fallen`) topples at falling_t."""
    els = []
    for i in range(n):
        im = domino(i + 1, 1 if i == fallen and falling_t is not None else 0)
        px = x0 + i * gap + im.width
        if i < fallen:
            t0 = -1.0
        elif i == fallen and falling_t is not None:
            t0 = falling_t
        else:
            t0 = 1e9
        e = El(im, px, y, t0, anim="topple", sfx=(i == fallen and falling_t is not None))
        e.max_ang = 35
        els.append(e)
    return els


def contract(lines, w=560, h=640, title="สัญญาค้ำประกัน", hi=None):
    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 18, fill=WHITE, width=6)
        p.text(w / 2, 70, title, 50, fill=NAVY)
        p.line([(40, 120), (w - 40, 120)], fill=GREY, width=3)
        y = 180
        for i, l in enumerate(lines):
            if hi is not None and i == hi:
                p.rrect(26, y - 34, w - 26, y + 34, 12, fill=(255, 236, 140, 255), outline=None)
            p.text(w / 2, y, l, 38, fill=BLACK, weight="SemiBold")
            y += 80
        for k in range(2):
            p.line([(60, y + k * 50), (w - 60, y + k * 50)], fill=(200, 200, 210, 255), width=4)
        p.line([(w - 260, h - 80), (w - 50, h - 80)], width=4)
        p.text(w - 155, h - 50, "ผู้ค้ำประกัน", 28, fill=GREY, weight="Medium")
    return g.sprite(w, h, d)


def signature(w=220, h=90):
    def d(p):
        pts = [(10, 60), (40, 20), (60, 70), (90, 25), (115, 65), (140, 30), (170, 60), (205, 40)]
        p.line(pts, fill=BLUE, width=7)
    return g.sprite(w, h, d)


def summons():
    w, h = 520, 420

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 16, fill=(255, 250, 235, 255), width=6)
        p.rect(6, 6, w - 6, 100, fill=RED, width=6)
        p.text(w / 2, 56, "หมายเรียก", 56, fill=WHITE)
        p.text(w / 2, 170, "คดีผิดสัญญาค้ำประกัน", 38, fill=BLACK, weight="SemiBold")
        p.rrect(60, 230, w - 60, 320, 16, fill=(255, 225, 225, 255), outline=RED, width=5)
        p.text(w / 2, 276, "จำเลย: คุณ", 56, fill=RED)
        p.text(w / 2, 370, "(ภาพจำลอง)", 30, fill=GREY, weight="Medium")
    return g.sprite(w, h, d)


def car():
    def d(p):
        p.rrect(20, 90, 400, 190, 30, fill=(90, 140, 210, 255), width=7)
        p.poly([(90, 92), (140, 30), (290, 30), (340, 92)], fill=(90, 140, 210, 255), width=7)
        p.poly([(120, 88), (155, 45), (210, 45), (210, 88)], fill=(210, 235, 250, 255), width=5)
        p.poly([(225, 88), (225, 45), (280, 45), (315, 88)], fill=(210, 235, 250, 255), width=5)
        p.circle(110, 195, 36, fill=BLACK, outline=None)
        p.circle(310, 195, 36, fill=BLACK, outline=None)
        p.circle(110, 195, 14, fill=GREY, outline=None)
        p.circle(310, 195, 14, fill=GREY, outline=None)
    return g.sprite(420, 240, d)


def salary_bar():
    w, h = 860, 200

    def d(p):
        p.rrect(6, 30, 470, 150, 20, fill=(90, 190, 120, 255), width=6)
        p.rrect(470, 30, w - 6, 150, 20, fill=(235, 90, 90, 255), width=6)
        p.text(238, 72, "฿20,000 แรก", 44, fill=WHITE)
        p.text(238, 122, "อายัดไม่ได้", 34, fill=WHITE, weight="SemiBold")
        p.text(665, 72, "ส่วนที่เกิน", 44, fill=WHITE)
        p.text(665, 122, "อายัดได้", 34, fill=WHITE, weight="SemiBold")
        p.text(w / 2, 185, "เงินเดือนลูกจ้างเอกชน  (ป.วิ.พ. ม.302)", 30, fill=CHALK, weight="Medium")
    return g.sprite(w, h, d)


def arrow_back(w=520, col=YELLOW):
    def d(p):
        p.arc(20, 20, w - 20, 260, 200, 340, fill=col, width=18)
        p.poly([(18, 110), (70, 80), (78, 150)], fill=col, outline=None)
    return g.sprite(w, 200, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_sue = c.kw("ฟ้อง")
    return bg("dark"), [
        El(g.label_text("เซ็นค้ำให้เพื่อน", 120, fill=YELLOW, stroke=12), 540, 300, 0, anim="none", sfx=False),
        El(contract(["ค้ำหนี้: สินเชื่อรถ", "ผู้กู้: เพื่อนรัก"]), 540, 800, 0, anim="none", sfx=False),
        El(signature(), 750, 1010, c.kw("เซ็น"), anim="wipe"),
        fly(summons(), 560, 760, t_sue, dx=900, shake=3),
        El(g.label_text("อาจเป็นเราเอง!", 96, fill=WHITE, stroke=10, stroke_fill=RED), 540, 1180, c.kw("เรา"), sfx=False),
        El(g.symbol("!", col=RED, size=150), 120, 560, t_sue + 0.2, bob=10, sfx=False),
        El(g.symbol("!", col=RED, size=150), 960, 600, t_sue + 0.3, bob=10, sfx=False),
    ]


def intro(c):
    return bg("room_g"), [
        top("ลายเซ็นเดียว ล้มได้แค่ไหน?", t0=0),
        *domino_row(c, 0, None, y=560),
        El(car(), 760, 790, c.kw("รถ")),
        El(g.pill("กู้ซื้อรถ ฿500,000", bg=WHITE, size=50), 760, 960, c.kw("แสน")),
        El(chalk("(ตัวอย่าง)", 32, GREY, "Medium"), 760, 1030, c.kw("แสน") + 0.2, sfx=False),
        El(g.bubble("ช่วยเซ็นค้ำหน่อยนะ", size=44, tail="left"), 420, 800, c.kw("ขอให้")),
        El(ch("boy", "smile", "point", scale=0.62), 330, 1180, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "worry", "down", flip=True, scale=0.62), 560, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def d1(c):
    return bg("class"), [
        *header(1, "เพื่อนผิดนัด"),
        *domino_row(c, 0, c.kw("ล้ม"), y=600),
        El(chalk("เจ้าหนี้ต้องแจ้งคนค้ำเป็นหนังสือ", 54), 540, 700, c.kw("หนังสือ")),
        El(chalk("ภายใน 60 วัน", 120, YELLOW), 540, 840, c.kw("หกสิบ")),
        El(chalk("นับจากวันที่ลูกหนี้ผิดนัด  (ป.พ.พ. ม.686)", 38, CHALK, "Medium"), 540, 950, c.kw("วัน", after=c.kw("หกสิบ")), sfx=False),
        El(ch("officer", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d1_late(c):
    t_int, t_pr = c.kw("ดอกเบี้ย"), c.kw("เงินต้น")
    return bg("class"), [
        top("ถ้าแจ้งช้าเกิน 60 วัน", col=(255, 170, 170, 255), t0=0),
        El(chalk("ดอกเบี้ย + ค่าปรับ", 66), 400, 520, t_int),
        El(chalk("ที่เกิดหลังจากนั้น", 40, CHALK, "Medium"), 400, 600, t_int + 0.2, sfx=False),
        El(g.pill("ไม่ต้องจ่าย", bg=GREEN, fg=WHITE, size=52), 800, 550, c.kw("ไม่ต้อง")),
        El(chalk("เงินต้น", 80), 400, 790, t_pr),
        El(g.pill("ยังต้องจ่าย", bg=RED, fg=WHITE, size=52), 800, 790, c.kw("รับ", after=t_pr)),
        El(chalk("ป.พ.พ. ม.686 วรรคสอง", 36, CHALK, "Medium"), 540, 940, c.kw("รับ", after=t_pr) + 0.3, sfx=False),
        El(ch("girl", "worry", "think", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d2(c):
    return bg("room_s"), [
        *header(2, "เจ้าหนี้มาทวงเรา"),
        *domino_row(c, 1, c.kw("ล้ม"), y=560),
        El(g.bubble("จ่ายแทนเพื่อนมาเลย!", size=46, bg=(255, 230, 230, 255), fg=RED, tail="right"), 680, 720, c.kw("ทวง")),
        El(g.bubble("ไปทวงเพื่อนก่อนสิ!", size=46, tail="left"), 390, 880, c.kw("ก่อน")),
        El(ch("officer", "angry", "point", flip=True, scale=0.64), 800, 1180, 0, anim="none", shake=1, sfx=False),
        El(ch("girl", "angry", "hip", scale=0.64), 280, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def d2_law(c):
    t_ex = c.kw("ยกเว้น")
    return bg("class"), [
        top("กฎหมายแก้ใหม่ ปี 2557", t0=0),
        El(chalk("คนค้ำ ≠ ลูกหนี้ร่วม", 96, YELLOW), 540, 500, c.kw("ลูกหนี้ร่วม")),
        El(chalk("สัญญาที่ให้คนค้ำรับผิดแบบลูกหนี้ร่วม = โมฆะ", 40, CHALK, "Medium"), 540, 600, c.kw("ลูกหนี้ร่วม") + 0.3, sfx=False),
        El(chalk("(ป.พ.พ. ม.681/1, ม.688)", 36, CHALK, "Medium"), 540, 660, c.kw("ลูกหนี้ร่วม") + 0.4, sfx=False),
        El(chalk("ยกเว้น", 64, CHALK_RED), 540, 790, t_ex),
        El(chalk("เพื่อนล้มละลาย  /  หาตัวไม่เจอ", 58, CHALK_RED), 540, 900, c.kw("ล้มละลาย")),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d3(c):
    t_sz = c.kw("ยึดทรัพย์")
    return bg("class"), [
        *header(3, "ไม่มีใครจ่าย"),
        *domino_row(c, 2, c.kw("ล้ม"), y=560),
        El(chalk("เจ้าหนี้ฟ้องคนค้ำได้", 64, CHALK_RED), 540, 650, c.kw("ฟ้อง")),
        El(chalk("ยึดทรัพย์ / อายัดเงินเดือน", 60, YELLOW), 540, 760, t_sz),
        El(salary_bar(), 540, 900, c.kw("เกิน")),
        El(g.gavel(), 900, 1200, c.kw("ศาล")),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def d3_cap(c):
    return bg("class"), [
        El(chalk("แต่จ่ายไม่เกิน", 70), 540, 420, 0.05),
        El(chalk("วงเงินในสัญญา", 120, YELLOW), 540, 540, c.kw("วงเงิน")),
        El(scaled(contract(["ค้ำหนี้: สินเชื่อรถ", "วงเงินสูงสุด ฿500,000"], hi=1), 0.6), 540, 840, c.kw("สัญญา")),
        El(chalk("ป.พ.พ. ม.681", 34, CHALK, "Medium"), 860, 1010, c.kw("สัญญา") + 0.3, sfx=False),
        El(ch("girl", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d4(c):
    t_back = c.kw("ไล่เบี้ย")
    return bg("room_g"), [
        *header(4, "เราจ่ายแทนแล้ว"),
        *domino_row(c, 3, c.kw("ล้ม"), y=560),
        El(g.bill(), 330, 760, c.kw("จ่าย")),
        El(arrow_back(), 560, 700, t_back, anim="wipe"),
        El(g.pill("ไล่เบี้ยคืนได้ (ม.693)", bg=YELLOW, size=46), 560, 820, t_back),
        El(g.pill("ต้องตามเอง ฟ้องเอง", bg=WHITE, size=44), 390, 930, c.kw("ต้องตาม")),
        El(g.bubble("ไม่มีเงินเลย...", size=42, tail="right"), 830, 910, c.kw("มีเงิน")),
        El(ch("girl", "worry", "down", scale=0.62), 320, 1180, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "worry", "down", flip=True, scale=0.62), 860, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def good_news(c):
    t_rel = c.kw("หลุด")
    t_c = c.kw("ศาลฎีกา")
    return bg("class"), [
        top("ข่าวดี!", col=GREEN, fg=WHITE, t0=0),
        El(chalk("เจ้าหนี้ยืดเวลาผ่อนให้เพื่อน", 60), 540, 450, c.kw("ยืดเวลา")),
        El(chalk("โดยคนค้ำไม่ได้ตกลงด้วย", 52, CHALK), 540, 540, c.kw("ตกลง")),
        El(chalk("= หลุดจากการค้ำ!", 100, CHALK_GREEN), 540, 670, t_rel),
        El(chalk("ป.พ.พ. ม.700", 36, CHALK, "Medium"), 540, 760, t_rel + 0.3, sfx=False),
        El(chalk("คดีจริง: พักหนี้ช่วงโควิด ไม่ถามคนค้ำ", 46, YELLOW), 540, 870, c.kw("โควิด")),
        El(chalk("ศาลฎีกา: คนค้ำไม่ต้องรับผิด (ฎีกา 2528/2567)", 38, WHITE, "SemiBold"), 540, 960, t_c),
        El(g.gavel(), 900, 1200, t_c + 0.15, sfx=False),
        El(ch("girl", "happy", "up", scale=0.6), 160, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def before_sign(c):
    t_no = c.kw("อย่า")
    return bg("room_s"), [
        top("ก่อนเซ็น", t0=0),
        El(contract(["ค้ำหนี้: สินเชื่อรถ", "วงเงินสูงสุด ฿500,000"], hi=0), 600, 720, 0.1, sfx=False),
        El(g.magnifier(), 820, 560, c.kw("ค้ำ"), bob=6),
        El(g.pill("ต้องจ่ายแทนทั้งก้อน ไหวไหม?", bg=YELLOW, size=48), 560, 1100, c.kw("ไหว")),
        El(g.stamp("ไม่ไหว อย่าเซ็น!", size=72), 600, 760, t_no),
        El(ch("girl", "worry", "think", scale=0.6), 160, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def hotline(c):
    return bg("room_s"), [
        top("มีปัญหากับสถาบันการเงิน", t0=0),
        El(g.hotline("1213", "ศูนย์คุ้มครองฯ แบงก์ชาติ"), 540, 760, c.kw("แบงก์ชาติ")),
        El(ch("girl", "smile", "phone", scale=0.62), 280, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_m"), [
        top("คุณเคยไหม?", t0=0),
        El(g.pill("เคยค้ำให้ใครไหม?", bg=WHITE, size=56), 540, 720, c.kw("ค้ำ")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เพื่อนจ่ายครบ!", size=42, tail="left"), 310, 920, t_c),
        El(g.bubble("โดนฟ้องแทน...", size=42, tail="right"), 780, 920, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, intro, d1, d1_late, d2, d2_law, d3, d3_cap, d4, good_news,
                                  before_sign, hotline, ask, follow]}
