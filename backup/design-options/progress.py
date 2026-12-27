import sys, math
sys.path.insert(0, "/projects/sandbox/skill-one/tr/pipeline")
from PIL import Image
import gfx as g, chibi
from gfx import BLACK, WHITE, YELLOW, RED, GREEN

BG = (246, 240, 228)
F = 0.6  # sample progress
Y_ = (250, 200, 40, 255); GREY = (200, 200, 205, 255); DARK = (40, 44, 48, 255)


def p1(p):  # thin full-width line
    p.rect(20, 76, 780, 84, fill=(0, 0, 0, 60), outline=None)
    p.rect(20, 76, 20 + 760 * F, 84, fill=Y_, outline=None)


def p2(p):  # chunky rounded with percent
    p.rrect(20, 50, 780, 110, 30, fill=GREY, width=5)
    p.rrect(20, 50, 20 + 760 * F, 110, 30, fill=Y_, width=5)
    p.text(400, 80, f"{int(F * 100)}%", 34, fill=BLACK)


def p3(p):  # A4 runs along the line
    p.line([(30, 110), (770, 110)], fill=GREY, width=12)
    p.line([(30, 110), (30 + 740 * F, 110)], fill=Y_, width=12)
    p.poly([(770, 60), (770, 100), (800, 80)], fill=RED, width=3); p.line([(770, 60), (770, 118)], width=5)


def p4(p):  # segmented chapters
    segs = [0.12, 0.2, 0.2, 0.2, 0.14, 0.14]
    x = 20; done = F
    for i, w in enumerate(segs):
        ww = 760 * w - 10
        p.rrect(x, 60, x + ww, 96, 12, fill=GREY, width=4)
        fill = min(1, max(0, (done - sum(segs[:i])) / w))
        if fill > 0:
            p.rrect(x, 60, x + max(24, ww * fill), 96, 12, fill=Y_, width=4)
        p.text(x + ww / 2, 122, ["Hook", "1", "2", "3", "ทางออก", "สรุป"][i], 26, fill=BLACK)
        x += ww + 10


def p5(p):  # dots per scene
    n = 9
    for i in range(n):
        x = 60 + i * 85
        on = i < round(n * F)
        p.circle(x, 80, 20 if i == round(n * F) - 1 else 14, fill=Y_ if on else GREY, width=4)


def p6(p):  # coins filling a slot
    n = 12
    for i in range(n):
        x = 50 + i * 62
        if i < n * F:
            p.circle(x, 80, 26, fill=(245, 200, 60, 255), width=4); p.text(x, 82, "฿", 26, fill=BLACK)
        else:
            p.circle(x, 80, 26, fill=None, outline=GREY, width=4)


def p7(p):  # circular ring
    p.circle(400, 80, 60, fill=WHITE, outline=GREY, width=14)
    p.arc(340, 20, 460, 140, -90, -90 + 360 * F, fill=Y_, width=14)
    p.text(400, 82, f"{int(F * 100)}%", 32, fill=BLACK)


def p8(p):  # chalk line on a slate strip
    p.rrect(20, 40, 780, 120, 16, fill=DARK, width=5)
    pts = [(50 + k * 10, 80 + 4 * math.sin(k * 1.3)) for k in range(int(70 * F))]
    p.line(pts, fill=(240, 240, 235, 255), width=10)
    p.rrect(50 + 700 * F, 70, 90 + 700 * F, 90, 5, fill=(250, 220, 110, 255), width=2)


def p9(p):  # countdown pill
    p.rrect(250, 40, 550, 120, 40, fill=DARK, width=5)
    p.circle(300, 80, 22, fill=WHITE, width=4); p.line([(300, 80), (300, 66)], width=4); p.line([(300, 80), (310, 86)], width=4)
    p.text(430, 80, "เหลือ 0:32", 38, fill=WHITE)


def p10(p):  # battery
    p.rrect(220, 40, 560, 120, 18, fill=WHITE, width=7)
    p.rect(560, 64, 584, 96, fill=BLACK, outline=None)
    for k in range(5):
        if k < 5 * F:
            p.rrect(234 + k * 64, 54, 290 + k * 64, 106, 8, fill=GREEN, outline=None)


STYLES = [(p1, "P1 เส้นบางเต็มจอ", "เรียบที่สุด ไม่บังภาพ"), (p2, "P2 แถบหนา + เปอร์เซ็นต์", "เห็นชัด รู้ว่าเหลือเท่าไหร่"),
          (p3, "P3 เส้นทางไปธงเส้นชัย", "มีธงปลายทาง ใส่ตัว A4 วิ่งได้"), (p4, "P4 แบ่งช่องตามหัวข้อ", "รู้ว่าอยู่ข้อไหน เหลือกี่ข้อ"),
          (p5, "P5 จุดตามฉาก", "นับฉาก มินิมอล"), (p6, "P6 เหรียญเรียงเติม", "ธีมเงิน เข้ากับช่อง"),
          (p7, "P7 วงแหวนเปอร์เซ็นต์", "เล็ก วางมุมจอได้"), (p8, "P8 เส้นชอล์กบนกระดาน", "เข้ากับกระดาน B2"),
          (p9, "P9 นับถอยหลัง เหลือ 0:32", "บอกเวลาที่เหลือตรงๆ"), (p10, "P10 แบตเตอรี่", "สนุก เข้าใจทันที")]


def sheet_styles():
    cw, chh, cols = 880, 300, 2
    rows = 5
    s = Image.new("RGBA", (cols * cw, rows * chh + 110), BG + (255,))
    t = g.label_text("หลอดสถานะ 10 แบบ (P1–P10)  ตัวอย่างที่ 60%", 60, fill=BLACK)
    s.alpha_composite(t, ((s.width - t.width) // 2, 24))
    for i, (fn, name, sub) in enumerate(STYLES):
        x0, y0 = (i % cols) * cw, 110 + (i // cols) * chh
        card = g.sprite(cw - 20, chh - 20, lambda p: p.rrect(4, 4, cw - 24, chh - 24, 26, fill=WHITE, width=5))
        s.alpha_composite(card, (x0 + 10, y0 + 10))
        im = g.sprite(800, 160, fn)
        s.alpha_composite(im, (x0 + 40, y0 + 30))
        if fn is p3:
            a4 = chibi.character("boy", "happy", "down").resize((68, 132), Image.LANCZOS)
            s.alpha_composite(a4, (int(x0 + 40 + 30 + 740 * F - 34), y0 + 30 + 110 - 128))
        n = g.label_text(name, 36, fill=BLACK); sb = g.label_text(sub, 28, fill=(110, 110, 120, 255), weight="Medium")
        s.alpha_composite(n, (x0 + (cw - n.width) // 2, y0 + 200)); s.alpha_composite(sb, (x0 + (cw - sb.width) // 2, y0 + 244))
    s.convert("RGB").save("progress-styles.png")


def phone(fn_place, label):
    W, H = 1080, 1920

    def d(p):
        p.rect(0, 0, W, H, fill=(240, 234, 222, 255), outline=None)
        p.rect(0, 1180, W, H, fill=(190, 142, 98, 255), outline=None)
        chibi.board_b2(p, 120, 420, 960, 1040)
        p.rrect(300, 1300, 780, 1380, 20, fill=(0, 0, 0, 120), outline=None)
        p.text(540, 1340, "ซับไทย", 44, fill=WHITE)
        # Reels UI zones (approx): right action column + bottom caption area
        p.rect(950, 980, W, 1700, fill=(255, 80, 80, 38), outline=None)
        p.rect(0, 1600, W, H, fill=(255, 80, 80, 38), outline=None)
        p.rect(0, 0, W, 130, fill=(255, 80, 80, 30), outline=None)
        fn_place(p)
    im = g.sprite(W, H, d).resize((300, 533), Image.LANCZOS)
    return im, label


def bar_h(p, x0, x1, y, h=16):
    p.rrect(x0, y, x1, y + h, h / 2, fill=(0, 0, 0, 70), outline=None)
    p.rrect(x0, y, x0 + (x1 - x0) * F, y + h, h / 2, fill=Y_, outline=None)


def bar_v(p, x, y0, y1, w=16):
    p.rrect(x, y0, x + w, y1, w / 2, fill=(0, 0, 0, 70), outline=None)
    p.rrect(x, y0, x + w, y0 + (y1 - y0) * F, w / 2, fill=Y_, outline=None)


PLACES = [
    (lambda p: bar_h(p, 0, 1080, 0, 18), "L1 ขอบบนสุด เต็มความกว้าง"),
    (lambda p: bar_h(p, 60, 1020, 170, 20), "L2 ใต้แถบบนของ Reels"),
    (lambda p: bar_h(p, 120, 960, 390, 18), "L3 ชิดขอบบนกระดาน"),
    (lambda p: bar_h(p, 120, 960, 1060, 18), "L4 ใต้กระดาน (ชิดรางชอล์ก)"),
    (lambda p: bar_h(p, 300, 780, 1255, 16), "L5 เหนือซับไทย สั้นเท่าซับ"),
    (lambda p: bar_h(p, 0, 1080, 1580, 18), "L6 เหนือแคปชัน Reels"),
    (lambda p: bar_v(p, 24, 300, 1500, 18), "L7 ขอบซ้าย แนวตั้ง"),
    (lambda p: [p.circle(980, 220, 54, fill=WHITE, outline=(200, 200, 205, 255), width=12), p.arc(926, 166, 1034, 274, -90, -90 + 360 * F, fill=Y_, width=12)], "L8 วงแหวนมุมขวาบน"),
    (lambda p: [p.rrect(60, 180, 360, 250, 34, fill=(40, 44, 48, 255), width=4), p.text(210, 215, "เหลือ 0:32", 34, fill=WHITE)], "L9 ป้ายเวลามุมซ้ายบน"),
    (lambda p: [bar_h(p, 0, 1080, 0, 14), bar_v(p, 1066, 0, 1920, 14)], "L10 ขอบบน + ขอบขวา ต่อกัน"),
]


def sheet_places():
    cols, cw, chh = 5, 340, 640
    s = Image.new("RGBA", (cols * cw, 2 * chh + 200), BG + (255,))
    t = g.label_text("ตำแหน่งหลอดสถานะ 10 แบบ (L1–L10)", 56, fill=BLACK)
    s.alpha_composite(t, ((s.width - t.width) // 2, 20))
    note = g.label_text("พื้นที่แดงจาง = ส่วนที่ปุ่ม/แคปชันของ Reels มักบัง (ประมาณ)", 30, fill=(200, 60, 60, 255), weight="Medium")
    s.alpha_composite(note, ((s.width - note.width) // 2, 96))
    for i, (fn, label) in enumerate(PLACES):
        im, _ = phone(fn, label)
        x0, y0 = (i % cols) * cw, 160 + (i // cols) * chh
        s.alpha_composite(im, (x0 + 20, y0))
        lab = g.label_text(label, 24, fill=BLACK)
        s.alpha_composite(lab, (x0 + (cw - lab.width) // 2, y0 + 548))
    s.convert("RGB").save("progress-places.png")


sheet_styles(); sheet_places(); print("ok")
