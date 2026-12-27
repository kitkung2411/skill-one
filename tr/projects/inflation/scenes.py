"""Scenes for เงินเฟ้อคืออะไร (short-story format)."""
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


def base_room(wall, floor, plank_dx=140):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-300, g.W + 300, 170):
            p.line([(x, FLOOR_Y), (x + plank_dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_i():  # Auntie's room: wall calendar + old cabinet with radio, round rug
    im = base_room((248, 232, 210), (198, 140, 92))

    def draw(p):
        p.rect(110, 380, 330, 620, fill=WHITE, width=7)
        p.rect(110, 380, 330, 440, fill=RED, width=7)
        for r in range(3):
            for k in range(4):
                p.rect(130 + k * 50, 460 + r * 50, 165 + k * 50, 495 + r * 50, fill=(235, 235, 240, 255), width=2)
        p.rect(720, 900, 1020, FLOOR_Y, fill=(150, 100, 65, 255), width=7)
        p.line([(870, 900), (870, FLOOR_Y)], width=5)
        p.circle(840, 1040, 10, fill=YELLOW, width=3)
        p.circle(900, 1040, 10, fill=YELLOW, width=3)
        p.rrect(760, 800, 980, 898, 18, fill=(110, 170, 160, 255), width=6)
        p.circle(820, 850, 28, fill=(60, 60, 70, 255), width=4)
        p.ellipse(220, 1640, 860, 1820, fill=(230, 170, 110, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_j():  # light green kitchen corner: fridge left, hanging pans, counter right
    im = base_room((226, 240, 220), (186, 150, 110))

    def draw(p):
        p.rrect(40, 560, 300, FLOOR_Y, 24, fill=(240, 244, 248, 255), width=7)
        p.line([(40, 800), (300, 800)], width=6)
        p.line([(260, 620), (260, 760)], width=8)
        p.line([(260, 840), (260, 980)], width=8)
        p.rect(640, 980, 1060, FLOOR_Y, fill=(200, 160, 110, 255), width=7)
        p.rect(620, 950, 1060, 985, fill=(240, 240, 235, 255), width=6)
        p.line([(640, 380), (1040, 380)], fill=(120, 120, 130, 255), width=8)
        for x in (700, 820, 940):
            p.line([(x, 380), (x, 440)], width=4)
            p.circle(x, 490, 48, fill=(90, 90, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_k():  # peach study: pinboard top right, stack of books + floor plant left
    im = base_room((252, 230, 214), (180, 132, 96))

    def draw(p):
        p.rect(700, 360, 1010, 600, fill=(210, 160, 110, 255), width=7)
        for x, y, c in ((720, 380, (255, 240, 150, 255)), (840, 400, (190, 230, 255, 255)), (760, 490, (255, 200, 210, 255)), (890, 500, (200, 240, 200, 255))):
            p.rect(x, y, x + 90, y + 80, fill=c, width=4)
        for k, c in enumerate(((240, 150, 150, 255), (150, 200, 240, 255), (250, 220, 120, 255), (160, 220, 170, 255))):
            p.rrect(60 + (k % 2) * 10, FLOOR_Y - 40 - k * 40, 260 + (k % 2) * 10, FLOOR_Y - k * 40, 8, fill=c, width=4)
        p.rrect(890, 1080, 990, FLOOR_Y, 12, fill=(230, 160, 110, 255), width=5)
        for dx, dy in ((-30, -40), (30, -70), (0, -110)):
            p.circle(940 + dx, 1040 + dy, 40, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_f():  # sage living room: arched mirror, TV stand left, floor lamp right
    im = base_room((228, 236, 222), (204, 156, 110))

    def draw(p):
        p.rrect(420, 330, 660, 640, 120, fill=(210, 235, 245, 255), width=8)
        p.rect(40, 1060, 330, FLOOR_Y, fill=(160, 115, 80, 255), width=6)
        p.rrect(60, 900, 310, 1056, 12, fill=(40, 40, 50, 255), width=6)
        p.line([(1000, FLOOR_Y), (1000, 560)], width=8)
        p.poly([(930, 560), (1070, 560), (1040, 470), (960, 470)], fill=(255, 210, 120, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_f():  # earlier chalkboard; small plant on the ledge + wall clock right
    im = base_room((236, 232, 218), (188, 140, 96))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=YELLOW, width=2)
        p.rrect(690, 1010, 740, 1060, 8, fill=(230, 160, 110, 255), width=4)
        p.circle(715, 990, 28, fill=(90, 170, 100, 255), width=4)
        p.circle(540, 215, 52, fill=WHITE, width=6)
        p.line([(540, 215), (540, 180)], width=5)
        p.line([(540, 215), (515, 230)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_f, "room_i": bg_room_i,
       "room_j": bg_room_j, "room_k": bg_room_k, "living_f": bg_living_f}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def note(alpha=255, label="฿100", s=1.0):
    w, h = int(300 * s), int(150 * s)

    def d(p):
        col = (120, 200, 120, alpha)
        p.rrect(6, 6, w - 6, h - 6, 14, fill=col, outline=(25, 25, 30, alpha), width=6)
        p.circle(w / 2, h / 2, h * 0.3, fill=(200, 240, 200, alpha), outline=(25, 25, 30, alpha), width=4)
        p.text(w / 2, h / 2 + 2, label, int(46 * s), fill=(30, 100, 50, alpha))
    return g.sprite(w, h, d)


def basket(n_items):
    def d(p):
        cols = [(240, 120, 110, 255), (250, 210, 90, 255), (120, 200, 120, 255), (150, 190, 240, 255), (240, 160, 200, 255), (250, 170, 90, 255)]
        for i in range(n_items):
            x = 70 + (i % 3) * 90
            y = 120 - (i // 3) * 70
            p.circle(x, y, 40, fill=cols[i % 6], width=5)
        p.poly([(20, 140), (380, 140), (340, 320), (60, 320)], fill=(210, 160, 90, 255), width=7)
        for x in range(90, 340, 60):
            p.line([(x, 150), (x - 10, 310)], fill=(170, 120, 60, 255), width=4)
        p.arc(60, 0, 340, 300, 180, 360, width=10)
    return g.sprite(400, 330, d)


def bankbook(amount="฿100,000"):
    def d(p):
        p.rrect(6, 6, 414, 294, 20, fill=NAVY, width=7)
        p.text(210, 70, "สมุดออมทรัพย์", 40, fill=WHITE)
        p.rrect(40, 120, 380, 250, 16, fill=WHITE, width=4)
        p.text(210, 160, "ยอดคงเหลือ", 30, fill=GREY, weight="SemiBold")
        p.text(210, 215, amount, 54, fill=BLACK)
    return g.sprite(420, 300, d)


def price_tag(price, col):
    def d(p):
        p.poly([(10, 80), (70, 10), (300, 10), (300, 150), (70, 150)], fill=col, width=6)
        p.circle(55, 80, 12, fill=WHITE, width=4)
        p.text(185, 82, price, 56, fill=BLACK)
    return g.sprite(310, 160, d)


def rice_plate():
    def d(p):
        p.ellipse(10, 90, 330, 210, fill=WHITE, width=7)
        p.ellipse(70, 40, 270, 160, fill=(255, 250, 240, 255), width=6)
        p.circle(230, 90, 26, fill=(250, 200, 80, 255), width=4)
    return g.sprite(340, 220, d)


def money_bag(s=1.0):
    w, h = int(260 * s), int(300 * s)

    def d(p):
        p.ellipse(10, 70 * s, w - 10, h - 6, fill=(210, 170, 90, 255), width=7)
        p.poly([(w * 0.35, 80 * s), (w * 0.65, 80 * s), (w * 0.75, 10), (w * 0.25, 10)], fill=(210, 170, 90, 255), width=6)
        p.text(w / 2, h * 0.62, "฿", int(110 * s), fill=(120, 80, 30, 255))
    return g.sprite(w, h, d)


def box(label, col):
    def d(p):
        p.rrect(6, 40, 354, 314, 20, fill=col, width=7)
        p.rect(6, 40, 354, 110, fill=tuple(int(c * 0.85) for c in col[:3]) + (255,), width=7)
        p.text(180, 210, label, 44, fill=BLACK)
    return g.sprite(360, 320, d)


def line_chart():
    pts = [(80, 330), (200, 300), (320, 260), (440, 200), (560, 110), (680, 170)]

    def d(p):
        p.rect(60, 166, 700, 300, fill=(120, 200, 150, 60), outline=None)
        p.text(640, 290, "เป้า 1–3%", 26, fill=CHALK_GREEN, weight="SemiBold")
        p.line([(40, 380), (720, 380)], fill=WHITE, width=5)
        p.line(pts, fill=YELLOW, width=8)
        for x, y in pts:
            p.circle(x, y, 10, fill=YELLOW, outline=None)
        p.text(560, 70, "ต.ค. 3.9%", 36, fill=CHALK_RED)
        p.text(680, 220, "พ.ย. 3.13%", 32, fill=WHITE)
    return g.sprite(760, 400, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("หาย", frac=0.6)
    return bg("street"), [
        top("เรื่องเงินใกล้ตัว", t0=0),
        El(ch("girl", "worry", "think"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(note(), 760, 640, 0.0, sfx=False),
        El(note(150), 760, 830, 0.3, sfx=False),
        El(note(70), 760, 1020, 0.6, sfx=False),
        El(g.stamp("เงินหายไปไหน?", size=86), 360, 520, t),
        El(g.symbol("?", col=RED, size=140), 990, 1190, t + 0.15, bob=10, sfx=False),
    ]


def malee(c):
    return bg("room_i"), [
        top("เรื่องสั้น: เงินแสนของป้ามาลี", t0=0),
        El(bankbook(), 560, 590, c.kw("ออมทรัพย์", frac=0.3)),
        El(g.checkmark(50), 780, 450, c.kw("ลดลง")),
        El(ch("grandma", "smile", "down", scale=0.8), 230, 1110, 0, anim="none", bob=4, sfx=False),
        El(g.label_text("ตัวอย่าง", 30, fill=GREY, weight="Medium"), 560, 765, 0.3, sfx=False),
    ]


def basket_scene(c):
    t = c.kw("น้อยลง", frac=0.6)
    return bg("room_k"), [
        El(g.label_text("ปีที่แล้ว", 54, fill=BLACK), 300, 1020, 0.0, sfx=False),
        El(basket(6), 300, 800, 0.0, sfx=False),
        El(g.label_text("ปีนี้ (เงินเท่าเดิม)", 50, fill=BLACK), 790, 1030, 0.2, sfx=False),
        El(basket(3), 760, 820, c.kw("ซื้อ")),
        El(g.symbol("?", col=RED, size=130), 560, 760, t),
        El(ch("grandma", "worry", "think", scale=0.6), 540, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def define(c):
    t_less = c.kw("น้อยลง", frac=0.6)
    return bg("class"), [
        El(chalk("เงินเฟ้อ", 140, YELLOW), 540, 470, c.kw("เงินเฟ้อ")),
        El(chalk("= ราคาสินค้าโดยรวมแพงขึ้น", 60), 540, 620, c.kw("ราคา")),
        El(note(label="฿100", s=0.8), 300, 820, c.kw("เงิน", frac=0.6)),
        El(chalk("ซื้อได้ 10 ชิ้น → 9 ชิ้น", 58, CHALK_RED), 680, 820, t_less),
        El(chalk("ตัวอย่าง", 30, CHALK, "Medium"), 680, 900, t_less, sfx=False),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def cpi(c):
    return bg("class"), [
        top("เงินเฟ้อไทย ปี 2569", t0=0),
        El(line_chart(), 540, 640, 0.15, anim="wipe"),
        El(chalk("พ.ย. 3.13%", 90, YELLOW), 540, 920, c.kw("หนึ่ง", frac=0.4)),
        El(chalk("ต.ค. 3.9% สูงสุดในรอบกว่า 3 ปี", 46, CHALK_RED), 540, 1010, c.kw("สูงสุด")),
        El(chalk("ข้อมูล: สนค. กระทรวงพาณิชย์", 28, CHALK, "Medium"), 540, 410, 0.4, sfx=False),
        El(ch("officer", "smile", "point", flip=True, scale=0.6), 950, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def math(c):
    return bg("class"), [
        top("คิดเลขกัน: เงินแสน 1 ปี", t0=0),
        El(chalk("ดอกออมทรัพย์ ~0.25%", 56), 540, 470, 0.1),
        El(chalk("+ ฿250", 130, CHALK_GREEN), 540, 640, c.kw("ร้อยห้าสิบ")),
        El(chalk("ตัวอย่างอัตรา: SCB บัญชีจัดเต็ม (ยอดไม่เกินแสน)", 28, CHALK, "Medium"), 540, 760, c.kw("ร้อยห้าสิบ") + 0.3, sfx=False),
        El(ch("grandma", "smile", "down", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def math_gap(c):
    t_gap = c.kw("เกือบ")
    return bg("class"), [
        El(chalk("ดอกที่ได้  + ฿250", 64, CHALK_GREEN), 540, 440, 0.0, sfx=False),
        El(chalk("ของแพงขึ้น  − ฿3,130", 64, CHALK_RED), 540, 560, c.kw("เพิ่ม")),
        El(arrow(110, col=WHITE), 540, 670, t_gap - 0.15, sfx=False),
        El(chalk("หายไปเกือบ ฿3,000", 92, YELLOW), 540, 800, t_gap),
        El(g.stamp("หายไปเงียบๆ", size=72), 560, 950, c.kw("หยิบ")),
        El(ch("grandma", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def rice(c):
    t100 = c.kw("ร้อย", frac=0.9)
    return bg("room_j"), [
        top("เงินเฟ้อ 3% ต่อปี", t0=0),
        El(g.label_text("ราว 24 ปี ราคาเป็น 2 เท่า", 48, fill=BLACK), 330, 460, c.kw("สองเท่า")),
        El(rice_plate(), 470, 700, c.kw("ข้าว")),
        El(price_tag("฿50", (190, 240, 200, 255)), 470, 870, c.kw("ห้าสิบ")),
        El(arrow(120, col=RED, horizontal=True), 690, 780, t100 - 0.2, sfx=False),
        El(rice_plate(), 880, 700, t100, sfx=False),
        El(price_tag("฿100", (255, 210, 210, 255)), 880, 870, t100),
        El(g.label_text("ตัวอย่าง", 30, fill=GREY, weight="Medium"), 470, 970, t100, sfx=False),
        El(ch("girl", "shock", "down", scale=0.6), 540, 1250, 0, anim="none", bob=3, sfx=False),
    ]


def target(c):
    def band(p):
        p.line([(40, 120), (720, 120)], fill=WHITE, width=6)
        for i, x in enumerate((40, 200, 360, 520, 680)):
            p.line([(x, 105), (x, 135)], fill=WHITE, width=5)
            p.text(x, 175, f"{i}%", 40, fill=WHITE)
        p.rrect(200, 70, 520, 170, 20, fill=(120, 200, 150, 120), outline=(170, 240, 190, 255), width=6)
        p.text(360, 40, "เป้าแบงก์ชาติ", 40, fill=(170, 240, 190, 255))
        p.circle(540, 120, 18, fill=YELLOW, outline=None)
        p.text(560, 230, "พ.ย. 3.13%", 34, fill=YELLOW)
    return bg("class"), [
        El(chalk("เงินเฟ้อ = เรื่องปกติ", 80), 540, 450, c.kw("ปกติ")),
        El(g.sprite(760, 260, band), 540, 680, c.kw("แบงก์ชาติ")),
        El(chalk("1–3% ต่อปี", 96, CHALK_GREEN), 540, 920, c.kw("สาม")),
        El(ch("officer", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def shrink(c):
    t = c.kw("น้อยลง", frac=0.5)
    return bg("dark"), [
        El(g.label_text("เงินโตช้ากว่าเงินเฟ้อ", 76, fill=YELLOW, stroke=8), 540, 430, c.kw("โต")),
        El(money_bag(1.2), 360, 760, 0.0, sfx=False),
        El(arrow(150, col=RED, horizontal=True), 560, 760, t - 0.2, sfx=False),
        El(money_bag(0.7), 760, 790, t),
        El(g.pill("มีค่าน้อยลงทุกปี", bg=RED, fg=WHITE, size=56), 540, 1040, c.kw("ทุกปี")),
        El(g.symbol("!", col=RED, size=140), 930, 560, t + 0.15, sfx=False),
    ]


def todo(c):
    return bg("room_k"), [
        top("ทำยังไงดี", col=GREEN, fg=WHITE, t0=0),
        El(box("เงินฉุกเฉิน", (190, 225, 250, 255)), 300, 780, c.kw("เงินฉุกเฉิน")),
        El(g.pill("ออมทรัพย์ ถอนง่าย", bg=WHITE, size=40), 300, 990, c.kw("ถอน")),
        El(box("เงินระยะยาว", (255, 220, 150, 255)), 780, 780, c.kw("นาน")),
        El(g.pill("ศึกษาทางเลือก + ดูความเสี่ยง", bg=WHITE, size=34), 780, 990, c.kw("ความเสี่ยง")),
        El(ch("girl", "happy", "point", scale=0.65), 540, 1220, 0, anim="none", bob=4, sfx=False),
    ]


def warn(c):
    t = c.kw("สงสัย")
    return bg("room_k"), [
        El(g.bubble("การันตีผลตอบแทนสูง\nไม่มีความเสี่ยง!", size=46, bg=(255, 235, 235, 255), fg=RED, tail="left"), 400, 470, c.kw("การันตี"), shake=3),
        El(g.stamp("สงสัยไว้ก่อน", size=70), 460, 660, t),
        El(scaled(g.hotline("1213", "ปรึกษาเรื่องเงิน แบงก์ชาติ", col=BLUE), 0.85), 560, 900, c.kw("หนึ่ง", frac=0.6)),
        El(ch("boy", "angry", "hip", scale=0.6), 470, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_f"), [
        top("ปีนี้อะไรแพงสุด?", t0=0),
        El(ch("grandma", "smile", "down", scale=0.62), 380, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 580, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ค่าอาหาร!", size=42, tail="left"), 330, 860, t_c),
        El(g.bubble("ค่าน้ำมัน", size=42, tail="right"), 800, 860, t_c + 0.4),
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


SCENES = {"hook": hook, "malee": malee, "basket": basket_scene, "define": define, "cpi": cpi, "math": math,
          "math_gap": math_gap, "rice": rice, "target": target, "shrink": shrink, "todo": todo, "warn": warn,
          "question": question, "follow": follow}
