"""Scenes for 'มีคนโอนเงินผิดเข้าบัญชี ควรทำยังไง'. One function per segment scene id."""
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


# ---------------------------------------------------------------- scenes
def hook_notify(c):
    ph = g.phone(460, 820, bank_screen("เงินเข้าบัญชี", "+฿50,000", sub="จาก: ไม่รู้จัก"))
    els = [
        top("เงินเข้า! ไม่รู้ใครโอน", t0=0),
        El(ch("girl", "shock", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(ph, 730, 830, 0, anim="none", sfx=False),
        El(g.symbol("!", col=RED, size=140), 980, 470, 0.25),
    ]
    for i, (x, y) in enumerate(((140, 560), (900, 1250), (560, 1220))):
        els.append(El(g.bill(), x, y, c.kw("ห้า") + i * 0.1, bob=12, sfx=(i == 0)))
    return bg("street"), els


def hook_kind(c):
    ph = g.phone(460, 820, bank_screen("โอนคืนให้", "฿50,000", amount_col=BLACK, button="ยืนยันโอนคืน"))
    return bg("room"), [
        top("ใจดีโอนคืนเอง?", t0=0),
        El(ch("girl", "happy", "phone"), 280, 1010, 0, anim="none", bob=5, sfx=False),
        El(ph, 730, 830, 0, sfx=False),
        El(g.heart(), 420, 640, c.kw("ใจ"), bob=10),
        El(g.heart(s=70), 340, 560, c.kw("ใจ") + 0.15, bob=10, sfx=False),
    ]


def hook_suspect(c):
    t = c.kw("ผู้ต้องหา", frac=0.3)
    return bg("dark"), [
        El(ch("girl", "shock", "up"), 540, 1000, 0, anim="none", shake=5, sfx=False),
        El(handcuffs(), 540, 560, t),
        El(g.stamp("ผู้ต้องหา?", size=96), 540, 330, t + 0.1),
        El(g.symbol("!", col=RED, size=150), 200, 800, t + 0.2, sfx=False),
        El(g.symbol("!", col=RED, size=150), 880, 800, t + 0.25, sfx=False),
    ]


def four_steps(c):
    els = [
        El(g.label_text("4 ข้อ ต้องทำ", 130, fill=YELLOW), 540, 500, 0.0),
        El(g.label_text("เมื่อมีเงินโอนผิดเข้ามา", 66, fill=WHITE), 540, 640, 0.15, sfx=False),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    t = c.kw("สี่")
    for i in range(4):
        els.append(El(g.badge(i + 1), 300 + i * 160, 850, t + i * 0.12))
    return bg("class"), els


def s1_dontspend(c):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 60, "ชำระเงิน", 48, fill=BLACK)
        p.text(cx, y0 + 170, "ยอดรวม", 40, fill=GREY, weight="SemiBold")
        p.text(cx, y0 + 260, "฿49,900", 80, fill=BLACK)
        p.rrect(x0 + 40, y1 - 150, x1 - 40, y1 - 60, 40, fill=(255, 120, 40, 255), outline=None)
        p.text(cx, y1 - 104, "สั่งซื้อเลย", 44, fill=WHITE)
    t_no = c.kw("อย่า")
    els = header(1, "อย่าเอาเงินไปใช้")
    els += [
        El(g.phone(400, 640, screen), 700, 740, 0.0, sfx=False),
        El(cart(), 260, 700, 0.1, sfx=False),
        El(g.xmark(100), 700, 720, t_no + 0.3),
        El(g.pill("ลาภมิควรได้", bg=WHITE, size=60), 600, 1130, c.kw("ลาภ")),
        El(g.pill("ต้องคืนเจ้าของ", bg=GREEN, fg=WHITE, size=56), 600, 1245, c.kw("คืน")),
        El(ch("girl", "worry", "think", scale=0.62), 170, 1190, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("street"), els


def s1_law(c):
    return bg("class"), [
        top("ใช้เงินโดยรู้ว่าไม่ใช่ของเรา", t0=0),
        El(g.label_text("ยักยอก", 150, fill=YELLOW), 540, 540, c.kw("ยักยอก")),
        El(g.label_text("ป.อ. มาตรา 352", 60, fill=WHITE), 540, 690, c.kw("ยักยอก") + 0.3, sfx=False),
        El(g.label_text("จำคุกสูงสุด 1 ปีครึ่ง", 72, fill=(255, 170, 170, 255)), 540, 850, c.kw("จำคุก")),
        El(g.label_text("กรณีได้ทรัพย์มาเพราะส่งมอบโดยสำคัญผิด", 32, fill=(220, 230, 225, 255), weight="Medium"), 540, 950, c.kw("จำคุก") + 0.3, sfx=False),
        El(g.gavel(), 830, 1230, c.kw("ผิด")),
        El(ch("girl", "worry", "down", scale=0.75), 190, 1260, 0, anim="none", bob=4, sfx=False),
    ]


def s2_donttransfer(c):
    t_other = c.kw("อื่น")
    els = header(2, "อย่าโอนคืนเอง")
    els += [
        El(account_card("บัญชีที่โอนมา", "xxx-x-x1234"), 540, 560, 0.1, sfx=False),
        El(arrow(220, col=RED), 540, 790, t_other),
        El(account_card("บัญชีอื่นที่เขาให้โอน", "xxx-x-x9876", col=(255, 235, 235, 255)), 540, 1010, t_other + 0.15),
        El(g.symbol("?", col=RED, size=130), 900, 1010, c.kw("ใช่", frac=0.8)),
        El(g.xmark(80), 180, 1010, c.kw("มา", n=0, after=t_other, frac=0.9)),
        El(ch("boy", "worry", "down", scale=0.65), 150, 1290, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def s2_flow(c):
    t_pass = c.kw("ผ่าน")
    return bg("dark"), [
        top("เงินนี้อาจมาจากเหยื่อ", col=RED, fg=WHITE, t0=0),
        El(ch("grandma", "worry", "down", scale=0.6), 190, 760, c.kw("เหยื่อ"), sfx=False),
        El(g.pill("เหยื่อถูกหลอก", bg=WHITE, size=50), 540, 520, c.kw("เหยื่อ")),
        El(arrow(160), 540, 660, c.kw("เหยื่อ") + 0.3, sfx=False),
        El(g.pill("บัญชีเรา", bg=YELLOW, size=60), 540, 800, c.kw("โอน")),
        El(arrow(160), 540, 940, c.kw("ต่อ"), sfx=False),
        El(g.pill("แก๊งมิจฉาชีพ", bg=RED, fg=WHITE, size=56), 540, 1080, c.kw("ต่อ") + 0.2),
        El(g.bill(), 820, 800, c.kw("โอน"), bob=14, sfx=False),
        El(g.stamp("ทางผ่านเงิน", size=60), 780, 640, t_pass),
    ]


def s2_frozen(c):
    return bg("office"), [
        top("บัญชีม้า", col=RED, fg=WHITE, t0=c.kw("ม้า", frac=0.1)),
        El(bankbook_locked(), 560, 780, 0.05),
        El(g.stamp("อายัด", size=110), 560, 1130, c.kw("อายัด")),
        El(ch("girl", "shock", "down", scale=0.7), 160, 1270, 0, anim="none", shake=3, sfx=False),
    ]


def s3_loan(c):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 40, "แชต: ไม่รู้จัก", 40, fill=GREY, weight="SemiBold")
    els = header(3, "ระวังมุกเงินกู้")
    els += [
        El(g.phone(560, 900, screen), 600, 860, 0.0, sfx=False),
        El(g.bubble("เงินที่เข้าไป\nคือเงินกู้นะ", size=46, bg=(235, 236, 240, 255), tail="left"), 560, 640, c.kw("อ้าง")),
        El(g.bubble("คืนต้น + ดอก\nวันละ 10%!", size=46, bg=(255, 230, 230, 255), fg=RED, tail="right"), 640, 900, c.kw("ดอก"), shake=3),
        El(g.label_text("ตัวอย่างข้อความ", 30, fill=GREY, weight="Medium"), 600, 1240, c.kw("ดอก"), sfx=False),
        El(g.bill(), 220, 560, c.kw("โอน"), bob=12),
        El(ch("girl", "worry", "phone", scale=0.65), 160, 1220, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("room"), els


def s3_nointerest(c):
    return bg("room"), [
        El(g.stamp("ไม่ได้กู้!", size=110, angle=-8), 540, 420, 0.05),
        El(g.label_text("ดอกเบี้ย", 110, fill=BLACK), 470, 680, c.kw("ดอก", frac=0.6)),
        El(g.xmark(90), 820, 680, c.kw("ดอก", frac=0.6) + 0.2),
        El(g.pill("ไม่มีสัญญากู้ = ไม่ต้องจ่ายดอก", bg=GREEN, fg=WHITE, size=46), 540, 860, c.kw("จ่าย")),
        El(ch("girl", "angry", "hip"), 540, 1180, 0, anim="none", bob=3, sfx=False),
    ]


def s4_bank(c):
    els = header(4, "แจ้งธนาคารของเรา")
    els += [
        El(bank_building(), 540, 620, 0.1, sfx=False),
        El(ch("officer", "smile", "wave", flip=True, scale=0.75), 780, 1150, 0.2, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.75), 290, 1150, 0, anim="none", bob=4, sfx=False),
        El(g.bubble("มีเงินเข้าผิดค่ะ", size=46, tail="left"), 420, 880, c.kw("แจ้ง")),
        El(g.pill("ทันที!", bg=RED, fg=WHITE, size=54), 860, 880, c.kw("ทันที")),
    ]
    return bg("office"), els


def s4_return(c):
    nodes = [("บัญชีเรา", YELLOW, BLACK, c.kw("ธนาคาร")), ("ธนาคารของเรา", WHITE, BLACK, c.kw("ประสาน")),
             ("ธนาคารคนโอน", WHITE, BLACK, c.kw("โอน")), ("คนโอน ได้เงินคืน", GREEN, WHITE, c.kw("คืน"))]
    els = [top("คืนกลับทางเดิม", col=GREEN, fg=WHITE, t0=c.kw("ทาง", frac=0.8))]
    for i, (txt, bgc, fg, t) in enumerate(nodes):
        y = 470 + i * 230
        els.append(El(g.pill(txt, bg=bgc, fg=fg, size=56), 540, y, t))
        if i < 3:
            els.append(El(arrow(120, col=GREEN), 540, y + 115, nodes[i + 1][3] - 0.1, sfx=False))
    els += [
        El(g.checkmark(60), 860, 470 + 3 * 230, c.kw("เดิม", frac=0.9)),
        El(ch("girl", "happy", "down", scale=0.6), 150, 1300, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def evidence(c):
    def folder(p):
        p.rrect(8, 40, 200, 110, 18, fill=(240, 190, 80, 255), width=6)
        p.rrect(8, 80, 592, 432, 24, fill=(250, 205, 95, 255), width=7)
        p.text(300, 260, "หลักฐาน", 70, fill=(130, 90, 30, 255))
    els = [top("เก็บหลักฐานไว้ให้ครบ", t0=0), El(g.sprite(600, 440, folder), 540, 640, 0.0, sfx=False)]
    for i, (k, txt) in enumerate((("สลิป", "สลิปเงินเข้า"), ("แคป", "แคปหน้าจอ"), ("เลขที่", "เลขที่แจ้งเรื่อง"))):
        y = 940 + i * 115
        els.append(El(g.checkmark(40), 330, y, c.kw(k)))
        els.append(El(g.label_text(txt, 56, fill=BLACK), 600, y, c.kw(k), sfx=False))
    els.append(El(ch("boy", "smile", "point", scale=0.65), 150, 1290, 0, anim="none", bob=4, sfx=False))
    return bg("room"), els


def pressure(c):
    t_no = c.kw("อย่า")
    return bg("dark"), [
        top("โทรเร่ง / ขู่ / ส่งลิงก์", col=RED, fg=WHITE, t0=0),
        El(g.phone(560, 900, sms(["ด่วน! คืนเงินที่โอนผิด", "ภายในวันนี้ กดที่นี่"], "bit.ly/xxxx")), 600, 860, c.kw("ลิงก์", frac=0.3)),
        El(g.bubble("ไม่คืน แจ้งความนะ!", size=48, bg=(255, 230, 230, 255), fg=RED, tail="left"), 560, 520, c.kw("ขู่"), t_no, shake=5),
        El(g.xmark(120), 600, 820, t_no),
        El(g.pill("อย่ากดลิงก์!", bg=YELLOW, size=60), 600, 1170, t_no + 0.15, sfx=False),
        El(ch("boy", "shock", "phone", scale=0.65), 150, 1270, 0, anim="none", shake=3, sfx=False),
    ]


def hotline(c):
    return bg("office"), [
        top("แจ้งได้ทันที", t0=0),
        El(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์"), 540, 680, c.kw("หนึ่ง", frac=0.4)),
        El(ch("girl", "smile", "phone", scale=0.8), 280, 1210, 0, anim="none", bob=4, sfx=False),
        El(g.checkmark(55), 760, 1000, c.kw("เลย")),
    ]


def question(c):
    def sofa(p):
        p.rrect(8, 8, 892, 200, 40, fill=(110, 150, 200, 255), width=7)
        p.rrect(8, 150, 892, 300, 30, fill=(90, 130, 180, 255), width=7)
        p.rrect(0, 120, 90, 300, 30, fill=(80, 120, 170, 255), width=7)
        p.rrect(810, 120, 900, 300, 30, fill=(80, 120, 170, 255), width=7)

    def share(p):
        p.circle(100, 100, 92, fill=GREEN, width=7)
        for a, b in (((70, 100), (130, 65)), ((70, 100), (130, 135))):
            p.line([a, b], fill=WHITE, width=10)
        for x, y in ((70, 100), (130, 65), (130, 135)):
            p.circle(x, y, 16, fill=WHITE, outline=None)
    t_q = c.kw("เคย")
    return bg("living"), [
        top("ส่งให้คนในบ้านดู", t0=0, t1=t_q),
        top("คุณเคยเจอไหม?", t0=t_q),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.62), 780, 1000, 0, anim="none", bob=3, sfx=False),
        El(g.sprite(900, 300, sofa), 540, 1150, 0, anim="none", sfx=False),
        El(g.sprite(200, 200, share), 540, 560, c.kw("ส่ง"), t_q),
        El(g.bubble("เคย! คืนผ่านธนาคาร", size=46, tail="left"), 560, 600, c.kw("คอมเมนต์")),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("street"), [
        top("รู้ทันโจร ทุกเรื่องใกล้ตัว", t0=c.kw("โจร")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(g.follow_btn().resize((int(g.follow_btn().width * 1.5), int(g.follow_btn().height * 1.5)), Image.LANCZOS), 540, 560, t_f, bob=6),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook_notify, hook_kind, hook_suspect, four_steps, s1_dontspend, s1_law,
                                  s2_donttransfer, s2_flow, s2_frozen, s3_loan, s3_nointerest, s4_bank,
                                  s4_return, evidence, pressure, hotline, question, follow]}
