# เริ่ม session ใหม่ (สำรองจาก session ธ.ค. 2026)

ไฟล์นี้บอกวิธีกู้คืนทุกอย่างจาก session ก่อน เพื่อทำคลิปต่อได้ทันที

## 1. ติดตั้งสภาพแวดล้อม
```bash
cd /projects/sandbox
git clone https://github.com/kitkung2411/skill-one.git
bash skill-one/tr/setup.sh /projects/sandbox/.work        # venv, ffmpeg, pythainlp-data
```

## 2. กู้คืนกติกาและ skill ของ Kiro
```bash
mkdir -p /projects/sandbox/.kiro/steering /projects/sandbox/.kiro/skills
cp skill-one/backup/kiro/steering/video-workflow.md /projects/sandbox/.kiro/steering/
cp -r skill-one/backup/kiro/skills/style-skill /projects/sandbox/.kiro/skills/
```
`video-workflow.md` คือกติกาทั้งหมดที่ผู้ใช้ตั้งไว้ (อ่านก่อนเริ่มงานทุกครั้ง)

## 3. กู้คืนเสียงพากย์ (ไม่ต้องเสียเครดิต ElevenLabs ทำใหม่)
```bash
for d in skill-one/backup/audio/*/; do s=$(basename $d); mkdir -p .work/$s/audio; cp $d/* .work/$s/audio/; ln -sf /projects/sandbox/.work/ffmpeg .work/$s/ffmpeg; done
```
เสียงในนี้เร่ง 10% แล้ว และ `timings.json` หาร 1.1 แล้ว

## 4. render คลิปเก่าใหม่ (ถ้าต้องแก้)
```bash
S=min-payment; W=/projects/sandbox/.work/$S; mkdir -p $W/build
cp -r skill-one/tr/pipeline/fonts skill-one/tr/pipeline/gfx.py skill-one/tr/pipeline/chibi.py skill-one/tr/pipeline/tts_eleven.py $W/build/
cp skill-one/tr/projects/$S/build/* $W/build/ 2>/dev/null || cp skill-one/tr/projects/$S/*.py skill-one/tr/projects/$S/segments.json $W/build/
cd $W/build && /projects/sandbox/.work/v/bin/python3 render.py $W video
```

## 5. แม่แบบคลิปใหม่ล่าสุด (ใช้กฎครบทุกข้อ)
ใช้ `tr/projects/cost-not-spending/build/` หรือ `tr/projects/min-payment/build/` เป็นจุดเริ่ม:
- ตัวละครชิบิ A4 + ตัวประกอบ (`tr/pipeline/chibi.py`)
- กระดาน B2 (`chibi.board_b2`)
- วงแหวนสถานะ R9+R15 มุมขวาบน หน้า A4 เปลี่ยนตาม `"face"` ใน segments.json (`render.py` → `draw_progress`)
- เอฟเฟกต์นุ่มนวล (fly ease-out, pop ไม่เด้ง, ไม่มี shake/flash)
- เฟรมแรกข้อความใหญ่ + การ์ดสรุป "แคปเก็บไว้" + จบที่คำถาม (ไม่มีกดติดตาม ไม่มี 1213)
- ปก: `cover.py` (ปกหลัก blue + 2 สีตามเนื้อหา)

## โครงไฟล์ที่สำรองไว้
| ที่อยู่ | มีอะไร |
|---|---|
| `videos/<ชื่อคลิป>/<ชื่อคลิป>.zip` | ผลลัพธ์ทุกคลิป (mp4 + ปก + สคริปต์/แคปชัน) |
| `tr/projects/<slug>/` | โค้ดฉาก ปก segments.json สคริปต์ ของแต่ละคลิป |
| `tr/pipeline/` | gfx.py, chibi.py, tts_eleven.py, render.py, fonts |
| `tr/README.md` | บันทึกสถานะของแต่ละคลิป |
| `backup/kiro/` | กติกา (steering) และ skill |
| `backup/audio/<slug>/` | เสียงพากย์ที่เร่งแล้ว + timings.json |
| `backup/design-options/` | ภาพตัวเลือกตัวละคร กระดาน หลอดสถานะ วงแหวน และโค้ดที่ใช้สร้าง |

## ค่าที่ต้องมีใน environment
- `ELEVENLABS_API_KEY` (เสียง GarnGluay `W2zHAa9mXG1beuuELFLS`, model `eleven_v4`)
- ตั้ง `PYTHAINLP_DATA_DIR=/projects/sandbox/.work/pythainlp-data` ก่อนรัน `tts_eleven.py`

## งานที่ค้างจาก session ก่อน
- ผู้ใช้ยังไม่ได้ยืนยันการออกเสียงคำศัพท์ส่วนใหญ่
- คลิปที่ยังใช้รูปแบบเก่า (ตัวละครเส้น, กระดานเขียว, มีกดติดตาม): ทุกคลิปก่อน `cash-card` ยกเว้น visa-mastercard และ used-installment ที่ทำใหม่แล้ว
- `loan-app-check` ไม่มี mp4 ฉบับล่าสุด (มีฉบับเก่าใน `videos/loan-app-check/`)
