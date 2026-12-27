import sys, math
sys.path.insert(0, "/projects/sandbox/skill-one/tr/pipeline")
from PIL import Image
import gfx as g, chibi
from gfx import BLACK, WHITE

F = 0.6
Y_ = (250, 200, 40, 255); GR = (205, 205, 212, 255); DK = (40, 44, 48, 255)
C, R = 110, 70  # centre & radius inside a 220x220 sprite


def pct(p, col=BLACK, size=34, y=0):
    p.text(C, C + 2 + y, f"{int(F * 100)}%", size, fill=col)


def ring(p, track=GR, prog=Y_, w=14, r=R, bg=WHITE, out=DK):
    if out:
        p.circle(C, C, r + w / 2 + 4, fill=out, outline=None)
    p.circle(C, C, r + w / 2, fill=track, outline=None)
    p.circle(C, C, r - w / 2, fill=bg, outline=None)
    p.pieslice(C - r - w / 2, C - r - w / 2, C + r + w / 2, C + r + w / 2, -90, -90 + 360 * F, fill=prog)
    p.circle(C, C, r - w / 2, fill=bg, outline=None)


def r1(p): ring(p); pct(p)
def r2(p): ring(p, w=26); pct(p, size=30)
def r3(p): ring(p, w=7, out=None); pct(p, size=30)
def r4(p): ring(p, track=(80, 84, 92, 255), bg=DK, out=None); pct(p, col=WHITE)


def r5(p):  # ticks
    p.circle(C, C, R + 14, fill=WHITE, width=4)
    n = 24
    for i in range(n):
        a = math.radians(-90 + i * 360 / n)
        col = Y_ if i < n * F else GR
        p.line([(C + (R - 8) * math.cos(a), C + (R - 8) * math.sin(a)), (C + (R + 8) * math.cos(a), C + (R + 8) * math.sin(a))], fill=col, width=7)
    pct(p, size=30)


def r6(p):  # 10 segments
    p.circle(C, C, R + 16, fill=WHITE, width=4)
    for i in range(10):
        col = Y_ if i < 10 * F else GR
        p.arc(C - R, C - R, C + R, C + R, -90 + i * 36 + 3, -90 + (i + 1) * 36 - 3, fill=col, width=16)
    pct(p, size=30)


def r7(p):  # coin
    ring(p, prog=(245, 190, 40, 255), bg=(250, 215, 90, 255))
    p.circle(C, C, R - 16, fill=None, outline=(205, 150, 40, 255), width=4)
    p.text(C, C - 14, "฿", 34, fill=(160, 110, 30, 255)); p.text(C, C + 24, f"{int(F * 100)}%", 26, fill=BLACK)


def r8(p):  # clock
    ring(p, w=10)
    for i in range(12):
        a = math.radians(i * 30)
        p.circle(C + (R - 20) * math.cos(a), C + (R - 20) * math.sin(a), 3, fill=DK, outline=None)
    a = math.radians(-90 + 360 * F)
    p.line([(C, C), (C + 40 * math.cos(a), C + 40 * math.sin(a))], fill=(230, 70, 70, 255), width=7)
    p.circle(C, C, 7, fill=DK, outline=None)


def r9(p):  # A4 face inside — composited later
    ring(p)


def r10(p):  # filled pie
    p.circle(C, C, R + 10, fill=WHITE, width=6)
    p.pieslice(C - R, C - R, C + R, C + R, -90, -90 + 360 * F, fill=Y_)
    p.circle(C, C, R + 10, fill=None, width=6)


def r11(p):  # double ring
    ring(p, r=R + 6, w=12)
    p.circle(C, C, R - 20, fill=(150, 200, 240, 255), outline=None)
    p.pieslice(C - R + 20, C - R + 20, C + R - 20, C + R - 20, -90, -90 + 360 * 0.4, fill=(90, 140, 210, 255))
    p.circle(C, C, R - 34, fill=WHITE, outline=None)
    p.text(C, C + 2, "ข้อ 2", 24, fill=BLACK)


def r12(p): ring(p); p.text(C, C - 12, "เหลือ", 22, fill=(110, 110, 120, 255), weight="SemiBold"); p.text(C, C + 16, "0:32", 32, fill=BLACK)


def r13(p):  # chalk on slate
    p.circle(C, C, R + 20, fill=DK, outline=(95, 60, 40, 255), width=8)
    p.arc(C - R, C - R, C + R, C + R, -90, -90 + 360 * F, fill=(240, 240, 235, 255), width=10)
    p.text(C, C + 2, f"{int(F * 100)}%", 32, fill=(250, 220, 110, 255))


def r14(p):  # traffic colour (green -> red as time runs out)
    col = (90, 190, 120, 255) if F < 0.5 else ((250, 170, 50, 255) if F < 0.8 else (230, 80, 80, 255))
    ring(p, prog=col); pct(p)


def r15(p):  # knob at the end
    ring(p, w=12)
    a = math.radians(-90 + 360 * F)
    p.circle(C + R * math.cos(a), C + R * math.sin(a), 13, fill=WHITE, outline=Y_, width=6)
    pct(p, size=30)


def r16(p):  # glow
    for k in range(6):
        p.circle(C, C, R + 26 - k * 3, fill=(250, 210, 80, 30 + k * 10), outline=None)
    ring(p, out=None); pct(p)


def r17(p):  # semicircle gauge
    p.chord(C - R - 16, C - R - 16 + 20, C + R + 16, C + R + 16 + 20, 180, 360, fill=WHITE, width=5)
    p.arc(C - R, C - R + 20, C + R, C + R + 20, 180, 360, fill=GR, width=16)
    p.arc(C - R, C - R + 20, C + R, C + R + 20, 180, 180 + 180 * F, fill=Y_, width=16)
    a = math.radians(180 + 180 * F)
    p.line([(C, C + 20), (C + 50 * math.cos(a), C + 20 + 50 * math.sin(a))], fill=(230, 70, 70, 255), width=6)
    p.rrect(C - 40, C + 30, C + 40, C + 62, 14, fill=WHITE, width=3)
    p.text(C, C + 46, f"{int(F * 100)}%", 26, fill=BLACK)


def r18(p):  # rounded-square ring, progress traced along the square path
    sz = R + 6
    p.rrect(C - sz - 9, C - sz - 9, C + sz + 9, C + sz + 9, 34, fill=DK, outline=None)
    p.rrect(C - sz - 5, C - sz - 5, C + sz + 5, C + sz + 5, 30, fill=GR, outline=None)
    p.rrect(C - sz + 9, C - sz + 9, C + sz - 9, C + sz - 9, 20, fill=WHITE, outline=None)
    pts = [(C, C - sz), (C + sz, C - sz), (C + sz, C + sz), (C - sz, C + sz), (C - sz, C - sz), (C, C - sz)]
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(5)]
    left = F * sum(seg); path = [pts[0]]
    for i in range(5):
        if left <= 0:
            break
        f = min(1, left / seg[i])
        path.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
        left -= seg[i]
    p.line(path, fill=Y_, width=14)
    pct(p)


def r19(p):  # scene dots around
    p.circle(C, C, R + 18, fill=WHITE, width=4)
    n = 9
    for i in range(n):
        a = math.radians(-90 + i * 360 / n)
        on = i < round(n * F)
        p.circle(C + R * math.cos(a), C + R * math.sin(a), 11 if on else 8, fill=Y_ if on else GR, width=3)
    pct(p, size=30)


def r20(p):  # ring + money bag icon
    ring(p, prog=(90, 190, 120, 255))
    p.ellipse(C - 28, C - 14, C + 28, C + 36, fill=(240, 200, 120, 255), width=4)
    p.rrect(C - 12, C - 30, C + 12, C - 12, 6, fill=(240, 200, 120, 255), width=4)
    p.text(C, C + 12, "฿", 26, fill=BLACK)


ITEMS = [(r1, "R1 แบบปัจจุบัน"), (r2, "R2 วงหนา"), (r3, "R3 วงบาง ไม่มีขอบ"), (r4, "R4 วงมืด ตัวเลขขาว"),
         (r5, "R5 ขีดรอบวง"), (r6, "R6 แบ่ง 10 ช่อง"), (r7, "R7 เหรียญทอง"), (r8, "R8 หน้าปัดนาฬิกา"),
         (r9, "R9 หน้า A4 ตรงกลาง"), (r10, "R10 พายเติมเต็ม"), (r11, "R11 สองชั้น (คลิป/ข้อ)"), (r12, "R12 บอกเวลาที่เหลือ"),
         (r13, "R13 ชอล์กบนกระดาน"), (r14, "R14 สีเปลี่ยนตามเวลา"), (r15, "R15 มีปุ่มหัววง"), (r16, "R16 วงเรืองแสง"),
         (r17, "R17 มาตรวัดครึ่งวง"), (r18, "R18 สี่เหลี่ยมมุมมน"), (r19, "R19 จุดตามฉาก"), (r20, "R20 ถุงเงินตรงกลาง")]


def main():
    cols, cw, chh = 5, 360, 400
    rows = 4
    s = Image.new("RGBA", (cols * cw, rows * chh + 110), (246, 240, 228, 255))
    t = g.label_text("วงแหวนสถานะ 20 แบบ (R1–R20)  ตัวอย่างที่ 60%  ซ้าย=พื้นสว่าง ขวา=พื้นมืด", 44, fill=BLACK)
    s.alpha_composite(t, ((s.width - t.width) // 2, 30))
    a4 = chibi.character("boy", "happy", "down").crop((30, 110, 310, 390)).resize((84, 84), Image.LANCZOS)
    for i, (fn, name) in enumerate(ITEMS):
        x0, y0 = (i % cols) * cw, 110 + (i // cols) * chh
        card = g.sprite(cw - 20, chh - 20, lambda p: p.rrect(4, 4, cw - 24, chh - 24, 26, fill=WHITE, width=5))
        s.alpha_composite(card, (x0 + 10, y0 + 10))
        for k, bgc in enumerate(((240, 234, 222, 255), (30, 34, 50, 255))):
            tile = Image.new("RGBA", (160, 160), bgc)
            im = g.sprite(220, 220, fn).resize((150, 150), Image.LANCZOS)
            tile.alpha_composite(im, (5, 5))
            if fn is r9:
                tile.alpha_composite(a4.resize((64, 64), Image.LANCZOS), (48, 46))
            s.alpha_composite(tile, (x0 + 22 + k * 158, y0 + 40))
        lab = g.label_text(name, 30, fill=BLACK)
        s.alpha_composite(lab, (x0 + (cw - lab.width) // 2, y0 + 250))
    s.convert("RGB").save("ring-options.png")
    print(s.size)


main()
