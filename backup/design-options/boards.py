from PIL import Image
import gfx as g
from gfx import BLACK, WHITE, YELLOW, RED, GREEN, BLUE

W_, H_ = 400, 360
WOOD = (150, 100, 60, 255); DARKW = (95, 60, 40, 255)
GBOARD = (47, 93, 80, 255); SLATE = (40, 44, 48, 255); NAVYB = (30, 45, 80, 255)
CHALK = (235, 240, 235, 255); CY = (250, 220, 110, 255); CP = (255, 170, 180, 255)


def chalk_text(p, cx, cy, s=1.0, col2=CY):
    p.text(cx, cy - 34 * s, "ดอก 19%", int(34 * s), fill=CHALK)
    p.text(cx, cy + 14 * s, "= ฿31,962", int(44 * s), fill=col2)
    p.line([(cx - 90 * s, cy + 50 * s), (cx + 90 * s, cy + 50 * s)], fill=(235, 240, 235, 140), width=3)


def b1(p):  # classic wood + green
    p.rect(20, 30, 380, 270, fill=WOOD, width=6); p.rect(36, 46, 364, 254, fill=GBOARD, width=4)
    p.rect(120, 266, 280, 280, fill=WOOD, width=4); p.rrect(140, 258, 160, 266, 3, fill=WHITE, width=2)
    chalk_text(p, 200, 150)


def b2(p):  # black slate, dark wood
    p.rect(20, 30, 380, 270, fill=DARKW, width=6); p.rect(38, 48, 362, 252, fill=SLATE, width=4)
    for x, y in ((60, 70), (330, 230)):
        p.circle(x, y, 18, fill=(58, 62, 66, 255), outline=None)
    p.rect(30, 268, 370, 284, fill=DARKW, width=4)
    for i, col in enumerate((WHITE, CY, CP)):
        p.rrect(60 + i * 34, 260, 86 + i * 34, 268, 3, fill=col, width=2)
    chalk_text(p, 200, 150, col2=CP)


def b3(p):  # easel A-frame
    p.line([(120, 40), (60, 350)], fill=WOOD, width=14); p.line([(280, 40), (340, 350)], fill=WOOD, width=14)
    p.line([(200, 20), (200, 350)], fill=DARKW, width=12)
    p.rect(50, 50, 350, 270, fill=WOOD, width=6); p.rect(64, 64, 336, 256, fill=GBOARD, width=4)
    p.rect(40, 268, 360, 284, fill=WOOD, width=4)
    chalk_text(p, 200, 160)


def b4(p):  # silver metal rounded, navy board
    p.rrect(20, 30, 380, 270, 30, fill=(200, 205, 215, 255), width=6)
    p.rrect(38, 48, 362, 252, 20, fill=NAVYB, width=4)
    for x, y in ((34, 44), (366, 44), (34, 256), (366, 256)):
        p.circle(x, y, 7, fill=(150, 155, 165, 255), width=3)
    chalk_text(p, 200, 150)


def b5(p):  # hanging by rope from a nail (cafe-sign style)
    p.circle(200, 18, 8, fill=(120, 120, 130, 255), width=3)
    p.line([(200, 18), (90, 80)], fill=(170, 130, 80, 255), width=5); p.line([(200, 18), (310, 80)], fill=(170, 130, 80, 255), width=5)
    p.rrect(40, 76, 360, 300, 18, fill=WOOD, width=6); p.rrect(56, 92, 344, 284, 12, fill=SLATE, width=4)
    p.circle(90, 80, 7, fill=YELLOW, width=3); p.circle(310, 80, 7, fill=YELLOW, width=3)
    chalk_text(p, 200, 190, 0.9)


def b6(p):  # double panel (compare A | B)
    p.rect(14, 40, 386, 270, fill=WOOD, width=6)
    p.rect(28, 54, 196, 256, fill=GBOARD, width=4); p.rect(204, 54, 372, 256, fill=GBOARD, width=4)
    p.text(112, 90, "A", 46, fill=CY); p.text(288, 90, "B", 46, fill=CP)
    p.text(112, 170, "฿31,962", 34, fill=CHALK); p.text(288, 170, "฿57,000", 34, fill=CHALK)
    p.rect(110, 266, 290, 280, fill=WOOD, width=4)


def b7(p):  # pastel frame with pins and sticky notes
    p.rrect(20, 30, 380, 270, 26, fill=(250, 190, 200, 255), width=6)
    p.rrect(40, 50, 360, 250, 16, fill=GBOARD, width=4)
    p.rect(300, 56, 352, 106, fill=(255, 240, 140, 255), width=3)
    p.rect(50, 200, 100, 244, fill=(170, 220, 250, 255), width=3)
    for x, y in ((326, 60), (74, 204)):
        p.circle(x, y, 7, fill=RED, width=2)
    chalk_text(p, 200, 150)


def b8(p):  # school board with ruler + set square + colourful chalk
    p.rect(20, 30, 380, 270, fill=WOOD, width=6); p.rect(36, 46, 364, 254, fill=GBOARD, width=4)
    p.rect(30, 268, 370, 284, fill=WOOD, width=4)
    p.rect(250, 258, 360, 268, fill=(250, 210, 120, 255), width=3)
    for k in range(8):
        p.line([(256 + k * 13, 258), (256 + k * 13, 263)], width=2)
    p.poly([(50, 250), (110, 250), (50, 190)], fill=None, outline=(250, 220, 110, 255), width=5)
    for i, col in enumerate((WHITE, CY, CP, (150, 220, 255, 255))):
        p.rrect(140 + i * 26, 260, 160 + i * 26, 268, 3, fill=col, width=2)
    chalk_text(p, 210, 140)


def b9(p):  # marquee bulbs around the frame (show-style)
    p.rrect(16, 26, 384, 274, 18, fill=(200, 60, 60, 255), width=6)
    p.rect(42, 52, 358, 248, fill=SLATE, width=4)
    for x in range(36, 380, 34):
        p.circle(x, 39, 7, fill=YELLOW, width=2); p.circle(x, 261, 7, fill=YELLOW, width=2)
    for y in range(72, 240, 34):
        p.circle(29, y, 7, fill=YELLOW, width=2); p.circle(371, y, 7, fill=YELLOW, width=2)
    chalk_text(p, 200, 150)


def b10(p):  # rolling stand board
    p.rect(30, 20, 370, 240, fill=(200, 205, 215, 255), width=6); p.rect(44, 34, 356, 226, fill=GBOARD, width=4)
    p.line([(70, 240), (70, 320)], fill=(150, 155, 165, 255), width=12); p.line([(330, 240), (330, 320)], fill=(150, 155, 165, 255), width=12)
    p.line([(40, 320), (100, 320)], fill=(150, 155, 165, 255), width=12); p.line([(300, 320), (360, 320)], fill=(150, 155, 165, 255), width=12)
    for x in (44, 96, 304, 356):
        p.circle(x, 336, 12, fill=BLACK, outline=None)
    chalk_text(p, 200, 130)


BOARDS = [(b1, "B1 คลาสสิก กรอบไม้ กระดานเขียว"), (b2, "B2 กระดานดำ กรอบไม้เข้ม"), (b3, "B3 กระดานบนขาตั้ง"),
          (b4, "B4 กรอบโลหะ มุมมน สีกรมท่า"), (b5, "B5 แขวนเชือก แบบป้ายคาเฟ่"), (b6, "B6 กระดานสองบาน (เทียบ A/B)"),
          (b7, "B7 กรอบพาสเทล + โน้ตแปะ"), (b8, "B8 ห้องเรียน ไม้บรรทัด ชอล์กสี"), (b9, "B9 ไฟรอบกรอบ แบบป้ายโชว์"),
          (b10, "B10 กระดานล้อเลื่อน")]


def main():
    cols, cw, chh = 5, 440, 460
    sheet = Image.new("RGB", (cols * cw, 2 * chh + 120), (246, 240, 228))
    t = g.label_text("แบบกระดาน 10 แบบ (B1–B10)", 68, fill=BLACK)
    sheet.paste(t, ((sheet.width - t.width) // 2, 26), t)
    for i, (fn, name) in enumerate(BOARDS):
        x0, y0 = (i % cols) * cw, 120 + (i // cols) * chh
        card = g.sprite(cw - 20, chh - 20, lambda p: p.rrect(4, 4, cw - 24, chh - 24, 30, fill=WHITE, width=5))
        sheet.paste(card, (x0 + 10, y0 + 10), card)
        im = g.sprite(W_, H_, fn)
        sheet.paste(im, (x0 + 20, y0 + 20), im)
        lab = g.label_text(name, 27, fill=BLACK)
        sheet.paste(lab, (x0 + (cw - lab.width) // 2, y0 + 395), lab)
    sheet.save("board-options.png")
    print(sheet.size)


main()
