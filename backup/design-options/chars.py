import math
from PIL import Image
import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE

SKIN = (255, 222, 196, 255)
HAIR = (50, 40, 40, 255)
TEAL = (60, 190, 170, 255)
PURP = (140, 110, 220, 255)
PINK = (250, 150, 180, 255)
ORNG = (250, 160, 70, 255)
CW, CH = 420, 560


def eyes(p, cx, cy, gap=26, r=7, blush=True):
    p.circle(cx - gap, cy, r, fill=BLACK, outline=None)
    p.circle(cx + gap, cy, r, fill=BLACK, outline=None)
    p.circle(cx - gap + 2, cy - 2, r * 0.35, fill=WHITE, outline=None)
    p.circle(cx + gap + 2, cy - 2, r * 0.35, fill=WHITE, outline=None)
    if blush:
        p.ellipse(cx - gap - 22, cy + 12, cx - gap - 2, cy + 24, fill=(255, 160, 170, 200), outline=None)
        p.ellipse(cx + gap + 2, cy + 12, cx + gap + 22, cy + 24, fill=(255, 160, 170, 200), outline=None)


def smile(p, cx, cy, w=22):
    p.arc(cx - w, cy - w * 0.6, cx + w, cy + w * 0.6, 20, 160, width=5)


# 1 original style refreshed: stick limbs, round head, rounded torso
def s1(p):
    cx = 210
    p.line([(cx - 30, 390), (cx - 40, 500)], width=8); p.line([(cx + 30, 390), (cx + 40, 500)], width=8)
    p.rrect(cx - 60, 230, cx + 60, 400, 30, fill=TEAL)
    p.line([(cx - 60, 260), (cx - 110, 360)], width=8); p.line([(cx + 60, 260), (cx + 120, 180)], width=8)
    p.circle(cx, 160, 78, fill=SKIN)
    p.chord(cx - 82, 76, cx + 82, 200, 180, 360, fill=HAIR)
    eyes(p, cx, 170); smile(p, cx, 196)


# 2 chibi: giant head, tiny body
def s2(p):
    cx = 210
    p.rrect(cx - 50, 360, cx + 50, 470, 40, fill=PINK)
    p.rrect(cx - 40, 460, cx - 12, 510, 12, fill=BLACK, outline=None); p.rrect(cx + 12, 460, cx + 40, 510, 12, fill=BLACK, outline=None)
    p.circle(cx - 66, 410, 20, fill=SKIN); p.circle(cx + 66, 410, 20, fill=SKIN)
    p.circle(cx, 220, 140, fill=SKIN)
    p.chord(cx - 146, 74, cx + 146, 270, 180, 360, fill=(120, 70, 50, 255))
    p.circle(cx + 110, 120, 34, fill=(120, 70, 50, 255))
    eyes(p, cx, 240, gap=50, r=14); smile(p, cx, 290, 26)


# 3 bean: bean-shaped body, no neck, stubby limbs
def s3(p):
    cx = 210
    p.ellipse(cx - 30 - 40, 470, cx - 30 + 20, 505, fill=BLACK, outline=None)
    p.ellipse(cx + 10, 470, cx + 70, 505, fill=BLACK, outline=None)
    p.rrect(cx - 105, 110, cx + 105, 490, 105, fill=ORNG)
    p.circle(cx - 120, 330, 24, fill=ORNG); p.circle(cx + 120, 300, 24, fill=ORNG)
    eyes(p, cx, 230, gap=34, r=12); smile(p, cx, 275, 26)
    p.line([(cx - 20, 110), (cx - 10, 70)], width=7); p.circle(cx - 8, 64, 10, fill=GREEN)


# 4 block: box-shaped head and body (toy-like)
def s4(p):
    cx = 210
    p.rect(cx - 40, 420, cx - 10, 510, fill=(70, 80, 110, 255)); p.rect(cx + 10, 420, cx + 40, 510, fill=(70, 80, 110, 255))
    p.rect(cx - 70, 260, cx + 70, 430, fill=BLUE)
    p.rect(cx - 100, 270, cx - 70, 380, fill=SKIN); p.rect(cx + 70, 270, cx + 100, 380, fill=SKIN)
    p.rrect(cx - 90, 90, cx + 90, 260, 18, fill=SKIN)
    p.rect(cx - 90, 90, cx + 90, 130, fill=HAIR)
    p.rect(cx - 45, 160, cx - 25, 185, fill=BLACK, outline=None); p.rect(cx + 25, 160, cx + 45, 185, fill=BLACK, outline=None)
    p.line([(cx - 25, 220), (cx + 25, 220)], width=6)


# 5 piggy bank mascot (finance)
def s5(p):
    cx = 210
    p.rrect(cx - 80, 440, cx - 40, 510, 12, fill=PINK); p.rrect(cx + 40, 440, cx + 80, 510, 12, fill=PINK)
    p.ellipse(cx - 150, 170, cx + 150, 470, fill=PINK)
    p.poly([(cx - 110, 200), (cx - 80, 130), (cx - 50, 190)], fill=PINK)
    p.poly([(cx + 50, 190), (cx + 80, 130), (cx + 110, 200)], fill=PINK)
    p.rrect(cx - 40, 175, cx + 40, 192, 6, fill=BLACK, outline=None)
    p.ellipse(cx - 50, 300, cx + 50, 370, fill=(245, 120, 150, 255))
    p.circle(cx - 18, 335, 8, fill=BLACK, outline=None); p.circle(cx + 18, 335, 8, fill=BLACK, outline=None)
    eyes(p, cx, 260, gap=60, r=12, blush=False)
    p.circle(cx + 150, 380, 30, fill=YELLOW); p.text(cx + 150, 382, "฿", 34)


# 6 coin character
def s6(p):
    cx = 210
    p.line([(cx - 40, 420), (cx - 50, 505)], width=9); p.line([(cx + 40, 420), (cx + 50, 505)], width=9)
    p.line([(cx - 130, 280), (cx - 180, 220)], width=9); p.line([(cx + 130, 280), (cx + 180, 340)], width=9)
    p.circle(cx, 280, 150, fill=(245, 200, 60, 255))
    p.circle(cx, 280, 118, fill=None, outline=(200, 150, 40, 255), width=8)
    eyes(p, cx, 260, gap=40, r=13); smile(p, cx, 310, 30)
    p.text(cx, 365, "฿", 48, fill=(200, 150, 40, 255))


# 7 chubby cat
def s7(p):
    cx = 210
    p.arc(cx + 60, 330, cx + 190, 470, 270, 90, fill=(120, 120, 130, 255), width=18)
    p.ellipse(cx - 120, 280, cx + 120, 510, fill=(170, 170, 180, 255))
    p.ellipse(cx - 60, 350, cx + 60, 480, fill=(240, 236, 228, 255), outline=None)
    p.ellipse(cx - 90, 480, cx - 30, 510, fill=(170, 170, 180, 255)); p.ellipse(cx + 30, 480, cx + 90, 510, fill=(170, 170, 180, 255))
    p.circle(cx, 210, 110, fill=(170, 170, 180, 255))
    p.poly([(cx - 100, 160), (cx - 90, 70), (cx - 30, 120)], fill=(170, 170, 180, 255))
    p.poly([(cx + 30, 120), (cx + 90, 70), (cx + 100, 160)], fill=(170, 170, 180, 255))
    eyes(p, cx, 210, gap=40, r=12)
    p.poly([(cx - 10, 240), (cx + 10, 240), (cx, 252)], fill=PINK, outline=None)
    for s_ in (-1, 1):
        for dy in (0, 16):
            p.line([(cx + s_ * 50, 250 + dy), (cx + s_ * 110, 244 + dy * 1.4)], width=3)


# 8 proportioned flat-design person
def s8(p):
    cx = 210
    p.rrect(cx - 34, 340, cx - 6, 520, 12, fill=(60, 70, 100, 255)); p.rrect(cx + 6, 340, cx + 34, 520, 12, fill=(60, 70, 100, 255))
    p.rrect(cx - 55, 180, cx + 55, 360, 26, fill=(240, 120, 90, 255))
    p.rrect(cx - 80, 190, cx - 52, 340, 14, fill=(240, 120, 90, 255)); p.rrect(cx + 52, 190, cx + 80, 340, 14, fill=(240, 120, 90, 255))
    p.rect(cx - 14, 150, cx + 14, 185, fill=SKIN)
    p.ellipse(cx - 48, 60, cx + 48, 165, fill=SKIN)
    p.chord(cx - 52, 52, cx + 52, 130, 180, 360, fill=HAIR)
    p.circle(cx - 18, 112, 5, fill=BLACK, outline=None); p.circle(cx + 18, 112, 5, fill=BLACK, outline=None)
    p.arc(cx - 14, 125, cx + 14, 145, 20, 160, width=4)


# 9 minimal line-art (white fill, thick line, pastel accent)
def s9(p):
    cx = 210
    p.line([(cx, 260), (cx, 400)], width=10)
    p.line([(cx, 400), (cx - 60, 510)], width=10); p.line([(cx, 400), (cx + 60, 510)], width=10)
    p.line([(cx, 290), (cx - 90, 360)], width=10); p.line([(cx, 290), (cx + 90, 220)], width=10)
    p.circle(cx, 170, 90, fill=WHITE, width=10)
    p.circle(cx + 90, 220, 26, fill=(255, 220, 120, 255), width=6)
    p.circle(cx - 30, 170, 8, fill=BLACK, outline=None); p.circle(cx + 30, 170, 8, fill=BLACK, outline=None)
    p.arc(cx - 26, 180, cx + 26, 220, 20, 160, width=6)


# 10 gumdrop blob, no limbs
def s10(p):
    cx = 210
    p.ellipse(cx - 140, 470, cx + 140, 515, fill=(0, 0, 0, 40), outline=None)
    p.rrect(cx - 150, 150, cx + 150, 495, 140, fill=(120, 200, 240, 255))
    p.ellipse(cx - 100, 180, cx - 50, 230, fill=(255, 255, 255, 150), outline=None)
    eyes(p, cx, 330, gap=44, r=16); smile(p, cx, 385, 30)


STYLES = [(s1, "1. แบบเดิม ปรับให้สดขึ้น", "หัวกลม แขนขาเส้น"),
          (s2, "2. ชิบิหัวโต", "หัวใหญ่ ตัวจิ๋ว น่ารัก"),
          (s3, "3. ตัวถั่ว", "ตัวกลมยาว แขนขาสั้น"),
          (s4, "4. ตัวต่อเหลี่ยม", "หัวและตัวเป็นบล็อก"),
          (s5, "5. หมูออมสิน", "มาสคอตธีมเก็บเงิน"),
          (s6, "6. เหรียญมีชีวิต", "มาสคอตธีมเงิน"),
          (s7, "7. แมวอ้วน", "สัตว์ อบอุ่น เป็นกันเอง"),
          (s8, "8. คนสัดส่วนจริง", "แฟลตดีไซน์ ดูโต"),
          (s9, "9. ลายเส้นมินิมอล", "ขาว-ดำ แต้มสีพาสเทล"),
          (s10, "10. ก้อนเยลลี่", "ไม่มีแขนขา หน้าใหญ่")]


def main():
    cols, rows, cell_w, cell_h = 5, 2, 440, 720
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h + 120), (246, 240, 228))
    title = g.label_text("เลือกแนวตัวละคร (1–10)", 72, fill=BLACK)
    sheet.paste(title, ((sheet.width - title.width) // 2, 24), title)
    for i, (fn, name, sub) in enumerate(STYLES):
        x0, y0 = (i % cols) * cell_w, 120 + (i // cols) * cell_h
        card = g.sprite(cell_w - 20, cell_h - 20, lambda p: p.rrect(4, 4, cell_w - 24, cell_h - 24, 30, fill=WHITE, width=5))
        sheet.paste(card, (x0 + 10, y0 + 10), card)
        ch_ = g.sprite(CW, CH, fn)
        sheet.paste(ch_, (x0 + 10, y0 + 30), ch_)
        n = g.label_text(name, 40, fill=BLACK)
        sub_ = g.label_text(sub, 30, fill=(110, 110, 120, 255), weight="Medium")
        sheet.paste(n, (x0 + (cell_w - n.width) // 2, y0 + 590), n)
        sheet.paste(sub_, (x0 + (cell_w - sub_.width) // 2, y0 + 645), sub_)
    sheet.save("character-options.png")
    print(sheet.size)


main()
