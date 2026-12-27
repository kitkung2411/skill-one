from PIL import Image
import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE

SKINS = {"light": (255, 226, 202, 255), "tan": (238, 196, 160, 255), "brown": (200, 150, 110, 255)}
HAIRC = {"black": (40, 34, 34, 255), "brown": (120, 72, 48, 255), "choc": (80, 50, 36, 255), "grey": (200, 200, 206, 255),
         "gold": (240, 196, 90, 255), "navy": (50, 60, 100, 255), "pink": (240, 140, 170, 255)}
CX, HY, HR = 210, 220, 132


def eyes(p, expr):
    y, gap = HY + 20, 48
    if expr == "wink":
        p.circle(CX - gap, y, 13, fill=BLACK, outline=None)
        p.arc(CX + gap - 14, y - 6, CX + gap + 14, y + 10, 200, 340, width=6)
    elif expr == "happy":
        for s in (-1, 1):
            p.arc(CX + s * gap - 14, y - 4, CX + s * gap + 14, y + 16, 200, 340, width=6)
    else:
        for s in (-1, 1):
            p.circle(CX + s * gap, y, 14, fill=BLACK, outline=None)
            p.circle(CX + s * gap + 4, y - 5, 5, fill=WHITE, outline=None)
    for s in (-1, 1):
        p.ellipse(CX + s * gap - 22, y + 26, CX + s * gap + 22, y + 40, fill=(255, 160, 170, 190), outline=None)
    if expr == "grin":
        p.chord(CX - 26, HY + 50, CX + 26, HY + 92, 0, 180, fill=(200, 70, 80, 255), width=5)
    else:
        p.arc(CX - 24, HY + 50, CX + 24, HY + 82, 20, 160, width=5)


def back_hair(p, style, col):
    if style in ("long", "braid_long"):
        p.rrect(CX - HR - 8, HY - 40, CX + HR + 8, HY + 170, 60, fill=col)
    if style == "twintail":
        p.ellipse(CX - HR - 60, HY - 10, CX - HR + 20, HY + 170, fill=col)
        p.ellipse(CX + HR - 20, HY - 10, CX + HR + 60, HY + 170, fill=col)
    if style == "ponytail":
        p.ellipse(CX + HR - 30, HY - 60, CX + HR + 50, HY + 120, fill=col)
    if style == "bun":
        p.circle(CX, HY - HR - 10, 44, fill=col)
    if style == "sidebun":
        p.circle(CX + HR - 30, HY - HR + 20, 40, fill=col)
    if style == "double_bun":
        p.circle(CX - HR + 30, HY - HR + 20, 38, fill=col); p.circle(CX + HR - 30, HY - HR + 20, 38, fill=col)


def front_hair(p, style, col):
    if style == "spiky":
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 60, 180, 360, fill=col)
        for i in range(6):
            x = CX - HR + 30 + i * ((2 * HR - 60) / 5)
            p.poly([(x - 30, HY - HR + 30), (x + 6, HY - HR - 34), (x + 30, HY - HR + 30)], fill=col)
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 60, 180, 360, fill=col, outline=None)
        p.arc(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 60, 180, 360, width=6)
    elif style == "sidepart":
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 50, 180, 360, fill=col)
        p.chord(CX - HR - 40, HY - HR - 20, CX + HR - 20, HY + 70, 200, 330, fill=col)
    elif style == "curly":
        for i in range(9):
            x = CX - HR + i * (2 * HR / 8)
            p.circle(x, HY - HR + 40 + (10 if i in (0, 8) else 0), 34, fill=col)
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 40, 180, 360, fill=col, outline=None)
    elif style == "buzz":
        p.chord(CX - HR - 2, HY - HR - 2, CX + HR + 2, HY + 20, 180, 360, fill=col)
    else:
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 64, 180, 360, fill=col)
    if style == "braid_long":
        for k in range(4):
            p.ellipse(CX + HR - 30, HY + 60 + k * 44, CX + HR + 20, HY + 110 + k * 44, fill=col)


def accessory(p, acc, col):
    if "glasses" in acc:
        for s in (-1, 1):
            p.circle(CX + s * 48, HY + 20, 30, fill=None, width=6)
        p.line([(CX - 18, HY + 20), (CX + 18, HY + 20)], width=6)
    if "bow" in acc:
        x, y = CX + 80, HY - HR + 30
        p.poly([(x, y), (x - 44, y - 30), (x - 44, y + 30)], fill=col)
        p.poly([(x, y), (x + 44, y - 30), (x + 44, y + 30)], fill=col)
        p.circle(x, y, 12, fill=col)
    if "cap" in acc:
        p.chord(CX - HR - 4, HY - HR - 20, CX + HR + 4, HY + 40, 180, 360, fill=col)
        p.rrect(CX - 20, HY - 40, CX + HR + 70, HY - 14, 12, fill=col)
    if "beanie" in acc:
        p.chord(CX - HR - 8, HY - HR - 30, CX + HR + 8, HY + 30, 180, 360, fill=col)
        p.rrect(CX - HR - 10, HY - 40, CX + HR + 10, HY - 6, 16, fill=WHITE)
        p.circle(CX, HY - HR - 30, 22, fill=WHITE)
    if "headband" in acc:
        p.arc(CX - HR + 4, HY - HR + 4, CX + HR - 4, HY + HR - 40, 200, 340, fill=col, width=16)
    if "clip" in acc:
        p.rrect(CX - 100, HY - 70, CX - 50, HY - 54, 6, fill=col)
    if "flower" in acc:
        x, y = CX - 90, HY - HR + 40
        for dx, dy in ((0, -16), (16, 0), (0, 16), (-16, 0)):
            p.circle(x + dx, y + dy, 13, fill=col)
        p.circle(x, y, 10, fill=YELLOW)
    if "earring" in acc:
        p.circle(CX - HR + 6, HY + 60, 9, fill=YELLOW)


def body(p, shirt, pants, acc):
    p.rrect(CX - 52, 352, CX + 52, 462, 40, fill=shirt)
    if "tie" in acc:
        p.poly([(CX - 10, 360), (CX + 10, 360), (CX + 14, 420), (CX, 436), (CX - 14, 420)], fill=RED)
    if "scarf" in acc:
        p.rrect(CX - 60, 344, CX + 60, 376, 14, fill=(230, 90, 80, 255))
    if "collar" in acc:
        p.poly([(CX - 30, 354), (CX, 380), (CX + 30, 354)], fill=WHITE)
    if "apron" in acc:
        p.rrect(CX - 36, 380, CX + 36, 462, 12, fill=WHITE)
    if "dress" in acc:
        p.poly([(CX - 52, 410), (CX + 52, 410), (CX + 76, 480), (CX - 76, 480)], fill=shirt)
    else:
        p.rrect(CX - 40, 452, CX - 12, 506, 12, fill=pants)
        p.rrect(CX + 12, 452, CX + 40, 506, 12, fill=pants)
    if "dress" in acc:
        p.rrect(CX - 34, 478, CX - 12, 506, 10, fill=BLACK, outline=None)
        p.rrect(CX + 12, 478, CX + 34, 506, 10, fill=BLACK, outline=None)


def chibi(hair, hc, skin, shirt, pants=(60, 70, 100, 255), acc=(), acc_col=RED, expr="smile"):
    sk, col = SKINS[skin], HAIRC[hc]

    def d(p):
        back_hair(p, hair, col)
        body(p, shirt, pants, acc)
        p.circle(CX - 70, 412, 20, fill=sk); p.circle(CX + 70, 412, 20, fill=sk)
        p.circle(CX, HY, HR, fill=sk)
        if "cap" not in acc and "beanie" not in acc:
            front_hair(p, hair, col)
        elif hair in ("long", "twintail", "ponytail", "braid_long"):
            pass
        eyes(p, expr)
        accessory(p, acc, acc_col)
    return g.sprite(420, 540, d)


C = lambda *v: tuple(v) + (255,)
VARIANTS = [
    ("A1", "เด็กหญิงผมสั้นมัดจุก", chibi("sidebun", "brown", "light", C(250, 150, 180))),
    ("A2", "เด็กชายผมตั้ง", chibi("spiky", "black", "tan", C(90, 140, 220))),
    ("A3", "หญิงผมยาว คาดผม", chibi("long", "choc", "light", C(120, 200, 180), acc=("headband",), acc_col=C(250, 120, 150))),
    ("A4", "ชายผมแสกข้าง ใส่แว่น", chibi("sidepart", "black", "light", C(255, 255, 255), acc=("glasses", "tie"))),
    ("A5", "สาวทวินเทล โบว์แดง", chibi("twintail", "black", "light", C(250, 200, 90), acc=("bow",), expr="wink")),
    ("A6", "หนุ่มหมวกแก๊ป", chibi("buzz", "black", "brown", C(240, 120, 90), acc=("cap",), acc_col=C(60, 120, 200), expr="grin")),
    ("A7", "สาวหางม้า พนักงานออฟฟิศ", chibi("ponytail", "choc", "tan", C(70, 90, 140), acc=("collar",))),
    ("A8", "เด็กผมหยิก", chibi("curly", "brown", "brown", C(130, 200, 100), expr="happy")),
    ("A9", "คุณยายมวยผม", chibi("bun", "grey", "light", C(170, 120, 200), acc=("glasses", "dress"))),
    ("A10", "คุณลุงผมสั้น", chibi("buzz", "grey", "tan", C(120, 160, 120), acc=("glasses",))),
    ("A11", "สาวผมเปียยาว", chibi("braid_long", "black", "tan", C(250, 170, 90), acc=("flower",), acc_col=C(250, 120, 150))),
    ("A12", "หนุ่มหมวกไหมพรม", chibi("buzz", "choc", "light", C(100, 110, 130), acc=("beanie", "scarf"), acc_col=C(240, 180, 70))),
    ("A13", "สาวผมบ็อบ กิ๊บติดผม", chibi("bob", "black", "light", C(255, 230, 120), acc=("clip",), acc_col=C(90, 180, 240), expr="grin")),
    ("A14", "สาวมวยคู่ ชุดเดรส", chibi("double_bun", "pink", "light", C(150, 210, 240), acc=("dress",), expr="happy")),
    ("A15", "หนุ่มผมทอง เสื้อฮาวาย", chibi("sidepart", "gold", "light", C(250, 120, 120), acc=("collar",), expr="wink")),
    ("A16", "นักเรียนชาย", chibi("bob", "black", "tan", C(255, 255, 255), pants=C(60, 70, 110), acc=("collar", "tie"))),
    ("A17", "แม่ค้า ผ้ากันเปื้อน", chibi("ponytail", "black", "brown", C(240, 130, 80), acc=("apron", "headband"), acc_col=C(250, 210, 80), expr="grin")),
    ("A18", "หนุ่มผมกรมท่า ฮู้ดดี้", chibi("spiky", "navy", "light", C(120, 200, 180), acc=("scarf",))),
    ("A19", "สาวผมยาว ตุ้มหู", chibi("long", "black", "brown", C(230, 90, 120), acc=("earring",), expr="happy")),
    ("A20", "เด็กหญิงหมวกแก๊ป", chibi("ponytail", "brown", "tan", C(255, 255, 255), acc=("cap",), acc_col=C(240, 100, 120), expr="wink")),
]


def main():
    cols, cw, chh = 5, 440, 640
    rows = (len(VARIANTS) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, rows * chh + 120), (246, 240, 228))
    t = g.label_text("ตัวละครแนวชิบิ 20 แบบ (A1–A20)", 68, fill=BLACK)
    sheet.paste(t, ((sheet.width - t.width) // 2, 26), t)
    for i, (code, name, im) in enumerate(VARIANTS):
        x0, y0 = (i % cols) * cw, 120 + (i // cols) * chh
        card = g.sprite(cw - 20, chh - 20, lambda p: p.rrect(4, 4, cw - 24, chh - 24, 30, fill=WHITE, width=5))
        sheet.paste(card, (x0 + 10, y0 + 10), card)
        sheet.paste(im, (x0 + 10, y0 + 20), im)
        lab = g.label_text(f"{code}  {name}", 34, fill=BLACK)
        if lab.width > cw - 40:
            lab = g.label_text(f"{code}  {name}", 28, fill=BLACK)
        sheet.paste(lab, (x0 + (cw - lab.width) // 2, y0 + 570), lab)
    sheet.save("chibi-options.png")
    print(sheet.size)


if __name__ == "__main__":
    main()
