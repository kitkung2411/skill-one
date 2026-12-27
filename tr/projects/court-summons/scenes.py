"""Scenes for หมายศาลจริงดูยังไง (spot-the-difference format)."""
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


def base_room(wall, floor, dx=60):
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad(wall, tuple(int(c * 0.95) for c in wall), FLOOR_Y), (0, 0))
    im.paste(g.vgrad(floor, tuple(int(c * 0.85) for c in floor), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        dark = tuple(int(c * 0.83) for c in floor) + (255,)
        for x in range(-200, g.W + 300, 190):
            p.line([(x, FLOOR_Y), (x + dx, g.H)], fill=dark, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_n():  # study with long desk across back, desk lamp, small window top-left
    im = base_room((236, 230, 246), (196, 148, 104))

    def draw(p):
        p.rect(90, 330, 290, 500, fill=(180, 220, 245, 255), width=7)
        p.line([(190, 330), (190, 500)], width=5)
        p.rect(40, 960, 1040, 995, fill=(150, 100, 70, 255), width=6)
        for x in (70, 1000):
            p.rect(x, 995, x + 20, FLOOR_Y, fill=(150, 100, 70, 255), width=4)
        p.line([(920, 960), (920, 860), (870, 820)], width=7)
        p.poly([(800, 780), (900, 800), (870, 850), (790, 830)], fill=YELLOW, width=5)
        p.rrect(140, 900, 300, 958, 8, fill=(240, 240, 235, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_o():  # hallway with mailbox on wall and door, umbrella stand
    im = base_room((244, 238, 222), (186, 140, 98))

    def draw(p):
        p.rect(720, 520, 1000, FLOOR_Y, fill=(150, 110, 75, 255), width=7)
        p.circle(960, 860, 14, fill=YELLOW, width=4)
        p.rrect(160, 560, 400, 760, 20, fill=(230, 80, 70, 255), width=7)
        p.rect(200, 610, 360, 640, fill=(40, 40, 45, 255), outline=None)
        p.text(280, 710, "ตู้จดหมาย", 34, fill=WHITE)
        p.rrect(100, 1040, 200, FLOOR_Y, 14, fill=(110, 160, 200, 255), width=5)
        p.line([(130, 1040), (120, 940)], width=6)
        p.line([(170, 1040), (190, 960)], width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_office_g():  # light blue office: wall clock, filing shelves right, flag-less notice board
    im = base_room((222, 236, 246), (172, 182, 194), dx=-60)

    def draw(p):
        p.circle(180, 420, 60, fill=WHITE, width=7)
        p.line([(180, 420), (180, 380)], width=5)
        p.line([(180, 420), (210, 435)], width=5)
        p.rect(800, 600, 1040, FLOOR_Y, fill=(190, 195, 205, 255), width=7)
        for y in (700, 820, 940, 1060):
            p.line([(800, y), (1040, y)], width=5)
            for k in range(3):
                p.rrect(820 + k * 70, y - 80, 870 + k * 70, y - 6, 6, fill=(240, 210, 130, 255), width=3)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_h():  # mint living: L-shaped bench, wall shelf with plant & clock
    im = base_room((222, 242, 236), (206, 158, 112))

    def draw(p):
        p.rect(560, 420, 1000, 438, fill=(150, 100, 70, 255), width=4)
        p.rrect(600, 360, 660, 420, 8, fill=(230, 160, 110, 255), width=4)
        p.circle(630, 340, 32, fill=(90, 170, 100, 255), width=4)
        p.circle(900, 375, 40, fill=WHITE, width=5)
        p.rect(40, 1080, 1040, FLOOR_Y, fill=(240, 180, 120, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_h():  # earlier chalkboard; bookshelf low left
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=YELLOW, width=2)
        p.rect(860, 1120, 1060, 1300, fill=(160, 110, 70, 255), width=5)
        for k, c in enumerate(((240, 150, 150, 255), (150, 200, 240, 255), (250, 220, 120, 255))):
            p.rrect(880 + k * 55, 1140, 920 + k * 55, 1215, 5, fill=c, width=3)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_h, "room_n": bg_room_n,
       "room_o": bg_room_o, "office_g": bg_office_g, "living_h": bg_living_h}


def bg(name):  # overrides the shared bg()
    if name not in bg_cache:
        bg_cache[name] = BGS[name]().convert("RGB")
    return bg_cache[name]


def chalk(text, size, col=WHITE, weight="Bold"):
    return g.label_text(text, size, fill=col, weight=weight)


def summons_doc(letter, col, lines, w=440, h=520):
    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 16, fill=WHITE, width=7)
        p.circle(w / 2, 70, 40, fill=(200, 160, 60, 255), width=5)
        p.text(w / 2, 74, "ครุฑ", 26, fill=WHITE)
        p.text(w / 2, 150, "หมายเรียก", 44, fill=BLACK)
        for i, (t, c) in enumerate(lines):
            p.text(w / 2, 220 + i * 60, t, 26, fill=c, weight="SemiBold")
        p.circle(56, 56, 34, fill=col, width=5)
        p.text(56, 60, letter, 40, fill=WHITE)
        p.text(w / 2, h - 34, "ตัวอย่าง", 24, fill=GREY, weight="Medium")
    return g.sprite(w, h, d)


REAL = [("ศาลแพ่ง (ตัวอย่าง)", BLACK), ("คดีหมายเลขดำ ผบ.xxx/2569", BLACK), ("นัดวันที่ 15 ม.ค. 2570", BLACK)]
FAKE = [("บัญชีท่านพัวพันฟอกเงิน!", RED), ("โอนตรวจสอบภายในวันนี้", RED), ("ติดต่อ 08x-xxx-xxxx", RED)]


def line_chat():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=(6, 199, 85, 255), outline=None)
        p.text(cx, y0 + 57, "แชต: \"เจ้าหน้าที่ศาล\"", 34, fill=WHITE)
        p.rrect(x0 + 30, y0 + 140, x1 - 120, y0 + 400, 20, fill=(245, 245, 248, 255), outline=GREY, width=3)
        p.circle(x0 + 120, y0 + 220, 30, fill=(200, 160, 60, 255), outline=None)
        p.text(x0 + 200, y0 + 300, "หมายศาล.jpg", 30, fill=GREY, weight="SemiBold")
        p.rrect(x0 + 30, y0 + 430, x1 - 30, y0 + 540, 20, fill=(255, 235, 235, 255), outline=None)
        p.text(cx, y0 + 485, "กดลิงก์ยืนยันตัวตน", 34, fill=RED)
    return screen


def envelope(label="ไปรษณีย์ลงทะเบียน"):
    def d(p):
        p.rrect(6, 40, 494, 334, 20, fill=(250, 240, 210, 255), width=7)
        p.poly([(10, 44), (250, 200), (490, 44)], fill=(240, 225, 185, 255), width=6)
        p.circle(250, 200, 40, fill=RED, width=6)
        p.text(250, 204, "ศาล", 30, fill=WHITE)
        p.rrect(140, 260, 360, 320, 14, fill=WHITE, width=4)
        p.text(250, 290, label, 26, fill=NAVY)
    return g.sprite(500, 340, d)


def search_court():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 57, "เว็บศาลยุติธรรม", 38, fill=WHITE)
        p.text(cx, y0 + 170, "ติดต่อศาล", 40, fill=BLACK)
        for i, t in enumerate(("ศาลแพ่ง", "ศาลอาญา", "ศาลจังหวัด...")):
            p.rrect(x0 + 40, y0 + 220 + i * 100, x1 - 40, y0 + 300 + i * 100, 18, fill=(240, 242, 246, 255), outline=None)
            p.text(cx, y0 + 260 + i * 100, t, 34, fill=NAVY)
    return screen


def case_status():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 57, "ตรวจสอบคดีของฉัน", 38, fill=WHITE)
        p.rrect(x0 + 30, y0 + 160, x1 - 30, y0 + 330, 24, fill=(230, 248, 236, 255), outline=None)
        p.text(cx, y0 + 215, "สถานะ:", 34, fill=GREY, weight="SemiBold")
        p.text(cx, y0 + 280, "ไม่พบคดี", 52, fill=GREEN)
        p.text(cx, y0 + 400, "ตัวอย่างหน้าจอ", 26, fill=GREY, weight="Medium")
    return screen


def scales():
    import math as _m

    def d(p):
        p.line([(250, 60), (250, 380)], fill=(200, 170, 90, 255), width=14)
        p.rect(170, 380, 330, 400, fill=(200, 170, 90, 255), width=5)
        a = _m.radians(14)
        lx, ly = 250 - 190 * _m.cos(a), 90 + 190 * _m.sin(a)
        rx, ry = 250 + 190 * _m.cos(a), 90 - 190 * _m.sin(a)
        p.line([(lx, ly), (rx, ry)], fill=(200, 170, 90, 255), width=12)
        for x, y, lab, col in ((lx, ly, "อีกฝ่าย", CHALK_RED), (rx, ry, "เรา (ไม่มา)", WHITE)):
            p.line([(x, y), (x - 50, y + 90)], fill=WHITE, width=3)
            p.line([(x, y), (x + 50, y + 90)], fill=WHITE, width=3)
            p.chord(x - 70, y + 50, x + 70, y + 130, 0, 180, fill=(220, 200, 130, 255), width=5)
            p.text(x, y + 160, lab, 36, fill=col)
    return g.sprite(500, 460, d)


def sun():
    def d(p):
        import math as _m
        for k in range(8):
            a = k * _m.pi / 4
            p.line([(80 + 50 * _m.cos(a), 80 + 50 * _m.sin(a)), (80 + 75 * _m.cos(a), 80 + 75 * _m.sin(a))], fill=YELLOW, width=8)
        p.circle(80, 80, 38, fill=YELLOW, width=5)
    return g.sprite(160, 160, d)


def house_icon():
    def d(p):
        p.poly([(10, 90), (110, 10), (210, 90)], fill=(240, 120, 100, 255), width=6)
        p.rect(30, 90, 190, 200, fill=(250, 235, 210, 255), width=6)
        p.rect(90, 130, 130, 200, fill=(150, 100, 70, 255), width=4)
    return g.sprite(220, 210, d)


# ---------------------------------------------------------------- scenes
def fly(img, x, y, t0, dx=0, dy=0, **kw):
    e = El(img, x, y, t0, anim="fly", **kw)
    e.dx, e.dy = dx, dy
    return e


def notif(title, sub, col=(6, 199, 85, 255)):
    def d(p):
        p.rrect(6, 6, 554, 124, 28, fill=WHITE, width=6)
        p.rrect(24, 24, 104, 104, 20, fill=col, outline=None)
        p.text(64, 66, "LINE", 24, fill=WHITE)
        p.text(330, 46, title, 36, fill=BLACK)
        p.text(330, 94, sub, 28, fill=RED, weight="SemiBold")
    return g.sprite(560, 130, d)


def ringing_phone():
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 80, "09:41", 90, fill=(60, 60, 70, 255))
        p.text(cx, y0 + 160, "วันจันทร์", 34, fill=GREY, weight="SemiBold")
    return screen


def hook(c):
    t = c.kw("ยังไง", frac=0.3)
    els = [
        El(g.label_text("ได้หมายศาลทางไลน์?", 92, fill=YELLOW, stroke=10), 540, 330, 0, anim="none", sfx=False),
        El(g.phone(560, 900, ringing_phone()), 540, 860, 0, anim="none", shake=3, sfx=False),
    ]
    rows = (("หมายเรียกศาล", "คดีฟอกเงิน ด่วน!"), ("เจ้าหน้าที่ศาล", "ส่งรูปหมายศาล 1 รูป"), ("เจ้าหน้าที่ศาล", "โอนตรวจสอบภายในวันนี้"))
    for i, (ti, su) in enumerate(rows):
        els.append(fly(notif(ti, su), 540, 680 + i * 150, 0.05 + i * 0.28, dy=-420, sfx=True))
    els += [
        El(g.stamp("จริงหรือปลอม?", size=96, angle=-8), 540, 1130, t),
        El(g.symbol("!", col=RED, size=150), 140, 640, 0.2, bob=10, sfx=False),
        El(g.symbol("!", col=RED, size=120), 950, 1010, 0.5, bob=10, sfx=False),
    ]
    return bg("dark"), els


def two(c):
    t_fake = c.kw("ปลอม")
    t_spot = c.kw("จับผิด")
    vs = g.label_text("VS", 120, fill=RED, stroke=10, stroke_fill=WHITE)
    return bg("room_n"), [
        top("จับผิด: หมายจริง vs หมายปลอม", t0=0),
        fly(summons_doc("A", BLUE, REAL), 285, 650, 0.05, dx=-700),
        fly(summons_doc("B", (240, 140, 60, 255), FAKE), 795, 650, t_fake - 0.2, dx=700),
        El(vs, 540, 660, t_fake + 0.15),
        El(g.magnifier(), 330, 720, t_fake + 0.5, t_spot, bob=6),
        El(g.magnifier(), 840, 720, t_spot, bob=6),
        El(g.pill("ใบไหนจริง?", bg=YELLOW, size=56), 540, 935, t_fake + 0.6),
        El(ch("boy", "think", "think", scale=0.6), 540, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def who(c):
    return bg("class"), [
        top("จุดที่ 1: ใครเอามาส่ง", t0=0),
        El(chalk("หมายจริง", 90, CHALK_GREEN), 540, 450, 0.1),
        El(chalk("เจ้าพนักงานศาลนำส่ง", 64), 540, 590, c.kw("เจ้าพนักงาน")),
        El(chalk("ป.วิ.พ. มาตรา 70", 36, CHALK, "Medium"), 540, 670, c.kw("เจ้าพนักงาน") + 0.3, sfx=False),
        El(chalk("หรือ ไปรษณีย์ลงทะเบียนตอบรับ", 60), 540, 800, c.kw("ไปรษณีย์ลงทะเบียน")),
        El(chalk("ป.วิ.พ. มาตรา 73 ทวิ", 36, CHALK, "Medium"), 540, 880, c.kw("ตอบรับ"), sfx=False),
        El(ch("police", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def when(c):
    return bg("class"), [
        top("ส่งเมื่อไหร่ ส่งที่ไหน", t0=0),
        El(sun(), 330, 560, c.kw("กลางวัน")),
        El(chalk("ตอนกลางวัน", 66, YELLOW), 330, 700, c.kw("กลางวัน")),
        El(house_icon(), 760, 560, c.kw("บ้าน")),
        El(chalk("ที่บ้าน / ที่ทำงาน", 60, YELLOW), 760, 700, c.kw("ทำงาน")),
        El(chalk("ป.วิ.พ. มาตรา 74", 40, CHALK, "Medium"), 540, 860, c.kw("เรา"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def fake_line(c):
    return bg("room_o"), [
        top("หมายปลอม มักมาทาง...", col=RED, fg=WHITE, t0=0),
        El(g.phone(480, 800, line_chat()), 700, 860, c.kw("ไลน์")),
        El(g.pill("ไลน์ / อีเมล / SMS", bg=WHITE, size=50), 700, 400, c.kw("อีเมล")),
        El(g.xmark(70), 920, 560, c.kw("ตราครุฑ")),
        El(ch("girl", "shock", "phone", scale=0.6), 240, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def real_parts(c):
    return bg("class"), [
        top("จุดที่ 2: ข้างในเขียนอะไร", t0=0),
        El(chalk("หมายจริงต้องมี", 70, CHALK_GREEN), 540, 450, 0.1),
        El(g.checkmark(40), 250, 580, c.kw("ศาล")),
        El(chalk("ชื่อศาล", 64), 500, 580, c.kw("ศาล"), sfx=False),
        El(g.checkmark(40), 250, 700, c.kw("คดี")),
        El(chalk("เลขคดี", 64), 500, 700, c.kw("คดี"), sfx=False),
        El(g.checkmark(40), 250, 820, c.kw("วันที่")),
        El(chalk("วันที่ต้องไปศาล", 64), 560, 820, c.kw("วันที่"), sfx=False),
        El(ch("officer", "smile", "point", flip=True, scale=0.6), 940, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def fake_threat(c):
    t = c.kw("พิสูจน์")
    return bg("dark"), [
        El(g.bubble("บัญชีคุณพัวพันฟอกเงิน!\nโอนมาตรวจสอบด่วน", size=48, bg=(255, 230, 230, 255), fg=RED, tail="left"), 540, 480, c.kw("ขู่"), shake=4),
        El(summons_doc("B", (240, 140, 60, 255), FAKE), 540, 900, c.kw("ฟอกเงิน")),
        El(g.stamp("ปลอม", size=120), 560, 900, t),
        El(ch("boy", "shock", "phone", scale=0.55), 150, 1250, 0, anim="none", shake=3, sfx=False),
    ]


def victim(c):
    t = c.kw("ขั้นตอน")
    return bg("class"), [
        top("คดีจริง (ตำรวจนครบาล)", t0=0),
        El(chalk("เหยื่อโอน ฿200,000", 86, CHALK_RED), 540, 460, c.kw("แสน")),
        El(arrow(110, col=WHITE), 540, 580, c.kw("บัญชีม้า") - 0.15, sfx=False),
        El(chalk("บัญชีม้า ของแก๊งคอลเซ็นเตอร์", 58, YELLOW), 540, 700, c.kw("บัญชีม้า")),
        El(g.stamp("ศาลไม่ให้โอนเงินแบบนี้", size=60, angle=-5), 540, 880, t),
        El(ch("girl", "worry", "down", scale=0.6), 140, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def check(c):
    return bg("office_g"), [
        top("จุดที่ 3: เช็กยังไง", col=GREEN, fg=WHITE, t0=0),
        El(g.pill("เบอร์บนหมาย", bg=WHITE, size=46), 330, 520, c.kw("เบอร์")),
        El(g.xmark(46), 560, 520, c.kw("หมาย")),
        El(g.phone(420, 700, search_court()), 520, 920, c.kw("เว็บไซต์")),
        El(g.checkmark(50), 760, 680, c.kw("โทร", n=1, frac=0.9)),
        El(ch("girl", "smile", "phone", scale=0.6), 170, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def online(c):
    return bg("office_g"), [
        top("เช็กสถานะคดีออนไลน์", col=GREEN, fg=WHITE, t0=0),
        El(g.phone(480, 760, case_status()), 520, 830, c.kw("ระบบ")),
        El(g.pill("ไม่ต้องเดินทางไปศาล", bg=YELLOW, size=50), 520, 1260, c.kw("เดินทาง")),
        El(ch("grandma", "happy", "down", scale=0.6), 160, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def fake_do(c):
    return bg("room_n"), [
        top("ถ้าเป็นหมายปลอม", col=RED, fg=WHITE, t0=0),
        El(g.xmark(46), 280, 520, c.kw("ลิงก์")),
        El(g.label_text("อย่ากดลิงก์", 60, fill=BLACK), 540, 520, c.kw("ลิงก์"), sfx=False),
        El(g.xmark(46), 280, 650, c.kw("โอน")),
        El(g.label_text("อย่าโอน", 60, fill=BLACK), 500, 650, c.kw("โอน"), sfx=False),
        El(scaled(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์"), 0.85), 540, 860, c.kw("หนึ่ง", frac=0.5)),
        El(ch("boy", "angry", "hip", scale=0.6), 540, 1240, 0, anim="none", bob=3, sfx=False),
    ]


def real_do(c):
    return bg("class"), [
        top("ถ้าเป็นหมายจริง", col=GREEN, fg=WHITE, t0=0),
        El(chalk("ห้ามเพิกเฉย!", 110, YELLOW), 540, 460, 0.1),
        El(scales(), 540, 760, c.kw("ศาล")),
        El(chalk("ไม่ไปศาล อาจแพ้โดยไม่ได้สู้", 54, CHALK_RED), 540, 1010, c.kw("แพ้")),
        El(ch("girl", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def question(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_h"), [
        top("คุณเคยเจอไหม?", t0=0),
        El(g.pill("เคยได้หมายศาลปลอมทางไลน์ไหม?", bg=WHITE, size=46), 540, 560, c.kw("หมายศาล")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1050, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1050, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1050, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("เคย! เกือบโอน", size=42, tail="left"), 300, 790, t_c),
        El(g.bubble("บล็อกทันที", size=42, tail="right"), 780, 790, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("street"), [
        top("รู้ทันโจร ทุกเรื่องใกล้ตัว", t0=c.kw("โจร")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(g.follow_btn(), 1.5), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, two, who, when, fake_line, real_parts, fake_threat, victim, check, online,
                                  fake_do, real_do, question, follow]}
