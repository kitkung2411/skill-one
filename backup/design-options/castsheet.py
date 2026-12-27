import sys; sys.path.insert(0, "/projects/sandbox/skill-one/tr/pipeline")
from PIL import Image
import gfx as g, chibi
from gfx import BLACK, WHITE

BG = (246, 240, 228)
def row(title, items, scale=0.55):
    cells = []
    for lab, im in items:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        c = Image.new("RGBA", (220, 420), BG + (255,))
        c.alpha_composite(im, ((220 - im.width) // 2, 10))
        t = g.label_text(lab, 28, fill=BLACK)
        c.alpha_composite(t, ((220 - t.width) // 2, 380))
        cells.append(c)
    w = 220 * len(cells)
    r = Image.new("RGBA", (max(w, 2000), 480), BG + (255,))
    tt = g.label_text(title, 40, fill=BLACK)
    r.alpha_composite(tt, (20, 6))
    for i, c in enumerate(cells):
        r.alpha_composite(c, (i * 220, 60))
    return r

exprs = ["smile", "happy", "wink", "grin", "worry", "shock", "angry", "think"]
poses = ["down", "wave", "point", "phone", "up", "think", "hip"]
names_e = ["ยิ้ม", "ดีใจ", "ขยิบตา", "ยิ้มกว้าง", "กังวล", "ตกใจ", "โกรธ", "คิด"]
names_p = ["ยืนปกติ", "โบกมือ", "ชี้", "ถือมือถือ", "ชูมือ", "ครุ่นคิด", "เท้าเอว"]
cast = ["boy", "girl", "grandma", "uncle", "officer", "police", "vendor", "student", "kid"]
names_c = ["A4 ตัวหลัก", "สาวออฟฟิศ", "คุณยาย", "คุณลุง", "พนักงานแบงก์", "ตำรวจ", "แม่ค้า", "นักเรียน", "เด็ก"]
r1 = row("ตัวหลัก A4: สีหน้า", [(n, chibi.character("boy", e, "down")) for n, e in zip(names_e, exprs)])
r2 = row("ตัวหลัก A4: ท่าทาง", [(n, chibi.character("boy", "smile", pz)) for n, pz in zip(names_p, poses)])
r3 = row("ตัวประกอบ (สไตล์ชิบิ ใช้ตามสถานการณ์)", [(n, chibi.character(k, "smile", "down")) for n, k in zip(names_c, cast)])

# sample scene: room + board B2 + main character
def room(p):
    p.rect(0, 0, 1080, 1180, fill=(240, 234, 222, 255), outline=None)
    p.rect(0, 1180, 1080, 1920, fill=(190, 142, 98, 255), outline=None)
    p.line([(0, 1180), (1080, 1180)], width=6)
    chibi.board_b2(p)
    p.text(540, 560, "ดอก 19%", 70, fill=(240, 240, 235, 255))
    p.text(540, 700, "= ฿31,962", 110, fill=(250, 220, 110, 255))
    p.text(540, 830, "(ตัวอย่างข้อความบนกระดาน B2)", 40, fill=(200, 205, 200, 255), weight="Medium")
scene = g.canvas(room, size=(1080, 1920))
ch = chibi.character("boy", "smile", "point").resize((238, 462), Image.LANCZOS)
scene.alpha_composite(ch, (40, 1240 - 231))
scene = scene.resize((540, 960), Image.LANCZOS)

H = r1.height * 3 + 40
sheet = Image.new("RGBA", (r1.width + 600, max(H, 1020)), BG + (255,))
sheet.alpha_composite(r1, (0, 0)); sheet.alpha_composite(r2, (0, r1.height)); sheet.alpha_composite(r3, (0, 2 * r1.height))
sheet.alpha_composite(scene, (r1.width + 30, 30))
t = g.label_text("ตัวอย่างฉาก", 36, fill=BLACK); sheet.alpha_composite(t, (r1.width + 30 + (540 - t.width) // 2, 995))
sheet.convert("RGB").save("/projects/sandbox/.work/char-design/cast-preview.png")
print(sheet.size)
