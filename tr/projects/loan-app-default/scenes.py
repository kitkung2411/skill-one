"""Scenes for 'บิดแอปเงินกู้เถื่อน เป็นอะไรไหม'. One function per segment scene id."""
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


# ---------------------------------------------------------------- scenes
def hook(c):
    ph = g.phone(460, 820, loan_screen())
    t = c.kw("ผิด", frac=0.6)
    return bg("street"), [
        top("กู้แอปเถื่อน แล้วบิด", t0=0),
        El(ch("girl", "smile", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(ph, 730, 830, 0, anim="none", sfx=False),
        El(g.stamp("ผิดไหม?", size=110), 620, 560, t),
        El(g.symbol("?", col=RED, size=140), 120, 560, t + 0.12, bob=10, sfx=False),
        El(g.symbol("?", col=RED, size=110), 980, 1150, t + 0.2, bob=10, sfx=False),
    ]


def four_points(c):
    els = [
        El(g.label_text("4 ข้อ ต้องรู้", 130, fill=YELLOW), 540, 500, 0.0),
        El(g.label_text("ก่อนคิดจะบิดหนี้แอปเถื่อน", 62, fill=WHITE), 540, 640, 0.15, sfx=False),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    t = c.kw("สี่")
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 850, t + i * 0.12))
    return bg("class"), els


def s1_civil(c):
    t_jail = c.kw("ติดคุก")
    els = header(1, "ไม่จ่ายหนี้ ไม่ติดคุก")
    els += [
        El(scaled(handcuffs(), 0.75), 540, 590, 0.1, sfx=False),
        El(g.xmark(90), 560, 590, t_jail),
        El(g.pill("หนี้เงินกู้ = คดีแพ่ง", bg=GREEN, fg=WHITE, size=60), 600, 900, c.kw("แพ่ง")),
        El(g.gavel(), 840, 1150, c.kw("แพ่ง") + 0.2, sfx=False),
        El(ch("girl", "happy", "down", scale=0.65), 170, 1210, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def s1_threat(c):
    t_scare = c.kw("แค่")
    return bg("dark"), [
        El(g.phone(560, 900, sms(["ไม่จ่ายภายในวันนี้", "แจ้งจับแน่!"], "")), 600, 820, 0.0, sfx=False),
        El(g.bubble("จะแจ้งตำรวจจับ!", size=48, bg=(255, 230, 230, 255), fg=RED, tail="left"), 560, 450, c.kw("ขู่"), t_scare, shake=5),
        El(g.stamp("แค่ขู่ให้กลัว", size=90), 600, 760, t_scare),
        El(ch("boy", "worry", "phone", scale=0.65), 150, 1230, 0, anim="none", shake=3, sfx=False),
    ]


def s1_except(c):
    return bg("room"), [
        top("ยกเว้น!", col=RED, fg=WHITE, t0=0),
        El(id_card(), 560, 600, c.kw("ชื่อ")),
        El(g.stamp("ชื่อคนอื่น", size=70), 700, 720, c.kw("คนอื่น")),
        El(g.pill("หลอกเขาตั้งแต่แรก", bg=WHITE, size=56), 600, 930, c.kw("หลอก")),
        El(g.pill("แบบนั้น อีกเรื่อง", bg=YELLOW, size=56), 600, 1060, c.kw("อีก")),
        El(g.symbol("!", col=RED, size=140), 930, 450, c.kw("ยกเว้น", frac=0.05) + 0.2, sfx=False),
        El(ch("girl", "worry", "think", scale=0.62), 160, 1220, 0, anim="none", bob=4, sfx=False),
    ]


def s2_void(c):
    els = header(2, "ดอกเบี้ยเป็นโมฆะ")
    els += [
        El(g.label_text("ดอกเบี้ย", 150, fill=BLACK), 540, 640, 0.1, sfx=False),
        El(g.stamp("โมฆะ", size=130), 560, 660, c.kw("โมฆะ")),
        El(g.bill(), 220, 900, 0.2, bob=12, sfx=False),
        El(g.bill(), 860, 880, 0.3, bob=12, sfx=False),
        El(ch("girl", "shock", "down", scale=0.65), 540, 1170, 0, anim="none", bob=3, sfx=False),
    ]
    return bg("room"), els


def s2_cap(c):
    t15 = c.kw("สิบห้า")
    return bg("class"), [
        top("คนปล่อยกู้ไม่มีใบอนุญาต", t0=0),
        El(g.label_text("ไม่เกิน 15% ต่อปี", 96, fill=YELLOW), 540, 450, t15),
        El(g.label_text("ป.พ.พ. มาตรา 654", 44, fill=WHITE, weight="SemiBold"), 540, 545, t15 + 0.25, sfx=False),
        El(scaled(bars(), 0.62), 560, 810, 0.15, anim="grow"),
        El(g.label_text("แอปเถื่อนบางเจ้าคิดหลายพัน % ต่อปี (Thai PBS Verify)", 30, fill=GREY, weight="Medium"), 540, 1110, c.kw("ปี"), sfx=False),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s2_penalty(c):
    t_j = c.kw("จำคุก")
    return bg("office"), [
        El(g.stamp("ดอกทั้งหมด = โมฆะ", size=80, angle=-6), 540, 460, c.kw("โมฆะ")),
        El(g.pill("คนปล่อยกู้มีโทษ", bg=RED, fg=WHITE, size=56), 540, 620, c.kw("ปล่อย")),
        El(g.label_text("จำคุกสูงสุด 2 ปี", 84, fill=BLACK), 540, 760, t_j),
        El(g.label_text("ปรับสูงสุด 200,000 บาท", 64, fill=RED), 540, 880, c.kw("ปรับ")),
        El(g.label_text("พ.ร.บ.ห้ามเรียกดอกเบี้ยเกินอัตรา 2560", 34, fill=GREY, weight="Medium"), 540, 975, c.kw("ปรับ") + 0.3, sfx=False),
        El(g.gavel(), 850, 1170, t_j + 0.15),
        El(ch("police", "angry", "point", scale=0.65), 170, 1210, 0, anim="none", bob=4, sfx=False),
    ]


def s3_principal(c):
    els = header(3, "แต่เงินต้นยังเป็นหนี้")
    els += [
        El(g.pill("เงินต้น", bg=WHITE, size=80), 540, 520, c.kw("เงินต้น")),
        El(g.pill("นับจากเงินที่ได้จริง", bg=GREEN, fg=WHITE, size=56), 540, 1000, c.kw("จริง")),
        El(ch("girl", "worry", "down", scale=0.65), 170, 1210, 0, anim="none", bob=4, sfx=False),
    ]
    for i, (x, y) in enumerate(((420, 700), (560, 680), (700, 710), (490, 820), (630, 830))):
        els.append(El(g.bill(), x, y, c.kw("เงินต้น") + 0.15 + i * 0.08, sfx=(i == 0)))
    return bg("room"), els


def s3_math(c):
    t_got = c.kw("ได้มา")
    t_real = c.kw("หนี้")
    return bg("class"), [
        El(g.label_text("กู้ ฿30,000", 110, fill=WHITE), 540, 470, 0.0, sfx=False),
        El(strike(560), 540, 480, t_got, anim="wipe"),
        El(g.label_text("ได้จริง ฿18,000", 96, fill=YELLOW), 540, 640, t_got),
        El(arrow(150, col=WHITE), 540, 790, t_real - 0.15, sfx=False),
        El(g.pill("หนี้จริง ฿18,000", bg=GREEN, fg=WHITE, size=74), 540, 950, t_real),
        El(g.checkmark(50), 900, 950, c.kw("แปด", n=1, frac=0.9)),
        El(ch("boy", "smile", "point", scale=0.62), 140, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def s3_paid(c):
    return bg("office"), [
        top("ดอกที่จ่ายไปแล้ว", t0=0),
        El(g.label_text("฿18,000", 100, fill=BLACK), 540, 520, c.kw("หัก")),
        El(g.label_text("− ดอกที่จ่ายแล้ว", 70, fill=RED), 540, 640, c.kw("หัก") + 0.2, sfx=False),
        El(g.pill("หักจากเงินต้นได้?", bg=WHITE, size=56), 540, 800, c.kw("เงินต้น")),
        El(g.pill("ขึ้นกับแต่ละกรณี", bg=YELLOW, size=60), 540, 950, c.kw("กรณี", frac=0.85)),
        El(g.symbol("?", col=BLUE, size=130), 900, 560, c.kw("นักกฎหมาย"), bob=8),
        El(ch("officer", "smile", "think", flip=True, scale=0.65), 880, 1210, c.kw("นักกฎหมาย"), sfx=False),
        El(ch("girl", "worry", "down", scale=0.65), 180, 1210, 0, anim="none", bob=4, sfx=False),
    ]


def s4_shame(c):
    els = header(4, "ทวงผิดกฎหมาย แจ้งความได้")
    els += [
        El(g.phone(500, 820, social_post()), 650, 880, c.kw("ประจาน", frac=0.7)),
        El(g.bubble("เพื่อนคุณเป็นหนี้นะ!", size=44, bg=(255, 230, 230, 255), fg=RED, tail="left"), 360, 470, c.kw("เพื่อน"), shake=3),
        El(g.xmark(90), 900, 600, c.kw("โซเชียล", frac=0.9)),
        El(ch("girl", "shock", "down", scale=0.65), 160, 1210, 0, anim="none", shake=2, sfx=False),
    ]
    return bg("room"), els


def s4_law(c):
    return bg("office"), [
        top("พ.ร.บ.การทวงถามหนี้ 2558", t0=0),
        El(g.label_text("ผิดกฎหมายทวงหนี้", 86, fill=BLACK), 540, 640, 0.1, sfx=False),
        El(g.label_text("จำคุกสูงสุด 1 ปี", 96, fill=RED), 540, 790, c.kw("จำคุก")),
        El(g.label_text("ปรับสูงสุด 100,000 บาท", 50, fill=GREY, weight="SemiBold"), 540, 900, c.kw("ปี", frac=0.9), sfx=False),
        El(ch("police", "angry", "point", flip=True, scale=0.7), 800, 1180, 0, anim="none", bob=4, sfx=False),
        El(ch("girl", "smile", "down", scale=0.65), 260, 1210, 0, anim="none", bob=4, sfx=False),
    ]


def s4_extort(c):
    t = c.kw("กรรโชก", frac=0.8)
    return bg("dark"), [
        El(g.bubble("จ่ายดอกมา\nไม่งั้นเจอดี!", size=54, bg=(255, 230, 230, 255), fg=RED, tail="left"), 540, 520, c.kw("ขู่"), shake=5),
        El(g.stamp("กรรโชก", size=130), 560, 820, t),
        El(g.label_text("ป.อ. มาตรา 337", 56, fill=WHITE), 560, 980, t + 0.25, sfx=False),
        El(ch("boy", "shock", "phone", scale=0.65), 160, 1230, 0, anim="none", shake=3, sfx=False),
    ]


def todo_intro(c):
    return bg("street"), [
        El(g.label_text("แทนที่จะบิดเงียบ", 100, fill=WHITE, stroke=10), 540, 470, 0.0, sfx=False),
        El(g.pill("ทำแบบนี้!", bg=GREEN, fg=WHITE, size=80), 540, 640, c.kw("ทำ")),
        El(ch("girl", "smile", "hip"), 540, 1040, 0, anim="none", bob=4, sfx=False),
    ]


def todo_list(c):
    els = [top("ทำทันที", t0=0), El(scaled(folder_sprite(), 0.8), 540, 560, c.kw("เก็บ", frac=0.05))]
    rows = (("แชต", "เก็บแชต + สลิปทุกใบ", True), ("หยุด", "หยุดกู้ใหม่มาโปะ", False), ("บัตร", "อย่าส่งบัตร / เซลฟี่เพิ่ม", False))
    for i, (k, txt, ok) in enumerate(rows):
        y = 860 + i * 130
        icon = g.checkmark(44) if ok else g.xmark(44)
        els.append(El(icon, 260, y, c.kw(k)))
        els.append(El(g.label_text(txt, 56, fill=BLACK), 600, y, c.kw(k), sfx=False))
    return bg("room"), els


def mediate(c):
    return bg("office"), [
        El(scaled(g.hotline("1567", "ศูนย์ดำรงธรรม 24 ชั่วโมง", col=BLUE), 0.95), 540, 660, c.kw("ศูนย์")),
        El(g.pill("ขอไกล่เกลี่ยหนี้ที่อำเภอ", bg=YELLOW, size=56), 540, 920, c.kw("ไกล่เกลี่ย")),
        El(ch("officer", "smile", "wave", flip=True, scale=0.7), 800, 1180, c.kw("อำเภอ", frac=0.8), sfx=False),
        El(ch("girl", "smile", "phone", scale=0.7), 280, 1180, 0, anim="none", bob=4, sfx=False),
    ]


def hotlines(c):
    return bg("office"), [
        top("โดนขู่ แจ้งได้เลย", col=RED, fg=WHITE, t0=0),
        El(scaled(g.hotline("191", "แจ้งเหตุด่วน ตำรวจ"), 0.85), 540, 560, c.kw("เก้า", frac=0.3)),
        El(scaled(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์", col=BLUE), 0.85), 540, 900, c.kw("สี่", frac=0.6)),
        El(ch("girl", "smile", "phone", scale=0.6), 160, 1230, 0, anim="none", bob=4, sfx=False),
    ]


def question(c):
    def sofa(p):
        p.rrect(8, 8, 892, 200, 40, fill=(110, 150, 200, 255), width=7)
        p.rrect(8, 150, 892, 300, 30, fill=(90, 130, 180, 255), width=7)
        p.rrect(0, 120, 90, 300, 30, fill=(80, 120, 170, 255), width=7)
        p.rrect(810, 120, 900, 300, 30, fill=(80, 120, 170, 255), width=7)
    t_c = c.kw("คอมเมนต์")
    return bg("living"), [
        top("คุณคิดยังไง?", t0=0),
        El(g.pill("เงินต้นจากแอปเถื่อน ควรคืนไหม?", bg=WHITE, size=52), 540, 560, c.kw("เงินต้น")),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1000, 0, anim="none", bob=3, sfx=False),
        El(g.sprite(900, 300, sofa), 540, 1150, 0, anim="none", sfx=False),
        El(g.bubble("คืนแค่เงินต้นพอ", size=44, tail="left"), 300, 720, t_c),
        El(g.bubble("ไปไกล่เกลี่ยดีกว่า", size=44, tail="right"), 770, 720, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    btn = g.follow_btn()
    return bg("street"), [
        top("รู้ทันโจร ทุกเรื่องใกล้ตัว", t0=c.kw("โจร")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(btn, 1.5), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, four_points, s1_civil, s1_threat, s1_except, s2_void, s2_cap, s2_penalty,
                                  s3_principal, s3_math, s3_paid, s4_shame, s4_law, s4_extort, todo_intro,
                                  todo_list, mediate, hotlines, question, follow]}
