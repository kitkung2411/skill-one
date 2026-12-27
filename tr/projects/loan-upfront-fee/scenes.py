"""Scenes for 'กู้เงินออนไลน์ ทำไมถึงห้ามโอนเงินก่อน'. One function per segment scene id."""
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



# ---------------------------------------------------------------- local props
ORANGE = (255, 140, 50, 255)


def approved_screen(fee_btn=True):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 110, 24, fill=GREEN, outline=None)
        p.text(cx, y0 + 62, "แอปกู้ด่วน", 44, fill=WHITE)
        p.text(cx, y0 + 190, "อนุมัติแล้ว!", 50, fill=GREEN)
        p.text(cx, y0 + 290, "฿20,000", 84, fill=BLACK)
        p.text(cx, y0 + 380, "ยอดที่ได้รับตอนนี้: ฿0", 32, fill=GREY, weight="Medium")
        if fee_btn:
            p.rrect(x0 + 30, y1 - 170, x1 - 30, y1 - 50, 40, fill=RED, outline=None)
            p.text(cx, y1 - 128, "โอนค่าประกันก่อน", 38, fill=WHITE)
            p.text(cx, y1 - 82, "฿500", 38, fill=WHITE)
    return screen


def chat_screen(title="แชต: เจ้าหน้าที่สินเชื่อ", blocked=False):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, title, 36, fill=GREY, weight="SemiBold")
        if blocked:
            p.rrect(x0 + 30, y1 - 200, x1 - 30, y1 - 110, 30, fill=(235, 236, 240, 255), outline=None)
            p.text(cx, y1 - 155, "ผู้ใช้นี้ถูกบล็อก", 38, fill=RED)
    return screen


def wallet_empty():
    def d(p):
        p.rrect(10, 60, 410, 300, 40, fill=(150, 100, 70, 255), width=7)
        p.rrect(250, 140, 420, 220, 24, fill=(170, 120, 85, 255), width=6)
        p.circle(300, 180, 14, fill=YELLOW, width=4)
        p.text(200, 360, "ว่างเปล่า", 46, fill=WHITE)
    return g.sprite(430, 400, d)


def search_box(query="บริษัท กู้ด่วน จำกัด", result="ไม่พบข้อมูล"):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 100, 24, fill=NAVY, outline=None)
        p.text(cx, y0 + 57, "เช็กรายชื่อ แบงก์ชาติ", 38, fill=WHITE)
        p.rrect(x0 + 30, y0 + 150, x1 - 30, y0 + 240, 45, fill=WHITE, outline=GREY, width=4)
        p.text(cx, y0 + 196, query, 34, fill=BLACK, weight="SemiBold")
        p.rrect(x0 + 30, y0 + 300, x1 - 30, y0 + 420, 24, fill=(255, 235, 235, 255), outline=None)
        p.text(cx, y0 + 362, result, 50, fill=RED)
    return screen


def selfie_card():
    def d(p):
        p.rrect(6, 6, 314, 414, 24, fill=(200, 230, 250, 255), width=6)
        p.circle(160, 140, 60, fill=SKIN_C, width=5)
        p.chord(60, 200, 260, 400, 180, 360, fill=(46, 196, 182, 255), width=5)
        p.rrect(170, 250, 300, 330, 10, fill=(225, 240, 255, 255), width=4)
        p.text(160, 385, "เซลฟี่ถือบัตร", 32, fill=NAVY)
    return g.sprite(320, 420, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t = c.kw("ห้าม", frac=0.6)
    return bg("street"), [
        top("กู้เงินออนไลน์", t0=0),
        El(ch("girl", "smile", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(g.phone(460, 820, approved_screen()), 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("ห้ามโอนก่อน!", size=96), 640, 560, t),
        El(g.symbol("?", col=RED, size=140), 120, 560, t + 0.12, bob=10, sfx=False),
        El(g.symbol("?", col=RED, size=110), 990, 1200, t + 0.2, bob=10, sfx=False),
    ]


def four_reasons(c):
    els = [
        El(g.label_text("4 เหตุผล", 130, fill=YELLOW), 540, 480, 0.0),
        El(g.label_text("ทำไมห้ามโอนเงินก่อนกู้", 66, fill=WHITE), 540, 630, 0.15, sfx=False),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    t = c.kw("สี่")
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 850, t + i * 0.12))
    return bg("class"), els


def s1_legal(c):
    t_p = c.kw("ตำรวจ")
    els = header(1, "ที่ถูกกฎหมาย ไม่เรียกเงินก่อน")
    els += [
        El(g.bubble("ผู้ให้บริการที่ได้รับอนุญาต\nไม่เรียกค่าธรรมเนียมล่วงหน้า", size=44, tail="right"), 520, 640, t_p),
        El(g.pill("ห้ามโอนก่อนได้เงินกู้", bg=RED, fg=WHITE, size=56), 540, 860, c.kw("ล่วงหน้า", frac=0.85)),
        El(ch("police", "smile", "point", flip=True, scale=0.7), 840, 1190, t_p - 0.1, sfx=False),
        El(ch("girl", "worry", "phone", scale=0.65), 220, 1210, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def s1_names(c):
    names = (("ประกัน", "ค่าประกัน ฿500"), ("มัดจำ", "ค่ามัดจำ ฿1,000"), ("วงเงิน", "ค่าเปิดวงเงิน ฿1,500"))
    els = [top("ชื่อต่างกัน แต่มุกเดียวกัน", t0=0)]
    for i, (k, txt) in enumerate(names):
        els.append(El(g.pill(txt, bg=WHITE, size=56), 540, 500 + i * 150, c.kw(k)))
    els += [
        El(g.stamp("มุกเดียวกัน", size=100), 560, 990, c.kw("มุก")),
        El(ch("girl", "shock", "down", scale=0.6), 150, 1230, 0, anim="none", shake=2, sfx=False),
    ]
    return bg("room"), els


def s2_nomoney(c):
    t_fee = c.kw("ค่าธรรมเนียม")
    els = header(2, "ไม่ได้มีเงินให้กู้ตั้งแต่แรก")
    els += [
        El(wallet_empty(), 540, 620, c.kw("ไม่", frac=0.2)),
        El(g.pill("รายได้แก๊ง = ค่าธรรมเนียม", bg=RED, fg=WHITE, size=56), 540, 920, t_fee),
        El(g.bill(), 300, 1060, t_fee + 0.2, bob=12, sfx=False),
        El(g.bill(), 780, 1060, t_fee + 0.3, bob=12, sfx=False),
        El(ch("boy", "angry", "hip", scale=0.6), 160, 1240, 0, anim="none", bob=3, sfx=False),
    ]
    return bg("dark"), els


def s2_block(c):
    t_b = c.kw("บล็อก")
    return bg("room"), [
        El(g.phone(560, 900, chat_screen(blocked=True)), 600, 820, 0.0, sfx=False),
        El(g.bubble("โอนค่าประกันแล้วนะคะ", size=44, bg=(220, 245, 230, 255), tail="right"), 640, 520, 0.05, sfx=False),
        El(g.xmark(90), 600, 760, t_b),
        El(g.pill("หายเงียบ", bg=BLACK, fg=WHITE, size=60), 600, 1180, c.kw("หายเงียบ")),
        El(ch("girl", "shock", "phone", scale=0.62), 160, 1230, 0, anim="none", shake=3, sfx=False),
    ]


def s3_loop(c):
    steps = (("ครั้งแรก", "ค่าประกัน ฿500", WHITE, BLACK), ("ปลดล็อก", "ค่าปลดล็อก ฿1,500", YELLOW, BLACK),
             ("แก้", "ค่าแก้ข้อมูล ฿3,000", RED, WHITE))
    els = header(3, "โอนครั้งแรก มักไม่จบ")
    for i, (k, txt, col, fg) in enumerate(steps):
        y = 520 + i * 220
        els.append(El(g.pill(txt, bg=col, fg=fg, size=58), 560, y, c.kw(k)))
        if i < 2:
            els.append(El(arrow(110, col=RED), 560, y + 110, c.kw(steps[i + 1][0]) - 0.15, sfx=False))
    els += [
        El(g.bubble("เลขบัญชีผิดค่ะ!", size=42, bg=(255, 230, 230, 255), fg=RED, tail="right"), 820, 410, c.kw("ผิด"), shake=3),
        El(g.label_text("ตัวอย่าง", 30, fill=GREY, weight="Medium"), 560, 1060, c.kw("ครั้งแรก"), sfx=False),
        El(ch("girl", "worry", "phone", scale=0.6), 150, 1240, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def s3_more(c):
    t_lose = c.kw("ยิ่ง")
    els = [El(g.label_text("ยิ่งโอน ยิ่งเสีย", 120, fill=RED, stroke=10, stroke_fill=WHITE), 540, 480, t_lose)]
    for i, (x, y) in enumerate(((300, 700), (520, 650), (760, 720), (400, 860), (660, 880))):
        els.append(El(g.bill(), x, y, c.kw("โอน") + i * 0.1, bob=14, sfx=(i == 0)))
    els += [
        El(g.drop(), 640, 960, c.kw("ยอม")),
        El(ch("girl", "worry", "phone"), 540, 1110, 0, anim="none", shake=2, sfx=False),
    ]
    return bg("dark"), els


def s4_data(c):
    els = header(4, "ข้อมูลที่ส่งไป ถูกใช้ต่อ")
    els += [
        El(scaled(id_card(), 0.75), 330, 600, c.kw("ข้อมูล")),
        El(selfie_card(), 790, 640, c.kw("ส่ง")),
        El(account_card("เลขบัญชีของเรา", "xxx-x-x5678", w=560), 540, 990, c.kw("บัญชี")),
        El(g.stamp("สวมรอย", size=110), 560, 700, c.kw("สวมรอย")),
        El(ch("boy", "shock", "down", scale=0.6), 150, 1240, 0, anim="none", shake=2, sfx=False),
    ]
    return bg("room"), els


def check_bot(c):
    t_no = c.kw("เจอ")
    return bg("office"), [
        top("ก่อนกู้ เช็กก่อน", col=GREEN, fg=WHITE, t0=0),
        El(g.phone(560, 760, search_box()), 600, 780, c.kw("ค้น", frac=0.3)),
        El(g.xmark(80), 880, 900, t_no),
        El(g.pill("ไม่เจอชื่อ อย่ากู้!", bg=RED, fg=WHITE, size=58), 600, 1230, c.kw("อย่า")),
        El(g.magnifier(), 250, 560, c.kw("ค้น"), bob=8, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 150, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def stop_pay(c):
    els = [top("ถ้าโอนไปแล้ว", col=RED, fg=WHITE, t0=0), El(scaled(folder_sprite(), 0.8), 540, 580, c.kw("เก็บ", frac=0.4))]
    rows = (("หยุด", "หยุดโอนเพิ่มทันที", False), ("สลิป", "เก็บสลิป", True), ("แชต", "เก็บแชต", True))
    for i, (k, txt, ok) in enumerate(rows):
        y = 880 + i * 130
        els.append(El(g.checkmark(44) if ok else g.xmark(44), 330, y, c.kw(k)))
        els.append(El(g.label_text(txt, 60, fill=BLACK), 600, y, c.kw(k), sfx=False))
    return bg("room"), els


def hotline(c):
    return bg("office"), [
        top("แจ้งให้เร็วที่สุด", t0=0),
        El(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์"), 540, 680, c.kw("หนึ่ง", frac=0.4)),
        El(ch("girl", "smile", "phone", scale=0.8), 280, 1210, 0, anim="none", bob=4, sfx=False),
        El(g.checkmark(55), 760, 1000, c.kw("เร็ว")),
    ]


def new_card(c):
    t_new = c.kw("ใหม่")
    return bg("office"), [
        top("ส่งรูปบัตรไปแล้ว?", t0=0),
        El(scaled(id_card(), 0.7), 330, 640, c.kw("บัตร")),
        El(g.xmark(60), 330, 640, t_new - 0.3, sfx=False),
        El(arrow(150, col=GREEN, horizontal=True), 560, 640, t_new - 0.15, sfx=False),
        El(scaled(id_card(), 0.7), 800, 640, t_new),
        El(g.pill("ทำบัตรใหม่ได้", bg=GREEN, fg=WHITE, size=60), 560, 900, t_new + 0.1, sfx=False),
        El(ch("officer", "smile", "wave", flip=True, scale=0.65), 860, 1210, 0.1, sfx=False),
        El(ch("girl", "happy", "down", scale=0.65), 220, 1210, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    def sofa(p):
        p.rrect(8, 8, 892, 200, 40, fill=(110, 150, 200, 255), width=7)
        p.rrect(8, 150, 892, 300, 30, fill=(90, 130, 180, 255), width=7)
        p.rrect(0, 120, 90, 300, 30, fill=(80, 120, 170, 255), width=7)
        p.rrect(810, 120, 900, 300, 30, fill=(80, 120, 170, 255), width=7)
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณเคยเจอไหม?", t0=0),
        El(g.pill("เคยโดนเรียกค่าอะไร ก่อนได้เงินกู้?", bg=WHITE, size=48), 540, 560, c.kw("เรียก")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1000, 0, anim="none", bob=3, sfx=False),
        El(g.sprite(900, 300, sofa), 540, 1150, 0, anim="none", sfx=False),
        El(g.bubble("ค่าประกัน!", size=44, tail="left"), 300, 720, t_c),
        El(g.bubble("ค่าเปิดวงเงิน", size=44, tail="right"), 770, 720, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, four_reasons, s1_legal, s1_names, s2_nomoney, s2_block, s3_loop, s3_more,
                                  s4_data, check_bot, stop_pay, hotline, new_card, question, follow]}
