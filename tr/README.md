# tr: ชุดสำรองสำหรับเริ่ม session ใหม่

โฟลเดอร์นี้มีทุกอย่างที่ต้องใช้ทำคลิปแอนิเมชันแนวตั้งสไตล์เดิมต่อใน session ใหม่: skill, การตั้งค่า, ระบบออกแบบ, โค้ด render และไฟล์ของคลิปที่ทำไปแล้ว

## มีอะไรบ้าง

| ไฟล์ | เนื้อหา |
|---|---|
| `skills/style-skill/SKILL.md` | คู่มือสไตล์จากการวิเคราะห์ช่อง TikTok @runhope1 (โครงสคริปต์ จังหวะตัด ซับ แคปชัน) |
| `skills/style-skill/videos.csv` | สถิติ 60 คลิปของช่องต้นแบบ |
| `settings.json` | เสียง ElevenLabs (GarnGluay, `eleven_v4`), เสียงสำรอง, สเปกวิดีโอ, ฟอนต์, กติกาสคริปต์ |
| `design-system.md` | สี ตัวละคร ฉาก ชิ้นกราฟิก layout ซับ การเคลื่อนไหว เสียง และสเปกปก |
| `pipeline/` | โค้ด render: `gfx.py` (วาด), `render.py` (ประกอบคลิป), `tts_eleven.py` (เสียง ElevenLabs), `tts.py` (เสียงสำรอง edge-tts), `cover_template.py` (ปก), `fonts/` (Kanit + OFL) |
| `projects/loan-app-check/` | คลิป "แอปกู้เงินเถื่อน ดูยังไง?" (เสร็จแล้ว): สคริปต์, segments, scenes, ปก |
| `projects/wrong-transfer/` | คลิป "มีคนโอนเงินผิดเข้าบัญชี ควรทำยังไง?" (ภาพเสร็จ รอสร้างเสียง GarnGluay) |
| `requirements.txt`, `setup.sh` | ติดตั้งเครื่องมือใน session ใหม่ |

ไฟล์ MP4/PNG ที่ render แล้วไม่ได้คัดลอกมาซ้ำ อยู่ที่ `videos/loan-app-check/`

## ขั้นตอนการทำงานที่ผู้ใช้ต้องการ

1. ผู้ใช้ให้หัวข้อ → ค้นข้อมูลจริงก่อน (อ้างแหล่งที่มา ระบุตัวเลข/มาตรากฎหมาย)
2. **ส่งสคริปต์ให้ผู้ใช้ดูก่อนเสมอ ห้ามเริ่ม render จนกว่าจะอนุมัติ**
3. โครงสคริปต์: hook ประโยคเดียว สั้น พลิกความคาดหมายหรือมีตัวเลขช็อก → ข้อ 1-2-3-4 → สิ่งที่ควรทำ/สายด่วน → คำถามให้คอมเมนต์ → ชวนกดติดตาม
4. ไม่มีช่วง "เรื่องย่อ" (ผู้ใช้ให้ตัดออก)
5. เสียง: ElevenLabs **GarnGluay** เท่านั้น (เสียง edge-tts ใช้แค่ทดสอบจังหวะ)
6. ฟอนต์ Kanit, ตัวละครออกแบบเอง ห้ามใช้ mascot/ชื่อ runhope
7. เสร็จแล้วทำปก PNG 1080x1920 ด้วยชุดกราฟิกเดียวกัน
8. push ขึ้น `main` และวางไฟล์ไว้ใน `.kiro/artifacts/` ให้ผู้ใช้ดาวน์โหลด

## เริ่มคลิปใหม่

```bash
bash tr/setup.sh /projects/sandbox/.work            # ติดตั้ง venv + ffmpeg
SLUG=my-topic
mkdir -p videos/$SLUG/build
cp -r tr/pipeline/* videos/$SLUG/build/
# เขียน videos/$SLUG/script.md แล้วให้ผู้ใช้อนุมัติ
# เขียน videos/$SLUG/build/segments.json (ดูตัวอย่างใน tr/projects/*/segments.json)
# เขียน videos/$SLUG/build/scenes.py (คัดลอกจาก tr/projects/wrong-transfer/scenes.py แล้วแก้)
```

segments.json: หนึ่งรายการต่อหนึ่งช็อต `{"id", "scene", "th", "en", "whoosh"?}` โดย `scene` ต้องตรงชื่อฟังก์ชันใน `scenes.py` และ `whoosh: true` คือใส่เสียง whoosh ตอนขึ้นข้อใหม่

```bash
WORK=/projects/sandbox/.work/$SLUG; mkdir -p $WORK && ln -sf /projects/sandbox/.work/ffmpeg $WORK/ffmpeg
PY=/projects/sandbox/.work/v/bin/python3
cd videos/$SLUG/build
PYTHAINLP_DATA_DIR=/projects/sandbox/.work/pythainlp-data $PY tts_eleven.py $WORK/audio   # ต้องมี ELEVENLABS_API_KEY
$PY render.py $WORK sheet     # ภาพตัวอย่าง $WORK/preview.jpg ตรวจ layout ก่อน
$PY render.py $WORK video     # คลิปเต็ม $WORK/final.mp4 (~30 วิ ด้วย 8 CPU)
```

ปก: คัดลอก `cover_template.py` เป็น `cover.py` แล้วแก้ข้อความ จากนั้นรัน `$PY cover.py ../cover.png`

## ตรวจก่อนส่ง

- `ffmpeg -i final.mp4` ภาพกับเสียงยาวเท่ากัน, 1080x1920 30fps
- ความดังราว -15 LUFS (`-af ebur128`)
- เปิด preview/เฟรมจริงดูว่าข้อความไทยไม่ล้นขอบ ไม่ทับกัน ไม่ทับแถบซับ
- ข้อจำกัด: ตรวจการออกเสียงเองไม่ได้ ให้ผู้ใช้ฟังยืนยัน

## สถานะล่าสุด (12 ธ.ค. 2026)

- `loan-app-check`: เสร็จ คลิป 1:45 นาที เสียง GarnGluay + ปก (`videos/loan-app-check/`)
- `wrong-transfer`: สคริปต์ v2 อนุมัติแล้ว (hook ใหม่ + คำถาม + ชวนติดตาม), 18 ฉากตรวจ layout แล้ว, **ยังไม่ได้สร้างเสียง** เพราะ `ELEVENLABS_API_KEY` หายจาก session ต่อไปต้อง: รัน `tts_eleven.py` → `render.py video` → ทำปก
- ผู้ใช้ยังไม่ได้ตัดสินใจว่าจะเร่งเสียง GarnGluay ให้คลิปสั้นลงหรือไม่ (เสนอ atempo 1.2 ไว้)
