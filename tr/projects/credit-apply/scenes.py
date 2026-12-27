"""Scenes for สมัครสินเชื่อบ่อย กู้ไม่ผ่านจริงไหม (bank-officer view)."""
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


def base_room(wall, floor):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-100, g.W + 100, 160):
            p.line([(x, FLOOR_Y), (x, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_counter():  # bank counter as a room: queue display, counter desk across the lower wall
    im = base_room((232, 240, 250), (182, 192, 205))

    def draw(p):
        p.rrect(80, 330, 380, 450, 18, fill=(30, 40, 50, 255), width=6)
        p.text(230, 390, "คิว A027", 54, fill=(120, 255, 170, 255))
        p.rect(700, 330, 1000, 520, fill=(250, 250, 255, 255), width=7)
        p.text(850, 400, "สินเชื่อ", 52, fill=NAVY)
        p.text(850, 470, "บุคคล", 40, fill=GREY, weight="SemiBold")
        p.rect(0, 960, g.W, FLOOR_Y, fill=(120, 150, 200, 255), width=7)
        p.rect(0, 935, g.W, 965, fill=(240, 240, 245, 255), width=6)
        for x in range(60, g.W, 240):
            p.rect(x, 1000, x + 160, 1140, fill=(140, 170, 215, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_h():  # mint wall: wall shelves with jars left, tall window right
    im = base_room((222, 244, 232), (200, 152, 108))

    def draw(p):
        for y in (420, 560):
            p.rect(60, y, 360, y + 16, fill=(150, 100, 70, 255), width=4)
            for k, c in enumerate(((250, 200, 110, 255), (240, 150, 150, 255), (150, 200, 240, 255))):
                p.rrect(90 + k * 95, y - 70, 150 + k * 95, y, 14, fill=c, width=4)
        p.rect(780, 330, 1000, 820, fill=(185, 225, 245, 255), width=8)
        p.line([(890, 330), (890, 820)], width=5)
        for y in (490, 655):
            p.line([(780, y), (1000, y)], width=5)
        p.rrect(770, 1060, 1010, FLOOR_Y, 20, fill=(240, 180, 110, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_e():  # yellow-cream living room: big round lamp + low bench, wall art
    im = base_room((250, 242, 214), (196, 146, 100))

    def draw(p):
        for x, c in ((420, (240, 150, 150, 255)), (540, (150, 200, 240, 255)), (660, (170, 220, 170, 255))):
            p.circle(x, 300, 45, fill=c, width=6)
        p.line([(950, 260), (950, 420)], width=5)
        p.chord(860, 400, 1040, 560, 180, 360, fill=(255, 210, 110, 255))
        p.rect(80, 1080, 1000, 1110, fill=(150, 100, 70, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_e():  # earlier chalkboard; certificate frame + bin
    im = base_room((240, 234, 220), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(340, 1046, 380, 1060, 5, fill=WHITE, width=2)
        p.rrect(400, 1046, 440, 1060, 5, fill=(170, 240, 190, 255), width=2)
        p.rect(470, 190, 610, 290, fill=WHITE, width=6)
        p.circle(540, 240, 22, fill=YELLOW, width=4)
        p.poly([(950, 1160), (1050, 1160), (1035, 1290), (965, 1290)], fill=(150, 160, 170, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_e, "counter": bg_counter,
       "room_h": bg_room_h, "living_e": bg_living_e}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def chalk_pill(text, size=50, col=WHITE):
    tw = int(g.font(size).getlength(text))
    w, h = tw + 80, size + 44

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, (h - 12) // 2, fill=None, outline=col, width=5)
        p.text(w / 2, h / 2 + 2, text, size, fill=col)
    return g.sprite(w, h, d)


def form(letter, col, line3="ยื่นกู้เดือนนี้: ?"):
    def d(p):
        p.rrect(6, 6, 394, 534, 20, fill=WHITE, width=7)
        p.circle(200, 80, 50, fill=col, width=6)
        p.text(200, 84, letter, 60, fill=WHITE)
        p.text(200, 170, "ใบสมัครสินเชื่อ", 38, fill=BLACK)
        p.text(200, 240, "รายได้ ฿25,000", 36, fill=GREEN)
        p.text(200, 300, line3, 32, fill=GREY, weight="SemiBold")
        for y in (360, 400):
            p.rrect(60, y, 340, y + 14, 7, fill=(215, 218, 225, 255), outline=None)
        p.text(200, 480, "ตัวอย่าง", 28, fill=GREY, weight="Medium")
    return g.sprite(400, 540, d)


def mini_stamp(text="ยื่นกู้", col=BLUE):
    return g.stamp(text, col=col, size=34, angle=-10)


def applicant(kind):
    return ch(kind, "smile", "down", scale=0.55)


def report_screen():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 57, "รายงานเครดิตบูโร", 38, fill=WHITE)
        for i, (t, c) in enumerate((("ชำระตรงเวลา", GREEN), ("ยอดค้าง: ไม่มี", GREEN), ("ข้อมูลผิด?", RED))):
            p.rrect(x0 + 30, y0 + 140 + i * 110, x1 - 30, y0 + 230 + i * 110, 20, fill=(240, 242, 246, 255), outline=None)
            p.text(cx, y0 + 185 + i * 110, t, 38, fill=c)
    return screen


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("จริง", frac=0.6)
    els = [
        top("เรื่องเงินใกล้ตัว", t0=0),
        El(ch("girl", "worry", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
    ]
    for i in range(3):
        els.append(El(g.pill("กู้ไม่ผ่าน", bg=RED, fg=WHITE, size=44), 760, 560 + i * 170, 0.15 + i * 0.25, sfx=(i == 0)))
    els += [
        El(g.stamp("จริงไหม?", size=100), 330, 520, t),
        El(g.symbol("?", col=RED, size=140), 990, 1190, t + 0.15, bob=10, sfx=False),
    ]
    return bg("street"), els


def seat(c):
    return bg("counter"), [
        El(g.pill("ถ้าคุณเป็นเจ้าหน้าที่ธนาคาร", bg=YELLOW, size=56), 540, 640, c.kw("เจ้าหน้าที่", frac=0.3)),
        El(ch("officer", "smile", "wave", scale=0.8), 540, 1000, 0, anim="none", bob=4, sfx=False),
    ]


def two_forms(c):
    return bg("counter"), [
        top("ใบสมัคร 2 ใบ", t0=0),
        El(form("A", BLUE), 300, 680, c.kw("ใบสมัคร")),
        El(form("B", (240, 140, 60, 255)), 780, 680, c.kw("ใบ", n=1, frac=0.3) + 0.15),
        El(g.pill("รายได้เท่ากัน", bg=GREEN, fg=WHITE, size=52), 540, 1010, c.kw("เท่ากัน")),
    ]


def form_a(c):
    els = [top("คนแรก (A)", col=BLUE, fg=WHITE, t0=0),
           El(form("A", BLUE, "ยื่นกู้เดือนนี้: 5 ที่"), 540, 650, 0.0, sfx=False)]
    t5 = c.kw("ยื่นกู้")
    for i, (x, y) in enumerate(((250, 520), (830, 540), (230, 800), (850, 820), (540, 980))):
        els.append(El(mini_stamp(f"ยื่นกู้ #{i + 1}"), x, y, t5 + i * 0.18, sfx=(i % 2 == 0)))
    return bg("counter"), els


def form_b(c):
    return bg("counter"), [
        top("คนที่สอง (B)", col=(240, 140, 60, 255), fg=WHITE, t0=0),
        El(form("B", (240, 140, 60, 255), "ยื่นกู้ทั้งปี: 0 ที่"), 540, 650, 0.0, sfx=False),
        El(g.checkmark(60), 800, 760, c.kw("เลย")),
    ]


def bureau(c):
    rows = (("ความถี่การสมัครสินเชื่อใหม่", YELLOW, "ความถี่"), ("จำนวนบัญชีที่เปิดใหม่", WHITE, None),
            ("ยอดค้างชำระล่าสุด", CHALK, None), ("ยอดใช้ เทียบวงเงิน", CHALK, None))
    els = [top("ปัจจัยคิดเครดิตสกอร์ (เครดิตบูโร)", t0=0)]
    t_hi = c.kw("ความถี่")
    for i, (txt, col, k) in enumerate(rows):
        y = 470 + i * 120
        els.append(El(chalk(txt, 50 if i == 0 else 46, col), 540, y, 0.1 + i * 0.1 if k is None else t_hi, sfx=k is not None))
    els += [
        El(scaled(g.magnifier(), 0.6), 540, 900, t_hi, sfx=False),
        El(ch("officer", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("class"), els


def hungry(c):
    return bg("counter"), [
        El(form("A", BLUE, "ยื่นกู้เดือนนี้: 5 ที่"), 540, 620, 0.0, sfx=False),
        El(g.stamp("ดูร้อนเงิน?", size=80), 560, 520, c.kw("ร้อนเงิน")),
        El(g.stamp("จริง: สมัครบ่อยมีผล", col=GREEN, size=62, angle=-6), 540, 1020, c.kw("จริง")),
    ]


def twist(c):
    return bg("dark"), [
        El(g.label_text("แต่เดี๋ยวก่อน!", 110, fill=YELLOW, stroke=10), 540, 400, 0.0, sfx=False),
        El(scaled(form("B", (240, 140, 60, 255), "ยื่นกู้ทั้งปี: 0 ที่"), 0.7), 540, 720, c.kw("ที่สอง")),
        El(g.pill("เคยจ่ายบัตรช้า", bg=RED, fg=WHITE, size=52), 540, 1040, c.kw("ช้า")),
        El(g.pill("รูดเต็มวงเงิน", bg=RED, fg=WHITE, size=52), 540, 1160, c.kw("เต็ม")),
        El(g.symbol("!", col=RED, size=150), 900, 560, c.kw("ช้า") + 0.15, sfx=False),
    ]


def factors(c):
    return bg("class"), [
        top("อยู่ในปัจจัยเดียวกัน", t0=0),
        El(chalk("ความถี่การสมัครสินเชื่อใหม่", 50, CHALK), 540, 450, 0.0, sfx=False),
        El(chalk("ยอดค้างชำระ", 66, CHALK_RED), 540, 580, c.kw("ยอดค้างชำระ", frac=0.1)),
        El(chalk("การใช้วงเงิน เทียบวงเงินที่มี", 56, CHALK_RED), 540, 700, c.kw("ใช้")),
        El(chalk("สมัครบ่อย ไม่ใช่เหตุผลเดียว", 62, YELLOW), 540, 880, c.kw("เหตุผล")),
        El(ch("boy", "think", "think", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def rate(c):
    def bars(p):
        base = 430
        p.line([(40, base), (700, base)], fill=WHITE, width=6)
        p.rect(130, base - 230, 290, base, fill=GREEN, width=5)
        p.text(210, base - 270, "13.99%", 50, fill=WHITE)
        p.text(210, base + 45, "คะแนนดีสุด (AA)", 32, fill=WHITE, weight="SemiBold")
        p.rect(450, base - 410, 610, base, fill=RED, width=5)
        p.text(370, base - 380, "25%", 54, fill=CHALK_RED)
        p.text(530, base + 45, "คะแนนต่ำสุด", 32, fill=WHITE, weight="SemiBold")
    t = c.kw("ดี", frac=0.6)
    return bg("class"), [
        top("คะแนน มีผลกับดอกเบี้ยด้วย", t0=0),
        El(chalk("เครดิตสกอร์ AA ถึง HH", 56, YELLOW), 540, 430, c.kw("คะแนน")),
        El(g.sprite(740, 500, bars), 540, 740, 0.3, anim="grow"),
        El(chalk("ตัวอย่างจาก ttb (ไทยรัฐ)", 30, CHALK, "Medium"), 540, 1030, t + 0.3, sfx=False),
        El(ch("officer", "smile", "point", flip=True, scale=0.62), 940, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def stop(c):
    return bg("room_h"), [
        top("กู้ไม่ผ่าน?", col=RED, fg=WHITE, t0=0),
        El(g.pill("ยื่นที่ใหม่ทันที", bg=WHITE, size=56), 540, 560, c.kw("ยื่น")),
        El(g.xmark(50), 840, 560, c.kw("ทันที")),
        El(g.pill("ถามสาเหตุก่อน", bg=GREEN, fg=WHITE, size=60), 540, 740, c.kw("ถาม")),
        El(ch("boy", "smile", "up", scale=0.75), 540, 1110, 0, anim="none", bob=3, sfx=False),
    ]


def todo(c):
    els = [top("ทำให้เป็นนิสัย", col=GREEN, fg=WHITE, t0=0),
           El(g.phone(420, 640, report_screen()), 800, 760, c.kw("เครดิตบูโร", frac=0.3))]
    for i, (k, txt) in enumerate((("ปี", "เช็กเครดิตบูโรปีละครั้ง"), ("ตรงเวลา", "จ่ายให้ตรงเวลา"), ("รูด", "อย่ารูดจนเต็มวงเงิน"))):
        y = 720 + i * 130
        els.append(El(g.checkmark(40), 70, y, c.kw(k)))
        els.append(El(g.label_text(txt, 46, fill=BLACK), 320, y, c.kw(k), sfx=False))
    els.append(El(ch("girl", "happy", "phone", scale=0.6), 300, 1250, 0, anim="none", bob=4, sfx=False))
    return bg("room_h"), els


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_e"), [
        top("ถ้าคุณเป็นเจ้าหน้าที่", t0=0),
        El(scaled(form("A", BLUE, "ยื่นกู้ 5 ที่"), 0.75), 300, 760, c.kw("แรก")),
        El(scaled(form("B", (240, 140, 60, 255), "จ่ายช้า + รูดเต็ม"), 0.75), 780, 760, c.kw("ที่สอง")),
        El(g.label_text("A หรือ B?", 110, fill=RED, stroke=10, stroke_fill=WHITE), 540, 1200, c.kw("ผ่าน")),
        El(g.bubble("ให้ A ผ่าน!", size=40, tail="left"), 330, 520, t_c),
        El(g.bubble("B ดีกว่า", size=40, tail="right"), 760, 520, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, seat, two_forms, form_a, form_b, bureau, hungry, twist, factors, rate,
                                  stop, todo, question, follow]}
