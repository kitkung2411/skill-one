"""Scene definitions: one function per segment 'scene' id. Each returns (background, [elements])."""
from dataclasses import dataclass
from functools import lru_cache

from PIL import Image

import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE


@dataclass
class El:
    img: Image.Image
    x: float
    y: float
    t0: float = 0.0
    t1: float = None
    anim: str = "pop"   # pop | none | wipe | grow | fade
    bob: float = 0.0
    shake: float = 0.0
    spin: float = 0.0
    sfx: bool = True


class Ctx:
    def __init__(self, words, dur):
        self.words, self.dur = words, dur

    def kw(self, sub, n=0, frac=0.5, after=0.0):
        hits = [w["t"] for w in self.words if sub in w["w"] and w["t"] >= after]
        if len(hits) > n:
            return hits[n]
        return self.dur * frac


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


def top(text, col=YELLOW, fg=BLACK, t0=0.0, t1=None, x=540, y=300):
    return El(g.pill(text, bg=col, fg=fg), x, y, t0, t1, sfx=t0 > 0)


def sign_header(n, text, col=YELLOW):
    b = g.badge(n)
    p = g.pill(text, bg=col)
    total = b.width + 16 + p.width
    x0 = 540 - total / 2
    return [El(b, x0 + b.width / 2, 300, 0.0, sfx=False), El(p, x0 + b.width + 16 + p.width / 2, 300, 0.12, sfx=False)]


# ---------------------------------------------------------------- scenes
def hook_phone(c):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(x0 + 20, y0 + 10, x1 - 20, y0 + 120, 24, fill=GREEN, outline=None)
        p.text(cx, y0 + 66, "อนุมัติแล้ว!", 52, fill=WHITE)
        p.text(cx, y0 + 210, "ยอดอนุมัติ", 40, fill=(110, 110, 120, 255), weight="Medium")
        p.text(cx, y0 + 300, "฿30,000", 92, fill=BLACK)
        p.rrect(x0 + 40, y1 - 150, x1 - 40, y1 - 60, 40, fill=BLUE, outline=None)
        p.text(cx, y1 - 104, "รับเงินเลย", 44, fill=WHITE)
    ph = g.phone(440, 820, screen)

    def strike(p):
        p.line([(10, 40), (330, 20)], fill=RED, width=14)
    t_got = c.kw("ได้")
    return bg("street"), [
        top("กู้ 30,000 ได้จริงเท่าไหร่?"),
        El(ch("girl", "happy", "phone"), 280, 1010, 0, t_got, anim="none", bob=6, sfx=False),
        El(ch("girl", "shock", "phone"), 280, 1010, t_got, anim="none", bob=4, sfx=False),
        El(ph, 730, 830, 0.0, sfx=False),
        El(g.sprite(340, 60, strike), 730, 800, t_got, anim="wipe"),
        El(g.pill("ได้จริง ฿18,000", bg=RED, fg=WHITE, size=56), 730, 1000, c.kw("แปด")),
    ]


def hook_calendar(c):
    def cal(p):
        p.rrect(8, 8, 792, 572, 30, fill=WHITE, width=7)
        p.rrect(8, 8, 792, 130, 30, fill=RED, width=7)
        p.rect(14, 100, 786, 130, fill=RED, outline=None)
        p.text(400, 72, "ต้องคืนครบ ภายใน 6 วัน", 54, fill=WHITE)
    els = [El(g.sprite(800, 580, cal), 540, 720, 0.0, sfx=False)]
    t_six = c.kw("หก")
    for i in range(6):
        def day(p, i=i):
            p.rrect(6, 6, 214, 174, 18, fill=(255, 240, 240, 255), width=5)
            p.text(110, 50, f"วันที่ {i + 1}", 34, fill=(120, 120, 130, 255), weight="SemiBold")
            p.text(110, 118, "฿5,000", 50, fill=RED)
        x = 540 - 250 + (i % 3) * 250
        y = 610 + (i // 3) * 200 + 40
        els.append(El(g.sprite(220, 180, day), x, y, t_six + i * 0.12, sfx=(i % 2 == 0)))
    t_illegal = c.kw("เถื่อน")
    t_how = c.kw("วิธี")
    els += [
        top("กู้ 30,000 คืน 30,000 แต่ได้แค่ 18,000", t0=0, t1=c.kw("นี่")),
        top("แอปกู้เงินเถื่อน", col=RED, fg=WHITE, t0=c.kw("นี่")),
        El(ch("girl", "worry", "down", scale=0.85), 230, 1170, 0, anim="none", bob=4, sfx=False),
        El(g.drop(), 330, 975, c.kw("คืน")),
        El(g.stamp("เถื่อน!", size=80), 760, 1130, t_illegal),
        El(g.magnifier(), 760, 1130, t_how),
    ]
    els[-2].t1 = t_how
    return bg("room"), els


def five_signs(c):
    els = [
        El(g.label_text("5 สัญญาณ", 130, fill=YELLOW), 540, 500, 0.0),
        El(g.label_text("แอปกู้เงินเถื่อน", 80, fill=WHITE), 540, 640, 0.15, sfx=False),
        El(ch("boy", "smile", "point", scale=0.8), 830, 1240, 0, anim="none", bob=5, sfx=False),
    ]
    for i in range(5):
        els.append(El(g.badge(i + 1), 220 + i * 160, 850, 0.35 + i * 0.12))
    return bg("class"), els


def sign1_ad(c):
    def board(p):
        p.rect(130, 560, 160, 700, fill=(120, 120, 130, 255), width=5)
        p.rect(640, 560, 670, 700, fill=(120, 120, 130, 255), width=5)
        p.rrect(8, 8, 792, 570, 24, fill=WHITE, width=8)
        p.rrect(8, 8, 792, 130, 24, fill=(255, 120, 40, 255), width=8)
        p.rect(14, 100, 786, 130, fill=(255, 120, 40, 255), outline=None)
        p.text(400, 72, "เงินด่วน ทันใจ!", 62, fill=WHITE)
    els = sign_header(1, "โฆษณาง่ายเกินจริง")
    els += [
        El(g.sprite(800, 700, board), 540, 860, 0.0, sfx=False),
        El(g.label_text("อนุมัติ 100%", 76, fill=GREEN), 540, 690, c.kw("อนุมัติ")),
        El(g.label_text("ติดแบล็กลิสต์ก็กู้ได้", 62, fill=BLACK), 540, 810, c.kw("แบล็ก")),
        El(g.label_text("ไม่ต้องใช้สลิปเงินเดือน", 58, fill=BLACK), 540, 920, c.kw("ถาม")),
        El(g.stamp("น่าสงสัย", size=70), 760, 1080, c.kw("สัก")),
        El(ch("girl", "worry", "think", scale=0.8), 200, 1250, 0, anim="none", bob=4, sfx=False),
        El(g.symbol("?"), 330, 1150, c.kw("ง่าย")),
    ]
    return bg("street"), els


def sign2_permission(c):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.rrect(cx - 70, y0 + 20, cx + 70, y0 + 160, 30, fill=(255, 120, 40, 255), width=5)
        p.text(cx, y0 + 92, "฿", 90, fill=WHITE)
        p.text(cx, y0 + 215, "แอปนี้ขอเข้าถึง", 48, fill=BLACK)
    els = sign_header(2, "ขอข้อมูลเกินจำเป็น")
    els.append(El(g.phone(540, 940, screen), 540, 860, 0.0, sfx=False))
    items = [("รายชื่อ", "รายชื่อผู้ติดต่อ"), ("รูปภาพ", "รูปภาพในเครื่อง"), ("ตำแหน่ง", "ตำแหน่งที่ตั้ง")]
    for i, (k, text) in enumerate(items):
        def row(p, text=text, i=i):
            p.rrect(6, 6, 434, 96, 20, fill=(245, 245, 250, 255), width=4)
            p.circle(58, 51, 28, fill=[(255, 170, 60, 255), (100, 170, 255, 255), (240, 90, 90, 255)][i], width=4)
            p.text(250, 52, text, 40, fill=BLACK, weight="SemiBold")
        els.append(El(g.sprite(440, 102, row), 540, 775 + i * 115, c.kw(k)))
    t_close = c.kw("ปิด")

    def buttons(p):
        p.rrect(6, 6, 214, 96, 30, fill=GREEN, width=4)
        p.text(110, 52, "อนุญาต", 40, fill=WHITE)
        p.rrect(234, 6, 434, 96, 30, fill=RED, width=4)
        p.text(334, 52, "ไม่อนุญาต", 38, fill=WHITE)
    els += [
        El(g.sprite(440, 102, buttons), 540, 1180, c.kw("เพื่อน")),
        El(g.xmark(90), 540, 890, t_close),
        El(g.trash(), 880, 1180, c.kw("ลบ")),
        El(ch("boy", "shock", "down", scale=0.72), 150, 1250, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def sign3_fee(c):
    t_pol = c.kw("ตำรวจ")

    def paper(p):
        p.rrect(8, 8, 632, 712, 20, fill=WHITE, width=7)
        p.text(320, 80, "ใบแจ้งค่าใช้จ่าย", 54, fill=BLACK)
        p.line([(50, 140), (590, 140)], fill=(200, 200, 210, 255), width=4)
        p.text(320, 640, "โอนก่อน จึงจะได้รับเงินกู้", 36, fill=(120, 120, 130, 255), weight="Medium")
    els = sign_header(3, "ให้โอนเงินก่อน")
    els.append(El(g.sprite(640, 720, paper), 560, 800, 0.0, t_pol, sfx=False))
    for i, (k, text) in enumerate([("ประกัน", "ค่าประกันเงินกู้   ฿1,500"), ("มัดจำ", "ค่ามัดจำ   ฿1,000"), ("ดำเนินการ", "ค่าดำเนินการ   ฿800")]):
        els.append(El(g.label_text(text, 46, fill=BLACK), 560, 640 + i * 110, c.kw(k), t_pol))
    els += [
        El(g.stamp("โอนก่อน!", size=72), 720, 1040, c.kw("โอน"), t_pol),
        El(ch("girl", "worry", "down", scale=0.8), 190, 1250, 0, anim="none", bob=4, sfx=False),
        El(ch("police", "angry", "hip"), 720, 1050, t_pol, anim="pop", shake=6),
        El(g.bubble("ผู้ให้บริการที่ได้รับอนุญาต\nไม่เรียกเงินก่อนปล่อยกู้", size=44, tail="right"), 540, 600, c.kw("ย้ำ")),
    ]
    return bg("room"), els


def sign4_daily(c):
    def screen(p, x0, y0, x1, y1):
        cx = (x0 + x1) / 2
        p.text(cx, y0 + 70, "ยอดผ่อนของคุณ", 46, fill=(110, 110, 120, 255), weight="SemiBold")
        p.text(cx, y0 + 190, "วันละ", 60, fill=BLACK)
        p.text(cx, y0 + 310, "฿5,000", 110, fill=RED)
        p.rrect(x0 + 40, y0 + 440, x1 - 40, y0 + 540, 40, fill=GREEN, outline=None)
        p.text(cx, y0 + 490, "จ่ายเลย", 46, fill=WHITE)
    els = sign_header(4, "บอกแต่ยอดรายวัน")
    t_int = c.kw("ดอกเบี้ย")
    els += [
        El(g.phone(520, 900, screen), 540, 850, 0.0, sfx=False),
        El(g.label_text("ดอกเบี้ยต่อปี: ไม่ระบุ", 40, fill=(140, 140, 150, 255), weight="SemiBold"), 540, 1110, t_int - 0.3),
        El(g.magnifier(), 900, 1200, t_int),
        El(g.symbol("?", col=RED), 330, 560, c.kw("ปี")),
        El(ch("boy", "worry", "think", scale=0.72), 150, 1260, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def math_board(c):
    t70 = c.kw("เจ็ด")
    els = [
        top("ลองคิดดู", t0=0),
        El(g.label_text("กู้          30,000", 64), 540, 450, c.kw("กู้")),
        El(g.label_text("ได้จริง     18,000", 64), 540, 555, c.kw("ได้")),
        El(g.label_text("เสียเพิ่ม 12,000 ใน 6 วัน", 60, fill=(255, 170, 170, 255)), 540, 660, c.kw("เพิ่ม")),
        El(g.label_text("12,000 ÷ 18,000", 64), 540, 770, c.kw("เท่า")),
        El(g.label_text("= 67%", 130, fill=YELLOW), 540, 905, t70),
        El(g.label_text("ตัวอย่างจาก Thai PBS Verify", 28, fill=(220, 230, 225, 255), weight="Medium"), 780, 1030, 0, sfx=False),
        El(ch("girl", "smile", "point", flip=True, scale=0.75), 170, 1260, 0, t70, anim="none", bob=4, sfx=False),
        El(ch("girl", "shock", "up", scale=0.75), 170, 1260, t70, anim="none", shake=4, sfx=False),
    ]
    return bg("class"), els


def cap_chart(c):
    def axis(p):
        p.line([(60, 20), (60, 560), (840, 560)], fill=WHITE, width=6)
    def bar(h, col):
        def d(p):
            p.rrect(6, 6, 214, h - 6, 16, fill=col, width=6)
        return g.sprite(220, h, d)
    t15 = c.kw("สิบ")
    els = [
        top("ไม่มีใบอนุญาต: เพดาน 15% ต่อปี", t0=0),
        El(g.sprite(900, 600, axis), 540, 690, 0, sfx=False),
        El(bar(500, RED), 380, 950 - 250, 0.05, anim="grow"),
        El(g.label_text("67%", 70, fill=WHITE), 380, 400, 0.4),
        El(g.label_text("แอปเถื่อน ใน 6 วัน", 36, fill=WHITE, weight="SemiBold"), 380, 1000, 0.4, sfx=False),
        El(bar(112, GREEN), 700, 950 - 56, t15, anim="grow"),
        El(g.label_text("15%", 70, fill=WHITE), 700, 790, t15 + 0.3),
        El(g.label_text("เพดาน ทั้งปี", 36, fill=WHITE, weight="SemiBold"), 700, 1000, t15 + 0.3, sfx=False),
        El(g.gavel(), 860, 1240, c.kw("กฎหมาย")),
    ]
    return bg("class"), els


def sign5_search(c):
    t_web = c.kw("ก่อน")

    def info(p):
        p.rrect(8, 8, 792, 392, 30, fill=WHITE, width=7)
        p.text(400, 70, "ข้อมูลผู้ให้บริการ", 50, fill=BLACK)
        p.text(400, 190, "บริษัท:   ไม่ระบุ", 48, fill=(140, 140, 150, 255), weight="SemiBold")
        p.text(400, 300, "ใบอนุญาต:   ไม่ระบุ", 48, fill=(140, 140, 150, 255), weight="SemiBold")

    def browser(p):
        p.rrect(8, 8, 872, 512, 30, fill=WHITE, width=7)
        p.rrect(8, 8, 872, 110, 30, fill=(70, 90, 140, 255), width=7)
        p.rect(14, 80, 866, 110, fill=(70, 90, 140, 255), outline=None)
        p.text(440, 62, "เว็บไซต์แบงก์ชาติ: ตรวจสอบรายชื่อผู้ได้รับอนุญาต", 34, fill=WHITE, weight="SemiBold")
        p.rrect(50, 170, 830, 270, 50, fill=(245, 245, 250, 255), width=5)
        p.circle(100, 220, 22, width=5)
        p.line([(116, 236), (132, 252)], width=6)

    def result(p):
        p.rrect(8, 8, 772, 152, 26, fill=(255, 235, 235, 255), outline=RED, width=7)
        p.text(430, 82, "ไม่พบข้อมูล", 64, fill=RED)
    t_search = c.kw("ค้น")
    t_none = c.kw("เจอ")
    els = sign_header(5, "ไม่มีชื่อ ไม่มีใบอนุญาต")
    els += [
        El(g.sprite(800, 400, info), 540, 720, 0.0, t_web, sfx=False),
        El(g.symbol("?", col=RED), 870, 560, c.kw("ใบ"), t_web),
        El(g.sprite(880, 520, browser), 540, 760, t_web),
        El(g.label_text("ชื่อบริษัทในแอป", 46, fill=BLACK, weight="SemiBold"), 580, 727, t_search, anim="wipe"),
        El(g.sprite(780, 160, result), 540, 880, t_none),
        El(g.xmark(56), 230, 880, t_none, sfx=False),
        El(g.pill("ไม่เจอชื่อ = อย่ากู้", bg=RED, fg=WHITE, size=56), 600, 1130, c.kw("อย่า")),
        El(ch("boy", "worry", "think", scale=0.7), 140, 1270, 0, anim="none", bob=4, sfx=False),
    ]
    return bg("office"), els


def loop_debt(c):
    def ring(p):
        p.arc(40, 40, 560, 560, 200, 340, fill=YELLOW, width=26)
        p.arc(40, 40, 560, 560, 20, 160, fill=YELLOW, width=26)
        p.poly([(548, 360), (590, 290), (500, 300)], fill=YELLOW, outline=None)
        p.poly([(52, 240), (10, 310), (100, 300)], fill=YELLOW, outline=None)
    t_no = c.kw("อย่า")
    return bg("dark"), [
        top("อย่ากู้ที่ใหม่มาโปะที่เก่า", col=RED, fg=WHITE, t0=t_no),
        El(g.sprite(600, 600, ring), 540, 800, 0.0, anim="pop", spin=-40),
        El(g.pill("กู้ที่ใหม่", bg=WHITE, size=54), 540, 520, c.kw("กู้")),
        El(g.pill("โปะหนี้เก่า", bg=WHITE, size=54), 540, 1080, c.kw("โปะ")),
        El(g.bill(), 540, 800, c.kw("ใหม่"), bob=14),
        El(g.xmark(130), 540, 800, t_no),
        El(ch("girl", "worry", "down", scale=0.7), 160, 1270, 0, anim="none", bob=4, sfx=False),
    ]


def evidence(c):
    def folder(p):
        p.rrect(8, 40, 200, 110, 18, fill=(240, 190, 80, 255), width=6)
        p.rrect(8, 80, 592, 432, 24, fill=(250, 205, 95, 255), width=7)
        p.text(300, 260, "หลักฐาน", 70, fill=(130, 90, 30, 255))

    def doc(title, kind):
        def d(p):
            p.rrect(8, 8, 252, 312, 18, fill=WHITE, width=6)
            if kind == "chat":
                p.rrect(30, 60, 180, 110, 20, fill=(200, 230, 255, 255), width=3)
                p.rrect(80, 130, 230, 180, 20, fill=(210, 245, 210, 255), width=3)
                p.rrect(30, 200, 170, 250, 20, fill=(200, 230, 255, 255), width=3)
            else:
                p.text(130, 70, "โอนสำเร็จ", 32, fill=GREEN)
                for y in (130, 175, 220):
                    p.line([(40, y), (220, y)], fill=(200, 200, 210, 255), width=8)
            p.text(130, 285, title, 30, fill=BLACK)
        return g.sprite(260, 320, d)

    def idcard(p):
        p.rrect(8, 8, 432, 272, 24, fill=(220, 235, 250, 255), width=7)
        p.rrect(30, 60, 150, 210, 12, fill=(200, 210, 225, 255), width=4)
        p.circle(90, 115, 30, fill=SKIN_ID, width=4)
        for y in (80, 130, 180):
            p.line([(180, y), (400, y)], fill=(160, 170, 190, 255), width=10)
    t_no = c.kw("อย่า")
    return bg("room"), [
        top("เก็บหลักฐานไว้ให้ครบ", t0=0, t1=t_no),
        top("อย่าส่งรูปบัตรเพิ่ม", col=RED, fg=WHITE, t0=t_no),
        El(doc("แชต", "chat"), 400, 600, c.kw("แชต")),
        El(doc("สลิป", "slip"), 680, 600, c.kw("สลิป")),
        El(g.sprite(600, 440, folder), 540, 820, 0.0, sfx=False),
        El(g.checkmark(), 520, 470, c.kw("แชต") + 0.3),
        El(g.checkmark(), 800, 470, c.kw("สลิป") + 0.3),
        El(g.sprite(440, 280, idcard), 600, 1170, t_no),
        El(g.xmark(60), 820, 1100, c.kw("บัตร")),
        El(ch("girl", "smile", "point", scale=0.72), 150, 1270, 0, anim="none", bob=4, sfx=False),
    ]


SKIN_ID = (255, 232, 214, 255)


def hotline_1441(c):
    t_num = c.kw("หนึ่ง")
    t_law = c.kw("เพราะ")
    return bg("office"), [
        top("โดนขู่ / โดนประจาน", col=RED, fg=WHITE, t0=0),
        El(g.bubble("จ่ายมา! ไม่งั้นประจาน", size=50, bg=(255, 230, 230, 255), fg=RED, tail="left"), 600, 520, c.kw("ขู่"), t_num, shake=5),
        El(g.hotline("1441", "สายด่วน AOC แจ้งภัยออนไลน์"), 560, 640, t_num),
        El(g.pill("หรือ แจ้งความ", bg=WHITE, size=50), 560, 880, c.kw("ความ")),
        El(g.pill("ประจานหนี้ = ผิดกฎหมายทวงหนี้", bg=YELLOW, size=46), 560, 1010, t_law),
        El(g.label_text("ข้อมูล: Thai PBS, ไทยรัฐ", 28, fill=(90, 100, 110, 255), weight="Medium"), 860, 1110, 0, sfx=False),
        El(ch("boy", "worry", "phone", scale=0.8), 190, 1250, 0, anim="none", bob=4, sfx=False),
    ]


def hotline_1213(c):
    def desk(p):
        p.rrect(8, 8, 512, 80, 12, fill=(160, 110, 70, 255), width=6)
        p.rect(40, 80, 480, 300, fill=(140, 95, 60, 255), width=6)
    return bg("office"), [
        top("ปรึกษาเรื่องหนี้", t0=0),
        El(g.hotline("1213", "แบงก์ชาติ ปรึกษาเรื่องหนี้", col=BLUE), 540, 620, c.kw("หนึ่ง")),
        El(ch("officer", "smile", "wave", flip=True, scale=0.8), 760, 1050, 0, anim="none", bob=3, sfx=False),
        El(g.sprite(520, 310, desk), 760, 1220, 0, anim="none", sfx=False),
        El(ch("girl", "smile", "phone", scale=0.8), 260, 1200, 0, anim="none", bob=4, sfx=False),
        El(g.bubble("...", size=60, tail="left"), 340, 860, c.kw("ปรึกษา")),
    ]


def family_share(c):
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
    return bg("living"), [
        top("ส่งให้คนในบ้านดู", t0=0),
        El(ch("grandma", "smile", "down", scale=0.62), 300, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.62), 540, 1000, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "worry", "down", scale=0.62), 780, 1000, 0, anim="none", bob=3, sfx=False),
        El(g.sprite(900, 300, sofa), 540, 1150, 0, anim="none", sfx=False),
        El(g.sprite(200, 200, share), 540, 560, c.kw("ส่ง")),
        El(g.heart(), 400, 640, c.kw("กล้า"), bob=10),
        El(g.heart(), 690, 610, c.kw("บอก"), bob=10),
    ]


def outro(c):
    t_c = c.kw("คอมเมนต์")
    els = [
        top("คุณเคยเจอข้อไหน?", t0=0),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(g.bubble("...", size=70, tail="left"), 330, 560, t_c),
        El(g.follow_btn(), 640, 690, t_c + 0.5),
    ]
    t5 = c.kw("ห้า")
    for i in range(5):
        els.append(El(g.badge(i + 1), 220 + i * 160, 420, t5 + i * 0.08, t_c, sfx=(i == 0)))
    return bg("street"), els


SCENES = {f.__name__: f for f in [hook_phone, hook_calendar, five_signs, sign1_ad, sign2_permission, sign3_fee,
                                  sign4_daily, math_board, cap_chart, sign5_search, loop_debt, evidence,
                                  hotline_1441, hotline_1213, family_share, outro]}
