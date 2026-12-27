"""Chibi character set (user-chosen style 2, main character A4).
character(kind, expr, pose, flip) returns a 340x660 sprite (feet ~y620), same frame as the old stick figures,
so existing scenes keep their positions. Kinds: boy (A4 main), girl, grandma, uncle, officer, police, vendor,
student, kid. Expressions: smile happy wink grin worry shock angry think. Poses: down wave point phone up think hip."""
import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED

W, H = 340, 660
CX, HY, HR = 170, 250, 128
SKIN = {"light": (255, 226, 202, 255), "tan": (238, 196, 160, 255), "brown": (200, 150, 110, 255)}
HAIR = {"black": (40, 34, 34, 255), "choc": (80, 50, 36, 255), "grey": (200, 200, 206, 255), "brown": (120, 72, 48, 255)}
NAVY = (60, 70, 110, 255)

CAST = {
    # main character A4: side-part black hair, glasses, white shirt, red tie
    "boy": dict(hair="sidepart", hc="black", skin="light", shirt=(255, 255, 255, 255), pants=NAVY, acc=("glasses", "tie")),
    "girl": dict(hair="ponytail", hc="choc", skin="tan", shirt=(70, 90, 140, 255), pants=NAVY, acc=("collar",)),
    "grandma": dict(hair="bun", hc="grey", skin="light", shirt=(170, 120, 200, 255), pants=NAVY, acc=("glasses", "dress")),
    "uncle": dict(hair="buzz", hc="grey", skin="tan", shirt=(120, 160, 120, 255), pants=NAVY, acc=("glasses",)),
    "officer": dict(hair="bob", hc="black", skin="light", shirt=(90, 120, 190, 255), pants=NAVY, acc=("collar", "badge")),
    "police": dict(hair="buzz", hc="black", skin="tan", shirt=(70, 90, 130, 255), pants=(40, 50, 80, 255), acc=("police_cap", "badge")),
    "vendor": dict(hair="ponytail", hc="black", skin="brown", shirt=(240, 130, 80, 255), pants=NAVY, acc=("apron", "headband")),
    "student": dict(hair="bob", hc="black", skin="tan", shirt=(255, 255, 255, 255), pants=(60, 70, 110, 255), acc=("collar", "tie")),
    "kid": dict(hair="sidebun", hc="brown", skin="light", shirt=(250, 150, 180, 255), pants=NAVY, acc=()),
}


def _eyes_mouth(p, expr):
    y, gap = HY + 22, 46
    if expr in ("happy",):
        for s in (-1, 1):
            p.arc(CX + s * gap - 14, y - 4, CX + s * gap + 14, y + 16, 200, 340, width=6)
    elif expr == "wink":
        p.circle(CX - gap, y, 13, fill=BLACK, outline=None)
        p.arc(CX + gap - 14, y - 6, CX + gap + 14, y + 10, 200, 340, width=6)
    elif expr == "shock":
        for s in (-1, 1):
            p.circle(CX + s * gap, y, 16, fill=WHITE, width=5)
            p.circle(CX + s * gap, y, 6, fill=BLACK, outline=None)
    else:
        for s in (-1, 1):
            p.circle(CX + s * gap, y, 13, fill=BLACK, outline=None)
            p.circle(CX + s * gap + 4, y - 5, 5, fill=WHITE, outline=None)
    if expr == "worry":
        p.line([(CX - gap - 16, y - 34), (CX - gap + 14, y - 26)], width=5)
        p.line([(CX + gap - 14, y - 26), (CX + gap + 16, y - 34)], width=5)
    if expr == "angry":
        p.line([(CX - gap - 16, y - 32), (CX - gap + 14, y - 20)], width=6)
        p.line([(CX + gap - 14, y - 20), (CX + gap + 16, y - 32)], width=6)
    if expr not in ("angry", "shock"):
        for s in (-1, 1):
            p.ellipse(CX + s * gap - 22, y + 26, CX + s * gap + 22, y + 40, fill=(255, 160, 170, 190), outline=None)
    my = HY + 66
    if expr in ("grin", "happy"):
        p.chord(CX - 26, my - 12, CX + 26, my + 28, 0, 180, fill=(200, 70, 80, 255), width=5)
    elif expr == "shock":
        p.ellipse(CX - 14, my - 6, CX + 14, my + 24, fill=(200, 70, 80, 255), width=5)
    elif expr in ("worry", "angry"):
        p.arc(CX - 22, my + 2, CX + 22, my + 30, 200, 340, width=5)
    elif expr == "think":
        p.line([(CX - 14, my + 10), (CX + 16, my + 6)], width=5)
    else:
        p.arc(CX - 24, my - 14, CX + 24, my + 16, 20, 160, width=5)


def _back_hair(p, style, col):
    if style == "ponytail":
        p.ellipse(CX + HR - 30, HY - 60, CX + HR + 46, HY + 120, fill=col)
    if style == "bun":
        p.circle(CX, HY - HR - 8, 42, fill=col)
    if style == "sidebun":
        p.circle(CX + HR - 30, HY - HR + 22, 38, fill=col)


def _front_hair(p, style, col):
    if style == "sidepart":
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 50, 180, 360, fill=col)
        p.poly([(CX - HR + 6, HY - 30), (CX - HR + 30, HY - 90), (CX - 10, HY - HR + 8), (CX + 70, HY - HR + 40),
                (CX + 20, HY - 70), (CX - 50, HY - 40)], fill=col, outline=None)
        p.line([(CX - HR + 8, HY - 32), (CX - 50, HY - 40), (CX + 20, HY - 70), (CX + 70, HY - HR + 40)], width=6)
    elif style == "buzz":
        p.chord(CX - HR - 2, HY - HR - 2, CX + HR + 2, HY + 20, 180, 360, fill=col)
    else:
        p.chord(CX - HR - 6, HY - HR - 6, CX + HR + 6, HY + 64, 180, 360, fill=col)


def _arm(p, x0, y0, x1, y1, sk, sleeve):
    p.line([(x0, y0), (x1, y1)], fill=BLACK, width=26)
    p.line([(x0, y0), (x1, y1)], fill=sleeve, width=16)
    p.circle(x1, y1, 19, fill=sk)


def character(kind="girl", expr="smile", pose="down", flip=False):
    c = CAST.get(kind, CAST["girl"])
    sk, col, acc, shirt = SKIN[c["skin"]], HAIR[c["hc"]], c["acc"], c["shirt"]
    sl, sr = (CX - 50, 400), (CX + 50, 400)
    hands = {
        "down": ((CX - 74, 470), (CX + 74, 470)),
        "wave": ((CX - 74, 470), (CX + 110, 330)),
        "point": ((CX - 74, 470), (CX + 130, 395)),
        "phone": ((CX - 30, 440), (CX + 26, 430)),
        "up": ((CX - 110, 320), (CX + 110, 320)),
        "think": ((CX - 74, 470), (CX + 40, HY + 108)),
        "hip": ((CX - 70, 452), (CX + 70, 452)),
    }[pose]

    def d(p):
        _back_hair(p, c["hair"], col)
        # legs + shoes
        if "dress" in acc:
            p.poly([(CX - 54, 450), (CX + 54, 450), (CX + 78, 540), (CX - 78, 540)], fill=shirt)
            p.rrect(CX - 34, 536, CX - 10, 612, 10, fill=sk)
            p.rrect(CX + 10, 536, CX + 34, 612, 10, fill=sk)
        else:
            p.rrect(CX - 42, 490, CX - 10, 610, 12, fill=c["pants"])
            p.rrect(CX + 10, 490, CX + 42, 610, 12, fill=c["pants"])
        p.ellipse(CX - 56, 598, CX - 6, 626, fill=BLACK, outline=None)
        p.ellipse(CX + 6, 598, CX + 56, 626, fill=BLACK, outline=None)
        # torso
        p.rrect(CX - 56, 370, CX + 56, 504, 40, fill=shirt)
        if "collar" in acc or "tie" in acc:
            p.poly([(CX - 30, 374), (CX, 402), (CX + 30, 374)], fill=WHITE)
        if "tie" in acc:
            p.poly([(CX - 10, 384), (CX + 10, 384), (CX + 14, 446), (CX, 462), (CX - 14, 446)], fill=RED)
        if "apron" in acc:
            p.rrect(CX - 38, 410, CX + 38, 504, 12, fill=WHITE)
        if "badge" in acc:
            p.poly([(CX + 22, 412), (CX + 40, 418), (CX + 36, 438), (CX + 26, 438), (CX + 18, 418)], fill=YELLOW, width=4)
        # arms
        _arm(p, sl[0], sl[1], hands[0][0], hands[0][1], sk, shirt)
        _arm(p, sr[0], sr[1], hands[1][0], hands[1][1], sk, shirt)
        if pose == "phone":
            p.rrect(CX - 30, 380, CX + 30, 450, 10, fill=(60, 64, 80, 255), width=5)
            p.rect(CX - 22, 390, CX + 22, 438, fill=(150, 200, 240, 255), outline=None)
        # head
        p.circle(CX, HY, HR, fill=sk)
        if "police_cap" not in acc:
            _front_hair(p, c["hair"], col)
        _eyes_mouth(p, expr)
        if "glasses" in acc:
            for s in (-1, 1):
                p.circle(CX + s * 46, HY + 22, 29, fill=None, width=6)
            p.line([(CX - 17, HY + 22), (CX + 17, HY + 22)], width=6)
        if "headband" in acc:
            p.arc(CX - HR + 4, HY - HR + 4, CX + HR - 4, HY + HR - 40, 200, 340, fill=(250, 210, 80, 255), width=16)
        if "police_cap" in acc:
            p.chord(CX - HR - 4, HY - HR - 24, CX + HR + 4, HY + 30, 180, 360, fill=(40, 50, 80, 255))
            p.rrect(CX - HR - 10, HY - 34, CX + HR + 10, HY - 8, 10, fill=(30, 30, 40, 255))
            p.circle(CX, HY - 70, 16, fill=YELLOW, width=4)
        if expr == "worry" or expr == "shock":
            p.ellipse(CX + HR - 20, HY - 60, CX + HR + 4, HY - 26, fill=(140, 200, 250, 255), width=4)
        if expr == "think":
            for i, r in enumerate((10, 14, 20)):
                p.circle(CX + HR - 6 + i * 16, HY - HR + 30 - i * 26, r, fill=WHITE, width=4)
    im = g.sprite(W, H, d)
    if flip:
        from PIL import ImageOps
        im = ImageOps.mirror(im)
    return im


def board_b2(p, x0=70, y0=330, x1=1010, y1=1080):
    """User-chosen board B2: dark wood frame, black slate, 3-colour chalk on the tray."""
    dark, slate = (95, 60, 40, 255), (40, 44, 48, 255)
    p.rect(x0, y0, x1, y1, fill=dark, width=7)
    p.rect(x0 + 25, y0 + 25, x1 - 25, y1 - 25, fill=slate, width=5)
    for cx, cy in ((x0 + 90, y0 + 80), (x1 - 110, y1 - 90)):
        p.circle(cx, cy, 34, fill=(54, 58, 62, 255), outline=None)
    p.rect(x0 + 10, y1 - 8, x1 - 10, y1 + 18, fill=dark, width=5)
    for i, col in enumerate(((240, 240, 235, 255), (250, 220, 110, 255), (255, 170, 180, 255))):
        p.rrect(x0 + 120 + i * 60, y1 - 22, x0 + 165 + i * 60, y1 - 8, 4, fill=col, width=2)
