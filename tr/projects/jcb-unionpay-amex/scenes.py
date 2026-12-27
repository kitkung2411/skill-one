"""Scenes for JCB / UnionPay / Amex (profile-card format, punchier edit)."""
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





def bg_room_t():  # travel-themed room: warm sand wall, suitcase, globe on stool, plane poster
    im = base_room((246, 236, 218), (196, 148, 104))

    def draw(p):
        p.rect(760, 150, 1000, 300, fill=WHITE, width=6)
        p.rect(774, 164, 986, 286, fill=(180, 215, 240, 255), outline=None)
        p.poly([(800, 240), (930, 212), (960, 226), (930, 240), (820, 255)], fill=WHITE, width=4)
        p.rrect(60, 1000, 260, FLOOR_Y, 20, fill=(230, 120, 100, 255), width=6)
        p.rrect(120, 960, 200, 1000, 12, fill=None, width=6)
        p.line([(60, 1080), (260, 1080)], width=5)
        p.rect(920, 1060, 1000, FLOOR_Y, fill=WOOD, width=5)
        p.circle(960, 1010, 50, fill=(110, 170, 220, 255), width=6)
        p.ellipse(935, 985, 975, 1025, fill=(110, 190, 120, 255), outline=None)
    im.alpha_composite(g.canvas(draw))
    return im


def bg_living_g():  # sage living room: low cabinet + TV, beanbag right
    im = base_room((228, 238, 224), (204, 156, 110))

    def draw(p):
        p.rect(300, 1060, 780, FLOOR_Y, fill=WOOD, width=6)
        p.rrect(380, 860, 700, 1050, 12, fill=(50, 55, 65, 255), width=6)
        p.ellipse(860, 1050, 1060, FLOOR_Y + 20, fill=(240, 180, 80, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    return im


BGS.update({"travel": bg_room_t, "living_g": bg_living_g, "study": bg_room_v})


# ---------------------------------------------------------------- country-themed chalkboard rooms (user request)
def board(p):
    p.rect(70, 330, 1010, 1080, fill=(150, 100, 60, 255), width=7)
    p.rect(95, 355, 985, 1055, fill=(47, 93, 80, 255), width=5)
    p.rect(300, 1060, 780, 1085, fill=(150, 100, 60, 255), width=5)
    p.rrect(330, 1046, 370, 1060, 5, fill=WHITE, width=2)
    p.rrect(390, 1046, 430, 1060, 5, fill=(255, 170, 170, 255), width=2)


def star(p, cx, cy, r, col):
    import math
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.42
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    p.poly(pts, fill=col, outline=None)


def bunting(p, flag, y=40):
    p.line([(0, y), (g.W, y + 30)], width=4)
    for i, x in enumerate(range(20, g.W, 95)):
        yy = y + 30 * x / g.W
        tri = [(x, yy), (x + 70, yy + 2), (x + 35, yy + 80)]
        if flag == "jp":
            p.poly(tri, fill=WHITE, width=4)
            p.circle(x + 35, yy + 26, 12, fill=(210, 30, 45, 255), outline=None)
        elif flag == "cn":
            p.poly(tri, fill=(220, 35, 40, 255), width=4)
            star(p, x + 35, yy + 24, 15, (255, 215, 0, 255))
        else:
            if i % 2:
                p.poly(tri, fill=(40, 60, 140, 255), width=4)
                star(p, x + 35, yy + 24, 14, WHITE)
            else:
                p.poly(tri, fill=(200, 40, 50, 255), width=4)
                p.line([(x + 14, yy + 22), (x + 56, yy + 22)], fill=WHITE, width=6)
                p.line([(x + 24, yy + 44), (x + 46, yy + 44)], fill=WHITE, width=6)


def bg_class_jp():  # Japan: Mt Fuji + sun, torii, sakura, tatami floor, lucky-cat + bonsai
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad((255, 236, 236), (250, 222, 226), FLOOR_Y), (0, 0))
    im.paste(g.vgrad((200, 200, 130), (170, 170, 105), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        p.circle(760, 200, 90, fill=(225, 45, 55, 255), outline=None)
        p.poly([(300, 340), (540, 120), (780, 340)], fill=(110, 140, 190, 255), width=6)
        p.poly([(480, 175), (540, 120), (600, 175), (570, 165), (540, 185), (510, 165)], fill=WHITE, width=4)
        tor = (215, 50, 40, 255)
        for x in (30, 230):
            p.rect(x, 170, x + 26, 340, fill=tor, width=5)
        p.rect(0, 150, 290, 178, fill=tor, width=5)
        p.rect(10, 200, 280, 218, fill=tor, width=4)
        for cx, cy in ((960, 140), (1010, 220), (900, 240), (1050, 110)):
            p.circle(cx, cy, 38, fill=(255, 180, 200, 255), width=4)
        p.line([(1080, 60), (920, 250)], fill=(110, 70, 50, 255), width=10)
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        for x in range(0, g.W, 270):
            p.rect(x, FLOOR_Y, x + 270, g.H, fill=None, outline=(110, 100, 60, 255), width=6)
    im.alpha_composite(g.canvas(draw))
    im.alpha_composite(g.canvas(lambda p: (bunting(p, "jp", 20))))
    im.alpha_composite(g.canvas(board))

    def cat(p):  # lucky cat on the floor, in front of the board
        p.rrect(900, 1120, 980, FLOOR_Y + 10, 24, fill=WHITE, width=5)
        p.circle(940, 1112, 32, fill=WHITE, width=5)
        p.poly([(912, 1092), (918, 1070), (930, 1088)], fill=WHITE, width=4)
        p.poly([(950, 1088), (962, 1070), (968, 1092)], fill=WHITE, width=4)
        p.line([(985, 1150), (1005, 1100)], width=8)
        p.circle(940, 1160, 10, fill=YELLOW, width=3)
        p.circle(928, 1110, 4, fill=BLACK, outline=None)
        p.circle(952, 1110, 4, fill=BLACK, outline=None)
    im.alpha_composite(g.canvas(cat))
    return im


def bg_class_cn():  # China: red wall, Great Wall silhouette, red lanterns, vase
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad((245, 205, 175), (235, 190, 160), FLOOR_Y), (0, 0))
    im.paste(g.vgrad((140, 60, 45), (110, 45, 35), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        wall = (190, 150, 110, 255)
        pts = [(0, 330), (0, 260)]
        for x in range(0, g.W + 60, 60):
            pts += [(x, 260 - (x // 60 % 2) * 26), (x + 30, 260 - (x // 60 % 2) * 26)]
        pts += [(g.W, 260), (g.W, 330)]
        p.poly(pts, fill=wall, width=5)
        p.rect(470, 170, 610, 262, fill=wall, width=5)
        p.poly([(450, 172), (540, 120), (630, 172)], fill=(170, 60, 40, 255), width=5)
        for cx in (90, 990):
            p.line([(cx, 60), (cx, 120)], width=4)
            p.ellipse(cx - 60, 120, cx + 60, 230, fill=(225, 40, 40, 255), width=6)
            p.rect(cx - 34, 112, cx + 34, 126, fill=YELLOW, width=3)
            p.rect(cx - 34, 224, cx + 34, 238, fill=YELLOW, width=3)
            p.line([(cx, 238), (cx, 290)], fill=YELLOW, width=6)
            p.poly([(cx, 146), (cx + 30, 176), (cx, 206), (cx - 30, 176)], fill=YELLOW, width=4)
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        for x in range(-100, g.W + 300, 175):
            p.line([(x, FLOOR_Y), (x - 120, g.H)], fill=(95, 40, 30, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    im.alpha_composite(g.canvas(lambda p: bunting(p, "cn", 10)))
    im.alpha_composite(g.canvas(board))

    def vase(p):  # blue-and-white vase in front of the board
        p.ellipse(890, 1100, 990, FLOOR_Y + 10, fill=WHITE, width=6)
        p.rect(915, 1085, 965, 1110, fill=WHITE, width=5)
        p.circle(940, 1140, 22, fill=None, outline=(40, 80, 170, 255), width=5)
    im.alpha_composite(g.canvas(vase))
    return im


def bg_class_us():  # USA: skyline, Statue of Liberty, stars & stripes, flag on pole
    im = Image.new("RGBA", (g.W, g.H))
    im.paste(g.vgrad((214, 230, 248), (230, 238, 248), FLOOR_Y), (0, 0))
    im.paste(g.vgrad((190, 142, 98), (160, 120, 82), g.H - FLOOR_Y), (0, FLOOR_Y))

    def draw(p):
        sky = (120, 140, 175, 255)
        for x, h in ((120, 120), (200, 190), (280, 140), (350, 230), (430, 160), (520, 260), (600, 150), (680, 210), (760, 130)):
            p.rect(x, 330 - h, x + 70, 330, fill=sky, width=4)
            for wy in range(330 - h + 20, 320, 34):
                p.rect(x + 14, wy, x + 26, wy + 14, fill=(250, 230, 150, 255), outline=None)
                p.rect(x + 44, wy, x + 56, wy + 14, fill=(250, 230, 150, 255), outline=None)
        lib = (110, 180, 160, 255)
        p.rect(900, 240, 980, 330, fill=(150, 150, 140, 255), width=5)
        p.poly([(915, 240), (965, 240), (955, 130), (925, 130)], fill=lib, width=5)
        p.circle(940, 115, 22, fill=lib, width=5)
        for dx in (-26, -12, 0, 12, 26):
            p.line([(940, 100), (940 + dx, 78)], fill=lib, width=6)
        p.line([(958, 140), (985, 60)], fill=lib, width=10)
        p.poly([(978, 62), (992, 62), (985, 36)], fill=(250, 200, 60, 255), width=3)
        p.line([(0, FLOOR_Y), (g.W, FLOOR_Y)], width=6)
        for x in range(-100, g.W + 300, 175):
            p.line([(x, FLOOR_Y), (x - 120, g.H)], fill=(160, 118, 80, 255), width=4)
    im.alpha_composite(g.canvas(draw))
    im.alpha_composite(g.canvas(lambda p: bunting(p, "us", 8)))
    im.alpha_composite(g.canvas(board))

    def flag(p):  # small desk flag in front of the board
        p.line([(990, 1060), (990, FLOOR_Y)], fill=(120, 120, 130, 255), width=8)
        for k in range(5):
            p.rect(880, 1070 + k * 14, 985, 1084 + k * 14, fill=(200, 40, 50, 255) if k % 2 == 0 else WHITE, outline=None)
        p.rect(880, 1070, 925, 1112, fill=(40, 60, 140, 255), outline=None)
        p.rect(880, 1070, 985, 1140, fill=None, width=4)
        p.rect(960, FLOOR_Y - 10, 1020, FLOOR_Y + 6, fill=(120, 120, 130, 255), outline=None)
    im.alpha_composite(g.canvas(flag))
    return im


BGS.update({"class_jp": bg_class_jp, "class_cn": bg_class_cn, "class_us": bg_class_us})

# ---------------------------------------------------------------- props
NET = {"JCB": ((40, 140, 90, 255), "ญี่ปุ่น"), "UnionPay": ((200, 50, 60, 255), "จีน"),
       "Amex": ((40, 110, 170, 255), "อเมริกา")}


@lru_cache(maxsize=None)
def card(net, s=1.0):
    w, h = 560, 350
    col = NET[net][0]

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 34, fill=col, width=7)
        p.rrect(50, 120, 140, 190, 12, fill=(235, 200, 90, 255), width=5)
        for k in (140, 155, 170):
            p.line([(50, k), (140, k)], fill=(190, 150, 60, 255), width=3)
        for i in range(4):
            r = 22 + i * 14
            p.arc(170 - r, 155 - r, 170 + r, 155 + r, -45, 45, fill=WHITE, width=5)
        p.text(w / 2 - 20, 250, "1234  5678  9012  3456", 34, fill=WHITE, weight="SemiBold")
        p.rrect(w - 250, h - 90, w - 30, h - 30, 16, fill=WHITE, outline=None)
        p.text(w - 140, h - 60, net, 40, fill=col)
    im = g.sprite(w, h, d)
    return scaled(im, s) if s != 1.0 else im


@lru_cache(maxsize=None)
def card_back(n):
    w, h = 300, 420

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 30, fill=(60, 70, 100, 255), width=7)
        p.rrect(30, 30, w - 30, h - 30, 22, fill=None, outline=YELLOW, width=5)
        p.text(w / 2, h / 2, "?", 160, fill=YELLOW)
        p.text(w / 2, h - 70, f"ใบที่ {n}", 36, fill=WHITE)
    return g.sprite(w, h, d)


def profile(net, home, stat_label, stat_val):
    """game-style profile header: coloured name plate + home + one stat."""
    col = NET[net][0]
    w, h = 900, 150

    def d(p):
        p.rrect(6, 6, w - 6, h - 6, 30, fill=col, width=7)
        p.text(200, h / 2, net, 66, fill=WHITE, stroke=4)
        p.rrect(400, 30, 620, h - 30, 20, fill=WHITE, outline=None)
        p.text(510, h / 2, f"บ้าน: {home}", 34, fill=BLACK)
        p.text(760, h / 2 - 22, stat_label, 28, fill=WHITE, weight="SemiBold")
        p.text(760, h / 2 + 22, stat_val, 40, fill=YELLOW)
    return g.sprite(w, h, d)


def stat_row(icon, text, col):
    w, h = 880, 110

    def d(p):
        p.rrect(4, 4, w - 4, h - 4, 26, fill=(255, 255, 255, 235), width=5)
        p.rrect(16, 16, 150, h - 16, 18, fill=col, outline=None)
        p.text(83, h / 2, icon, 34, fill=WHITE)
        p.text(515, h / 2, text, 40, fill=BLACK, weight="SemiBold")
    return g.sprite(w, h, d)


def flip_in(img, x, y, t0, **kw):
    return fly(img, x, y, t0, dy=-900, **kw)


PLUS = (40, 160, 90, 255)
MINUS = (220, 70, 70, 255)


# ---------------------------------------------------------------- scenes
def hook(c):
    t_no = c.kw("ผ่าน")
    return bg("dark"), [
        fly(scaled(card("JCB"), 0.62), 260, 500, 0.05, dx=-900),
        fly(scaled(card("UnionPay"), 0.62), 540, 730, 0.25, dy=900),
        fly(scaled(card("Amex"), 0.62), 820, 500, 0.45, dx=900),
        El(g.pill("ไม่ได้ด้อยกว่า Visa", bg=WHITE, fg=BLACK, size=52), 540, 300, c.kw("ด้อย")),
        El(g.label_text("พกผิดที่...", 90, fill=YELLOW, stroke=10), 540, 930, c.kw("ผิดที่")),
        El(g.stamp("รูดไม่ผ่าน!", size=110), 540, 1100, t_no),
        *hit(t_no, big=True),
    ]


def deck(c):
    t = c.kw("เปิด")
    return bg("travel"), [
        top("เปิดการ์ดโปรไฟล์", t0=0),
        El(card_back(1), 230, 700, 0.1, bob=4),
        El(card_back(2), 540, 700, 0.25, bob=4),
        El(card_back(3), 850, 700, 0.4, bob=4),
        El(g.pill("เก่งตรงไหน?", bg=GREEN, fg=WHITE, size=50), 330, 1000, c.kw("เก่ง")),
        El(g.pill("ระวังอะไร?", bg=RED, fg=WHITE, size=50), 760, 1000, c.kw("ระวัง")),
        *hit(t),
    ]


def jcb1(c):
    t_n = c.kw("เจ็ด")
    return bg("class_jp"), [
        El(card_back(1), 540, 560, 0, anim="none", t1=0.25, sfx=False),
        flip_in(profile("JCB", "ญี่ปุ่น", "ร้านค้าที่รับ", "~72 ล้าน"), 540, 450, 0.25),
        El(scaled(card("JCB"), 0.85), 540, 720, c.kw("ญี่ปุ่น")),
        counter(540, 960, t_n, 0, 72, 120, YELLOW, pre="~", post=" ล้านร้าน", cdur=0.9, stroke=0),
        *hit(t_n + 0.9),
        El(ch("boy", "smile", "point", scale=0.6), 140, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def jcb2(c):
    t_minus = c.kw("ระวัง")
    return bg("class_jp"), [
        El(profile("JCB", "ญี่ปุ่น", "ร้านค้าที่รับ", "~72 ล้าน"), 540, 450, 0, anim="none", sfx=False),
        fly(stat_row("เด่น", "ใช้ที่ญี่ปุ่นได้กว้าง", PLUS), 540, 620, c.kw("กว้าง"), dx=900),
        fly(stat_row("เด่น", "มักมีโปรเที่ยวญี่ปุ่น", PLUS), 540, 740, c.kw("โปร"), dx=900),
        fly(stat_row("ระวัง", "อเมริกา: ผ่านเครือข่ายพันธมิตร", MINUS), 540, 880, c.kw("อเมริกา"), dx=-900),
        fly(stat_row("ระวัง", "บางร้านอาจไม่รับ", MINUS), 540, 1000, c.kw("ร้าน"), dx=-900),
        *hit(t_minus),
        El(ch("girl", "worry", "think", scale=0.55), 110, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def up(c):
    t_n = c.kw("หนึ่งร้อย")
    return bg("class_cn"), [
        El(card_back(2), 540, 560, 0, anim="none", t1=0.25, sfx=False),
        flip_in(profile("UnionPay", "จีน", "ใช้ได้ใน", "183 ประเทศ*"), 540, 450, 0.25),
        counter(540, 620, t_n, 0, 183, 84, YELLOW, pre="", post=" ประเทศ/ภูมิภาค", cdur=0.9, stroke=0),
        fly(stat_row("เด่น", "เที่ยว / ช้อปที่จีนสะดวก", PLUS), 540, 800, c.kw("จีน", after=t_n), dx=900),
        fly(stat_row("ระวัง", "นอกเอเชีย บางร้านยังไม่รับ", MINUS), 540, 930, c.kw("เอเชีย"), dx=-900),
        El(chalk("*ประเทศและภูมิภาค (UnionPay International)", 30, CHALK, "Medium"), 540, 1030, t_n + 0.5, sfx=False),
        *hit(t_n + 0.9),
        El(ch("girl", "smile", "point", scale=0.55), 110, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def amex1(c):
    t_own = c.kw("ออก")
    return bg("class_us"), [
        El(card_back(3), 540, 560, 0, anim="none", t1=0.25, sfx=False),
        flip_in(profile("Amex", "อเมริกา", "ต่างจากใบอื่น", "ออกบัตรเอง"), 540, 450, 0.25),
        El(chalk("บัตรส่วนใหญ่ของ Amex", 52, CHALK), 540, 620, c.kw("ส่วนใหญ่")),
        El(g.pill("ออกบัตรเอง", bg=WHITE, size=60), 540, 730, t_own),
        El(chalk("+", 80), 540, 825, c.kw("และ", after=t_own)),
        El(g.pill("เป็นเครือข่ายเอง", bg=WHITE, size=60), 540, 920, c.kw("เครือข่าย")),
        El(chalk("(ต่างจาก Visa / Mastercard ที่ธนาคารเป็นคนออกบัตร)", 32, CHALK, "Medium"), 540, 1015, c.kw("เครือข่าย") + 0.3, sfx=False),
        *hit(c.kw("เครือข่าย"), big=True),
        El(ch("boy", "shock", "down", scale=0.6), 140, 1240, 0, anim="none", shake=2, sfx=False),
    ]


def amex2(c):
    t_fee = c.kw("เสียค่าธรรมเนียม")
    return bg("class_us"), [
        El(profile("Amex", "อเมริกา", "ต่างจากใบอื่น", "ออกบัตรเอง"), 540, 450, 0, anim="none", sfx=False),
        fly(stat_row("เด่น", "สิทธิพิเศษ + คะแนนสะสม", PLUS), 540, 620, c.kw("สิทธิพิเศษ"), dx=900),
        fly(stat_row("ระวัง", "ร้านเสียค่าธรรมเนียมสูงกว่า", MINUS), 540, 750, t_fee, dx=-900),
        fly(stat_row("ระวัง", "บางร้านไม่รับ / บวกเพิ่ม", MINUS), 540, 870, c.kw("บวก"), dx=-900),
        fly(stat_row("ระวัง", "บัตรระดับสูง ค่าธรรมเนียมรายปีแพง", MINUS), 540, 990, c.kw("รายปี"), dx=-900),
        *hit(t_fee),
        El(ch("girl", "worry", "think", scale=0.55), 110, 1240, 0, anim="none", bob=4, sfx=False),
    ]


def choose(c):
    rows = (("JCB", "ไปญี่ปุ่นบ่อย", "ญี่ปุ่น"), ("UnionPay", "ไปจีนบ่อย", "จีน"), ("Amex", "ชอบสิทธิพิเศษ", "อเม็กซ์"))
    els = [top("ใช้เป็นใบเสริม", col=GREEN, fg=WHITE, t0=0)]
    for i, (net, why, k) in enumerate(rows):
        y = 470 + i * 150
        t0 = c.kw(k)
        els += [fly(g.pill(why, bg=WHITE, size=46), 330, y, t0, dx=-800),
                El(scaled(card(net), 0.4), 790, y, t0 + 0.1)]
    t_wide, t_full = c.kw("กว้าง"), c.kw("เต็ม")
    els += [El(g.pill("+ มีใบที่ร้านรับกว้างติดไว้", bg=YELLOW, size=48), 540, 950, t_wide),
            El(g.stamp("จ่ายเต็มทุกเดือน!", col=GREEN, size=80, angle=-6), 540, 1090, t_full), *hit(t_full, big=True)]
    return bg("travel"), els


def ask(c):
    t_c = c.kw("คอมเมนต์")
    return bg("living_g"), [
        top("คุณมีใบไหน?", t0=0),
        El(scaled(card("JCB"), 0.36), 250, 600, c.kw("บัตร")),
        El(scaled(card("UnionPay"), 0.36), 540, 600, c.kw("บัตร") + 0.15),
        El(scaled(card("Amex"), 0.36), 830, 600, c.kw("บัตร") + 0.3),
        El(ch("grandma", "smile", "down", scale=0.6), 300, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("girl", "smile", "phone", scale=0.6), 540, 1150, 0, anim="none", bob=3, sfx=False),
        El(ch("boy", "smile", "down", scale=0.6), 780, 1150, 0, anim="none", bob=3, sfx=False),
        El(g.bubble("JCB ไปญี่ปุ่น!", size=42, tail="left"), 300, 880, t_c),
        El(g.bubble("ยังไม่มีเลย", size=42, tail="right"), 790, 880, t_c + 0.4),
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


SCENES = {f.__name__: f for f in [hook, deck, jcb1, jcb2, up, amex1, amex2, choose, ask, follow]}
