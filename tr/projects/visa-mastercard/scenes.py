"""Scenes for Visa vs Mastercard (road analogy, punchier edit)."""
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


def bg_room_g2():  # garage-style room: light grey wall, tool pegboard, tyre stack
    im = base_room((232, 234, 236), (186, 140, 98))

    def draw(p):
        p.rect(640, 330, 1000, 560, fill=(210, 180, 140, 255), width=6)
        for r in range(4):
            for k in range(7):
                p.circle(670 + k * 50, 360 + r * 55, 5, fill=(150, 120, 90, 255), outline=None)
        p.line([(700, 400), (700, 500)], fill=RED, width=10)
        p.rect(780, 420, 840, 450, fill=BLUE, width=4)
        p.line([(900, 380), (950, 520)], fill=(120, 120, 130, 255), width=10)
        p.rrect(60, 380, 300, 470, 14, fill=RED, width=6)
        p.rect(140, 350, 220, 384, fill=None, width=6)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_room_m():  # mint office corner: tall window blinds, standing fan
    im = base_room((222, 240, 230), (196, 148, 104))

    def draw(p):
        p.rect(440, 150, 640, 250, fill=(210, 232, 250, 255), width=6)
        for y in range(170, 250, 26):
            p.line([(444, y), (636, y)], fill=(240, 240, 240, 255), width=8)
        p.line([(960, 860), (960, FLOOR_Y)], width=8)
        p.ellipse(920, FLOOR_Y - 12, 1000, FLOOR_Y + 8, fill=BLACK, outline=None)
        p.circle(960, 800, 70, fill=(200, 230, 240, 255), width=6)
        p.circle(960, 800, 14, fill=BLUE, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_c():  # coral living room: bookcase low, armchair left, round mirror
    im = base_room((250, 230, 224), (204, 156, 110))

    def draw(p):
        p.rrect(40, 990, 300, FLOOR_Y, 26, fill=(240, 190, 80, 255), width=6)
        p.rrect(40, 930, 300, 1020, 24, fill=(250, 205, 100, 255), width=6)
        p.circle(540, 470, 90, fill=(220, 235, 245, 255), width=7)
        p.rect(800, 1040, 1060, FLOOR_Y, fill=WOOD, width=6)
        for i, col in enumerate(((220, 90, 90, 255), (90, 140, 210, 255), (110, 180, 120, 255), (240, 190, 80, 255))):
            p.rect(820 + i * 56, 960, 864 + i * 56, 1040, fill=col, width=4)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_class_e():  # same chalkboard; speedometer gauge on the right, small clock left
    im = base_room((240, 234, 222), (190, 142, 98))

    def draw(p):
        p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
        p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
        p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
        p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
        p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)
        p.pieslice(850, 200, 1000, 350, 180, 360, fill=WHITE, width=6)
        p.line([(925, 275), (975, 235)], fill=RED, width=6)
        p.circle(170, 260, 50, fill=WHITE, width=6)
        p.line([(170, 260), (170, 228)], width=5)
        p.line([(170, 260), (194, 272)], width=5)
    im.alpha_composite(g.canvas(draw))
    return im


BGS = {"street": g.bg_street, "dark": g.bg_dark, "class": bg_class_e, "garage": bg_room_g2,
       "room_m": bg_room_m, "living_c": bg_living_c}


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


# ---------------------------------------------------------------- edit effects
def fx(kind, t0, amt, dur=0.35):
    e = El(None, 0, 0, t0, anim="fx", sfx=False)
    e.kind, e.amt, e.dur_ = kind, amt, dur
    return e


def hit(t0, big=False):
    """punch-in + shake (+ flash when big) at a reveal moment."""
    out = [fx("punch", t0, 0.10 if big else 0.06), fx("shake", t0, 18 if big else 9, 0.4)]
    if big:
        out.append(fx("flash", t0, 0.55))
    return out


def counter(x, y, t0, start, end, size, col, pre="฿", post="", cdur=1.1, n=26, stroke=10, stroke_fill=BLACK):
    frames = []
    for i in range(n + 1):
        f = 1 - (1 - i / n) ** 3
        v = round(start + (end - start) * f)
        frames.append(g.label_text(f"{pre}{v:,}{post}", size, fill=col, stroke=stroke, stroke_fill=stroke_fill))
    e = El(frames[-1], x, y, t0, anim="count")
    e.frames, e.cdur = frames, cdur
    return e



def bg_room_v():  # pale peach study: wide bookshelf back, desk plant, wall map
    im = base_room((248, 232, 214), (194, 146, 102))

    def draw(p):
        p.rect(820, 170, 1000, 290, fill=(200, 225, 240, 255), width=6)
        p.ellipse(850, 200, 920, 260, fill=(140, 200, 140, 255), width=4)
        p.rect(40, 1000, 360, 1025, fill=WOOD, width=5)
        p.rect(60, 1025, 80, FLOOR_Y, fill=WOOD, width=4)
        p.rect(320, 1025, 340, FLOOR_Y, fill=WOOD, width=4)
        p.rrect(250, 930, 310, 1000, 10, fill=(230, 160, 110, 255), width=5)
        p.ellipse(240, 860, 320, 940, fill=(90, 170, 100, 255), width=5)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_b2():  # light blue living room: wide sofa centre-right, floor lamp left
    im = base_room((224, 236, 248), (204, 156, 110))

    def draw(p):
        p.rrect(560, 1010, 1060, FLOOR_Y, 26, fill=(240, 150, 110, 255), width=6)
        p.rrect(560, 950, 1060, 1040, 24, fill=(250, 170, 130, 255), width=6)
        p.line([(110, 780), (110, FLOOR_Y - 10)], width=8)
        p.rect(70, FLOOR_Y - 14, 150, FLOOR_Y, fill=BLACK, outline=None)
        p.poly([(50, 780), (170, 780), (140, 700), (80, 700)], fill=(250, 220, 150, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


BGS.update({"study": bg_room_v, "living_b2": bg_living_b2})

# ---------------------------------------------------------------- props
VCOL = (30, 60, 150, 255)
MCOL = (235, 110, 40, 255)


@lru_cache(maxsize=None)
def card(net, bank="ธนาคาร A", s=1.0, big=False):
    w, h = 560, 350
    col = VCOL if net == "Visa" else MCOL
    if net is None:
        col = (80, 90, 110, 255)

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 34, fill=col, width=7)
        p.text(150, 60, bank, 38, fill=WHITE)
        p.rrect(50, 120, 140, 190, 12, fill=(235, 200, 90, 255), width=5)
        for k in (140, 155, 170):
            p.line([(50, k), (140, k)], fill=(190, 150, 60, 255), width=3)
        for i in range(4):
            r = 22 + i * 14
            p.arc(170 - r, 155 - r, 170 + r, 155 + r, -45, 45, fill=WHITE, width=5)
        p.text(w / 2 - 20, 250, "1234  5678  9012  3456", 34, fill=WHITE, weight="SemiBold")
        if net:
            p.rrect(w - 250, h - 90, w - 30, h - 30, 16, fill=WHITE, outline=None)
            p.text(w - 140, h - 60, net, 40, fill=col)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


def road_strip(w=900, label="", col=VCOL):
    h = 150

    def d(p):
        p.rect(0, 20, w, h - 20, fill=(70, 72, 80, 255), width=5)
        for x in range(30, w, 120):
            p.rect(x, h / 2 - 6, x + 60, h / 2 + 6, fill=YELLOW, outline=None)
        if label:
            p.rrect(w / 2 - 150, 0, w / 2 + 150, 56, 16, fill=col, width=5)
            p.text(w / 2, 28, label, 34, fill=WHITE)
    return g.sprite(w, h, d)


def shop():
    def d(p):
        p.rect(20, 110, 280, 300, fill=WHITE, width=6)
        p.poly([(0, 110), (300, 110), (270, 40), (30, 40)], fill=RED, width=6)
        for x in range(40, 280, 48):
            p.rect(x, 40, x + 24, 110, fill=WHITE, outline=None)
        p.rect(110, 190, 190, 300, fill=(120, 180, 220, 255), width=5)
        p.text(150, 150, "ร้านค้า", 36, fill=BLACK)
    return g.sprite(300, 310, d)


def bank():
    def d(p):
        p.poly([(20, 110), (190, 20), (360, 110)], fill=(220, 225, 235, 255), width=7)
        p.text(190, 85, "ธนาคาร", 40, fill=NAVY)
        p.rect(40, 110, 340, 130, fill=(200, 205, 215, 255), width=5)
        for x in (80, 150, 230, 300):
            p.rect(x - 14, 130, x + 14, 260, fill=WHITE, width=5)
        p.rect(20, 260, 360, 290, fill=(200, 205, 215, 255), width=5)
    return g.sprite(380, 300, d)


def coin_car():
    def d(p):
        p.rrect(10, 40, 170, 100, 20, fill=YELLOW, width=6)
        p.poly([(40, 42), (60, 10), (120, 10), (140, 42)], fill=YELLOW, width=6)
        p.circle(50, 100, 18, fill=BLACK, outline=None)
        p.circle(130, 100, 18, fill=BLACK, outline=None)
        p.text(90, 70, "฿", 36, fill=BLACK)
    return g.sprite(180, 125, d)


def tier_ladder():
    rows = (("Classic / Standard", (180, 190, 200, 255)), ("Gold", (230, 190, 70, 255)),
            ("Platinum", (200, 205, 215, 255)), ("Signature / World", (80, 90, 110, 255)),
            ("Infinite / World Elite", (30, 30, 40, 255)))
    w, h = 700, 80 * len(rows) + 10

    def d(p):
        for i, (t, col) in enumerate(reversed(rows)):
            y = 10 + i * 80
            ww = 380 + (len(rows) - 1 - i) * 0 + i * 60
            x0 = (w - ww) / 2
            p.rrect(x0, y, x0 + ww, y + 66, 18, fill=col, width=5)
            p.text(w / 2, y + 34, t, 32, fill=WHITE if i < 2 or col[0] < 120 else BLACK)
    return g.sprite(w, h, d)


def wave_icon(s=1.0):
    def d(p):
        for i in range(4):
            r = 30 + i * 30
            p.arc(60 - r, 140 - r, 60 + r, 140 + r, -50, 50, fill=WHITE, width=12)
    im = g.sprite(220, 280, d)
    return im


def wallet():
    def d(p):
        p.rrect(10, 60, 450, 330, 30, fill=(140, 90, 55, 255), width=7)
        p.rrect(10, 60, 450, 130, 30, fill=(160, 110, 70, 255), width=7)
        p.circle(400, 200, 22, fill=YELLOW, width=5)
    return g.sprite(460, 340, d)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_no = c.kw("ไม่")
    t_cheap = c.kw("ถูก")
    return bg("dark"), [
        fly(card("Visa"), 310, 540, 0.05, dx=-900, bob=4),
        fly(card("Mastercard"), 770, 890, c.kw("มาสเตอร์การ์ด"), dx=900, bob=4),
        El(g.label_text("ดอกถูกกว่า?", 110, fill=YELLOW, stroke=10), 540, 300, c.kw("ดอก")),
        El(g.stamp("โลโก้ไม่ได้บอก!", size=96), 540, 1160, t_cheap + 0.2),
        *hit(t_no), *hit(t_cheap + 0.2, big=True),
    ]


def road(c):
    t_road = c.kw("ถนน")
    car = fly(coin_car(), 560, 760, t_road, dx=-500)
    return bg("class"), [
        El(chalk("รูดบัตร 1 ครั้ง = ส่งเงินไปตามถนน", 54), 540, 440, c.kw("รูด")),
        El(scaled(card(None, "บัตรเรา"), 0.42), 190, 760, c.kw("บัตร")),
        El(road_strip(560), 560, 760, c.kw("ส่ง"), anim="wipe"),
        car,
        El(scaled(shop(), 0.7), 900, 740, t_road),
        *hit(t_road),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d1(c):
    t_net, t_bank = c.kw("เครือข่าย"), c.kw("ธนาคาร")
    return bg("class"), [
        *header(1, "โลโก้ = ชื่อถนน"),
        El(road_strip(860, "Visa", VCOL), 540, 470, c.kw("วีซ่า"), anim="wipe"),
        El(road_strip(860, "Mastercard", MCOL), 540, 640, c.kw("มาสเตอร์การ์ด"), anim="wipe"),
        El(chalk("= เครือข่ายชำระเงิน ส่งข้อมูลไปร้านค้า", 46, YELLOW), 540, 790, t_net),
        El(g.pill("ไม่ได้ออกบัตรเอง", bg=RED, fg=WHITE, size=50), 540, 900, c.kw("ออก")),
        El(chalk("คนออกบัตร = ธนาคาร", 64, CHALK_GREEN), 540, 1000, t_bank),
        *hit(t_bank),
        El(ch("girl", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d2(c):
    rules = (("ดอกเบี้ย", "ดอกเบี้ย"), ("ค่าธรรมเนียมรายปี", "ค่าธรรมเนียม"), ("วงเงิน", "วงเงิน"), ("คะแนนสะสม", "คะแนน"))
    els = [*header(2, "ธนาคารตั้งกติกา"), El(scaled(bank(), 0.8), 270, 560, c.kw("ธนาคาร"))]
    for i, (t, k) in enumerate(rules):
        els.append(fly(g.pill(t, bg=WHITE, size=46), 780, 440 + i * 95, c.kw(k), dx=700))
    t_same = c.kw("เดียวกัน")
    els += [El(scaled(card("Visa"), 0.42), 330, 950, t_same), El(scaled(card("Mastercard"), 0.42), 750, 950, t_same + 0.2),
            El(g.label_text("=", 90, fill=BLACK, stroke=6, stroke_fill=WHITE), 540, 950, t_same + 0.3, sfx=False),
            El(g.pill("ดอกตามที่ธนาคารตั้ง", bg=YELLOW, size=52), 540, 1110, c.kw("ตั้ง", after=t_same)),
            *hit(c.kw("ตั้ง", after=t_same))]
    return bg("study"), els


def d3(c):
    t_v, t_m = c.kw("ร้อย"), c.kw("สิบ")
    return bg("class"), [
        *header(3, "ไปได้แทบทุกที่"),
        El(g.pill("Visa", bg=VCOL, fg=WHITE, size=60), 300, 480, c.kw("วีซ่า")),
        counter(300, 640, c.kw("วีซ่า") + 0.1, 0, 200, 130, WHITE, pre="", post="+", cdur=1.0, stroke=0),
        El(chalk("ประเทศ", 46, CHALK), 300, 760, t_v, sfx=False),
        El(g.pill("Mastercard", bg=MCOL, fg=WHITE, size=60), 780, 480, c.kw("มาสเตอร์การ์ด")),
        counter(780, 640, c.kw("มาสเตอร์การ์ด") + 0.1, 0, 210, 130, WHITE, pre="", post="+", cdur=1.0, stroke=0),
        El(chalk("ประเทศ", 46, CHALK), 780, 760, t_m, sfx=False),
        El(chalk("รับได้แทบทุกร้าน ทั้งคู่", 60, CHALK_GREEN), 540, 900, t_m + 0.3),
        *hit(c.kw("มาสเตอร์การ์ด") + 1.1),
        El(ch("boy", "happy", "up", scale=0.6), 140, 1240, 0, anim="none", bob=5, sfx=False),
    ]


def d3b(c):
    t_fx = c.kw("แลกเงิน")
    return bg("class"), [
        top("ที่ต่างกันจริง", t0=0),
        El(chalk("สิทธิประโยชน์ตามระดับบัตร", 58, YELLOW), 540, 440, c.kw("สิทธิประโยชน์")),
        El(tier_ladder(), 540, 680, c.kw("โกลด์"), anim="grow"),
        El(chalk("อัตราแลกเงินตอนรูดต่างประเทศ", 50), 540, 940, t_fx),
        El(chalk("อาจต่างกันเล็กน้อย / สิทธิจริงขึ้นกับธนาคาร", 36, CHALK, "Medium"), 540, 1010, c.kw("เล็กน้อย"), sfx=False),
        El(ch("girl", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def d4(c):
    t_chip, t_wave = c.kw("ชิป"), c.kw("คลื่น")
    return bg("study"), [
        *header(4, "สัญลักษณ์อื่นบนบัตร"),
        El(scaled(card("Visa"), 1.3), 540, 640, 0.1, sfx=False),
        El(g.magnifier(), 380, 620, t_chip, bob=6),
        El(g.pill("ชิป = ปลอดภัยกว่าแถบแม่เหล็ก", bg=YELLOW, size=46), 540, 930, t_chip),
        El(g.pill("คลื่น 4 เส้น = แตะจ่ายได้", bg=WHITE, size=46), 540, 1040, t_wave),
        *hit(t_chip), *hit(t_wave),
    ]


def choose(c):
    items = (("เลือกจากธนาคาร + เงื่อนไขบัตร", "เงื่อนไข"), ("ดูค่าธรรมเนียมรายปี", "ค่าธรรมเนียม"),
             ("สิทธิที่ได้ใช้จริง", "สิทธิ"), ("เที่ยวบ่อย มี 2 เครือข่ายสำรอง", "เครือข่าย"))
    els = [top("ควรเลือกอะไร?", col=GREEN, fg=WHITE, t0=0)]
    for i, (t, k) in enumerate(items):
        y = 450 + i * 105
        els += [El(g.checkmark(36), 180, y, c.kw(k), sfx=False), fly(g.pill(t, bg=WHITE, size=46), 570, y, c.kw(k), dx=800)]
    t_full = c.kw("เต็ม")
    els += [El(g.stamp("จ่ายเต็มทุกเดือน!", col=GREEN, size=84, angle=-6), 560, 940, t_full), *hit(t_full, big=True),
            El(g.pill("ไม่งั้นโลโก้ไหนก็โดนดอก", bg=RED, fg=WHITE, size=46), 560, 1080, c.kw("โดน")),
            El(ch("boy", "happy", "up", scale=0.55), 110, 1240, 0, anim="none", bob=5, sfx=False)]
    return bg("study"), els


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_b2"), [
        top("คุณถือบัตรโลโก้ไหน?", t0=0),
        El(scaled(card("Visa"), 0.45), 330, 620, c.kw("โลโก้")),
        El(scaled(card("Mastercard"), 0.45), 750, 620, c.kw("โลโก้") + 0.2),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("Visa!", size=44, tail="left"), 300, 900, t_c),
        El(g.bubble("มีทั้งสองใบ", size=42, tail="right"), 790, 900, t_c + 0.4),
    ]


def follow(c):
    t_f = c.kw("ติดตาม", frac=0.1)
    return bg("street"), [
        top("เรื่องเงินใกล้ตัว", t0=c.kw("เงิน")),
        El(ch("girl", "happy", "wave"), 360, 1040, 0, anim="none", bob=5, sfx=False),
        El(ch("boy", "smile", "point", flip=True), 720, 1040, 0, anim="none", bob=5, sfx=False),
        El(scaled(g.follow_btn(), 1.5), 540, 560, t_f, bob=6),
        *hit(t_f),
        El(g.heart(), 260, 520, t_f + 0.3, bob=10, sfx=False),
        El(g.heart(s=70), 820, 480, t_f + 0.4, bob=10, sfx=False),
    ]


SCENES = {f.__name__: f for f in [hook, road, d1, d2, d3, d3b, d4, choose, ask, follow]}
