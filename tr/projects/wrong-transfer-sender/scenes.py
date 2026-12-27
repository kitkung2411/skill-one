"""Scenes for โอนเงินผิดบัญชี ขอคืนได้ไหม (timeline format)."""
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



# ---------------------------------------------------------------- rooms: earlier style, new furniture
FLOOR_Y = 1180
CHALK = (220, 230, 225, 255)
CHALK_RED = (255, 170, 170, 255)
CHALK_GREEN = (170, 240, 190, 255)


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


def bg_room_r():  # pale teal home office: big wall calendar centre, desk lamp, cactus
    im = base_room((222, 240, 240), (198, 150, 106))

    def draw(p):
        p.rect(380, 300, 700, 520, fill=WHITE, width=7)
        p.rect(380, 300, 700, 350, fill=(70, 150, 200, 255), width=7)
        for r in range(3):
            for k in range(6):
                x, y = 400 + k * 50, 370 + r * 48
                p.rect(x, y, x + 36, y + 36, fill=(235, 240, 245, 255), width=2)
        p.rect(560, 960, 1040, 990, fill=(150, 100, 70, 255), width=6)
        p.rect(580, 990, 600, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.rect(1000, 990, 1020, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.rrect(80, 1080, 180, FLOOR_Y, 12, fill=(230, 160, 110, 255), width=5)
        p.rrect(105, 930, 155, 1080, 25, fill=(90, 170, 100, 255), width=5)
        p.rrect(70, 980, 105, 1040, 16, fill=(90, 170, 100, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_police():  # police station front desk as a room
    im = base_room((228, 234, 244), (176, 182, 194), dx=0)

    def draw(p):
        p.rrect(260, 300, 820, 420, 16, fill=NAVY, width=7)
        p.text(540, 360, "สถานีตำรวจ (ตัวอย่าง)", 48, fill=WHITE)
        p.rect(0, 960, g.W, FLOOR_Y, fill=(110, 130, 170, 255), width=7)
        p.rect(0, 935, g.W, 965, fill=(240, 240, 245, 255), width=6)
        p.circle(960, 560, 56, fill=WHITE, width=6)
        p.line([(960, 560), (960, 525)], width=5)
        p.line([(960, 560), (985, 572)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_k():  # olive living room: tall floor plant, low long sofa
    im = base_room((240, 238, 218), (204, 156, 112))

    def draw(p):
        p.rect(600, 360, 900, 560, fill=WHITE, width=6)
        p.rect(616, 376, 884, 544, fill=(200, 220, 160, 255), outline=None)
        p.rrect(900, 1060, 1010, FLOOR_Y, 14, fill=(230, 160, 110, 255), width=5)
        for dx, dy in ((-40, -60), (40, -120), (0, -200)):
            p.ellipse(955 + dx - 36, 1040 + dy - 64, 955 + dx + 36, 1040 + dy + 64, fill=(80, 165, 95, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_k():  # earlier chalkboard; small clock + hourglass shelf
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.circle(540, 215, 52, fill=WHITE, width=6)
        p.line([(540, 215), (540, 180)], width=5)
        p.line([(540, 215), (565, 227)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_k, "room_r": bg_room_r,
       "police_st": bg_police, "living_k": bg_living_k}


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


def clock_tag(text, col=YELLOW):
    tw = int(g.font(48).getlength(text))
    w, h = tw + 150, 110

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 50, fill=col, width=6)
        p.circle(56, h / 2, 34, fill=WHITE, width=5)
        p.line([(56, h / 2), (56, h / 2 - 22)], width=5)
        p.line([(56, h / 2), (72, h / 2 + 8)], width=5)
        p.text(w / 2 + 40, h / 2 + 2, text, 48, fill=BLACK)
    return g.sprite(w, h, d)


def sent_screen(highlight=True):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 62, "แอปธนาคาร", 44, fill=WHITE)
        p.circle(cx, y0 + 200, 50, fill=GREEN, outline=None)
        p.line([(cx - 22, y0 + 200), (cx - 6, y0 + 218), (cx + 24, y0 + 182)], fill=WHITE, width=10)
        p.text(cx, y0 + 300, "โอนสำเร็จ", 52, fill=GREEN)
        p.text(cx, y0 + 390, "฿31,000", 80, fill=BLACK)
        p.text(cx, y0 + 480, "ไปยังบัญชี", 34, fill=GREY, weight="SemiBold")
        p.text(cx - 60, y0 + 540, "xxx-x-x12", 44, fill=BLACK)
        p.text(cx + 105, y0 + 540, "8", 44, fill=RED if highlight else BLACK)
        p.text(cx + 135, y0 + 540, "4", 44, fill=BLACK)
    return screen


def confirm_screen():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 62, "ยืนยันการโอน", 42, fill=WHITE)
        p.text(cx, y0 + 190, "ชื่อบัญชีปลายทาง", 34, fill=GREY, weight="SemiBold")
        p.rrect(x0 + 40, y0 + 230, x1 - 40, y0 + 320, 20, fill=(255, 245, 200, 255), outline=RED, width=5)
        p.text(cx, y0 + 276, "นาง ส. ใจดี", 46, fill=BLACK)
        p.text(cx, y0 + 400, "฿31,000", 70, fill=BLACK)
        p.rrect(x0 + 40, y1 - 150, x1 - 40, y1 - 60, 40, fill=BLUE, outline=None)
        p.text(cx, y1 - 104, "ยืนยัน", 46, fill=WHITE)
    return screen


def hourglass():
    def d(p):
        p.rect(20, 10, 200, 34, fill=(150, 100, 60, 255), width=5)
        p.rect(20, 326, 200, 350, fill=(150, 100, 60, 255), width=5)
        p.poly([(40, 34), (180, 34), (120, 180), (180, 326), (40, 326), (100, 180)], fill=(220, 240, 250, 200), width=6)
        p.poly([(60, 60), (160, 60), (110, 170)], fill=(250, 210, 120, 255), outline=None)
        p.poly([(110, 250), (170, 320), (50, 320)], fill=(250, 210, 120, 255), outline=None)
    return g.sprite(220, 360, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("ไม่", frac=0.5)
    return bg("dark"), [
        El(g.label_text("โอนผิด!", 150, fill=YELLOW, stroke=12), 540, 330, 0, anim="none", sfx=False),
        El(g.phone(500, 860, sent_screen()), 540, 860, 0, anim="none", shake=2, sfx=False),
        El(g.stamp("ขอคืนได้ไหม?", size=90), 540, 560, c.kw("ขอ")),
        El(g.pill("ธนาคารดึงคืนเองไม่ได้", bg=RED, fg=WHITE, size=52), 540, 1290 - 40, t),
        El(g.symbol("!", col=RED, size=150), 140, 760, 0.25, bob=10, sfx=False),
        El(g.symbol("?", col=RED, size=130), 950, 1000, 0.5, bob=10, sfx=False),
    ]


def timeline(c):
    pts = [("นาทีแรก", YELLOW), ("ถ้าเขายอม", CHALK_GREEN), ("ถ้าไม่ยอม", CHALK_RED), ("ถ้าต้องฟ้อง", WHITE)]

    def line(p):
        p.line([(60, 60), (860, 60)], fill=WHITE, width=8)
        for i in range(4):
            p.circle(100 + i * 240, 60, 26, fill=YELLOW, width=5)
    els = [El(chalk("ไทม์ไลน์ โอนผิด", 110, YELLOW), 540, 450, 0.05),
           El(g.sprite(920, 120, line), 540, 640, c.kw("ไทม์ไลน์"), anim="wipe")]
    for i, (t, col) in enumerate(pts):
        els.append(El(chalk(t, 38, col), 180 + i * 240, 740, c.kw("ทำ") + i * 0.18))
    els.append(El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False))
    return bg("class"), els


def minute1(c):
    return bg("room_r"), [
        fly(clock_tag("นาทีแรก"), 540, 620, 0.0, dx=-800),
        El(g.bubble("โอนผิดครับ ช่วยด้วย!", size=46, tail="left"), 420, 830, c.kw("โทร")),
        El(g.checkmark(44), 420, 1000, c.kw("แคป")),
        El(g.pill("แคปสลิปเก็บไว้", bg=WHITE, fg=BLACK, size=46), 660, 1000, c.kw("แคป"), sfx=False),
        El(ch("girl", "worry", "phone", scale=0.7), 260, 1170, 0, anim="none", shake=2, sfx=False),
    ]


def flow(c):
    nodes = (("ธนาคาร", "ธนาคารของเรา", WHITE, BLACK), ("ปลายทาง", "ธนาคารปลายทาง", WHITE, BLACK),
             ("เจ้าของ", "เจ้าของบัญชี", YELLOW, BLACK), ("ยินยอม", "ยินยอม = คืนทางเดิม", GREEN, WHITE))
    els = [fly(clock_tag("ถ้าเขายอม", (170, 240, 190, 255)), 540, 380, 0.0, dx=800)]
    for i, (k, txt, bgc, fg) in enumerate(nodes):
        y = 540 + i * 170
        t0 = 0.15 if i == 0 else c.kw(k)
        els.append(El(g.pill(txt, bg=bgc, fg=fg, size=54), 540, y, t0))
        if i < 3:
            els.append(El(arrow(80, col=GREEN), 540, y + 85, c.kw(nodes[i + 1][0]) - 0.1, sfx=False))
    els.append(El(g.checkmark(54), 880, 1050, c.kw("เดิม")))
    return bg("room_r"), els


def dont_push(c):
    t_bot = c.kw("แบงก์ชาติ")
    return bg("room_r"), [
        El(g.bubble("โอนคืนมาเดี๋ยวนี้!", size=50, bg=(255, 230, 230, 255), fg=RED, tail="left"), 380, 480, c.kw("เร่ง"), shake=4),
        El(g.xmark(80), 720, 470, c.kw("เอง")),
        El(g.pill("เขาอาจกลัวเป็นบัญชีม้า", bg=WHITE, size=50), 540, 720, c.kw("บัญชีม้า")),
        El(g.pill("คืนผ่านธนาคารเท่านั้น", bg=GREEN, fg=WHITE, size=56), 540, 880, t_bot),
        El(g.label_text("คำแนะนำ: แบงก์ชาติ / สมาคมธนาคารไทย", 30, fill=GREY, weight="Medium"), 540, 970, t_bot + 0.3, sfx=False),
        El(ch("boy", "worry", "phone", scale=0.6), 220, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def refuse(c):
    return bg("police_st"), [
        fly(clock_tag("ถ้าไม่ยอมคืน", (255, 170, 170, 255)), 540, 520, 0.0, dx=-800),
        El(g.pill("แจ้งความทันที", bg=RED, fg=WHITE, size=60), 540, 690, c.kw("แจ้งความ")),
        El(g.bubble("ไม่มีความยินยอม\nธนาคารดึงเงินไม่ได้", size=42, tail="right"), 640, 860, c.kw("ดึง")),
        El(ch("police", "smile", "point", flip=True, scale=0.62), 860, 1190, c.kw("แจ้งความ"), sfx=False),
        El(ch("girl", "worry", "down", scale=0.62), 260, 1190, 0, anim="none", bob=3, sfx=False),
    ]


def embezzle(c):
    t = c.kw("หมื่น")
    return bg("class"), [
        top("รู้ว่าไม่ใช่ของตัวเอง แต่ยังเก็บไว้", t0=0),
        El(chalk("= อาจผิดฐานยักยอก", 80, YELLOW), 540, 470, c.kw("ยักยอก")),
        El(chalk("ป.อ. มาตรา 352", 44, CHALK, "Medium"), 540, 570, c.kw("ยักยอก") + 0.3, sfx=False),
        El(chalk("คดีจริง: ศาลออกหมายจับ", 64, CHALK_RED), 540, 700, c.kw("หมายจับ")),
        El(chalk("ไม่ยอมคืน ฿45,800", 92, WHITE), 540, 830, t),
        El(chalk("ข่าว: Khaosod / Thai Examiner (คดียังไม่สิ้นสุด)", 30, CHALK, "Medium"), 540, 940, t + 0.3, sfx=False),
        El(ch("police", "angry", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def dika(c):
    t = c.kw("ศาลฎีกา")
    return bg("class"), [
        top("ข่าวดี!", col=GREEN, fg=WHITE, t0=0),
        El(chalk("พิมพ์เลขบัญชีผิด 1 หลัก  ฿31,000", 54), 540, 460, c.kw("หลัก")),
        El(chalk("แจ้งความวันเดียวกัน → ตำรวจอายัดเงิน", 52, CHALK_GREEN), 540, 580, c.kw("อายัด")),
        El(chalk("ศาลฎีกาสั่งธนาคารคืนเงิน", 72, YELLOW), 540, 720, t),
        El(chalk("+ ดอกเบี้ย", 64, CHALK_GREEN), 540, 830, c.kw("ดอกเบี้ย")),
        El(chalk("คำพิพากษาฎีกา 8557/2568", 34, CHALK, "Medium"), 540, 920, c.kw("ดอกเบี้ย") + 0.3, sfx=False),
        El(g.gavel(), 880, 1210, t + 0.15),
        El(ch("girl", "happy", "up", scale=0.6), 160, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def deadline(c):
    return bg("class"), [
        fly(clock_tag("ถ้าต้องฟ้อง"), 540, 440, 0.0, dx=800),
        El(chalk("ฟ้องฐานลาภมิควรได้", 66), 540, 600, c.kw("ลาภมิควรได้")),
        El(chalk("อายุความ 1 ปี", 110, YELLOW), 540, 740, c.kw("อายุความ")),
        El(chalk("นับจากรู้ว่ามีสิทธิเรียกคืน  (ป.พ.พ. ม.419)", 40, CHALK, "Medium"), 540, 850, c.kw("สิทธิ"), sfx=False),
        El(chalk("ยิ่งช้า เงินยิ่งถูกถอนไป", 56, CHALK_RED), 540, 960, c.kw("ถอน")),
        El(hourglass(), 900, 1180, 0.3, bob=4, sfx=False),
        El(ch("boy", "worry", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def check_name(c):
    return bg("room_r"), [
        top("กันไว้ก่อน", col=GREEN, fg=WHITE, t0=0),
        El(g.phone(500, 860, confirm_screen()), 600, 820, 0.1),
        El(g.magnifier(), 820, 640, c.kw("เช็ก"), bob=6),
        El(g.checkmark(54), 870, 470, c.kw("ตรง")),
        El(ch("girl", "happy", "phone", scale=0.6), 170, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_k"), [
        top("คุณเคยไหม?", t0=0),
        El(g.pill("เคยโอนผิด แล้วได้คืนไหม?", bg=WHITE, size=50), 540, 760, c.kw("โอน")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("ได้คืนใน 3 วัน!", size=42, tail="left"), 310, 940, t_c),
        El(g.bubble("ยังไม่ได้เลย", size=42, tail="right"), 780, 940, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, timeline, minute1, flow, dont_push, refuse, embezzle, dika, deadline,
                                  check_name, question, follow]}
