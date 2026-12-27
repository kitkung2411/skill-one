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
| `projects/wrong-transfer/` | คลิป "มีคนโอนเงินผิดเข้าบัญชี ควรทำยังไง?" (เสร็จแล้ว): สคริปต์, segments, scenes, ปก |
| `requirements.txt`, `setup.sh` | ติดตั้งเครื่องมือใน session ใหม่ |

ไฟล์ MP4/PNG ที่ render แล้วไม่ได้คัดลอกมาซ้ำ อยู่ที่ `videos/loan-app-check/` และ `videos/wrong-transfer/`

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

## สถานะล่าสุด (13 ธ.ค. 2026)

- `loan-app-check`: เสร็จ คลิป 1:45 นาที เสียง GarnGluay + ปก (`videos/loan-app-check/`)
- `wrong-transfer`: เสร็จ คลิป 1:31 นาที (90.6 วิ) เสียง GarnGluay ความเร็ว 1.0, -15.3 LUFS + ปก (`videos/wrong-transfer/`) รอผู้ใช้ฟังยืนยันการออกเสียง
- `loan-app-default`: เสร็จ คลิป "กู้แอปเถื่อนแล้วบิด ผิดไหม" 1:37 นาที (97.0 วิ) เสียง GarnGluay, -15.5 LUFS + ปก (`videos/loan-app-default/`) รอผู้ใช้ฟังยืนยันการออกเสียง
- `loan-upfront-fee`: เสร็จ คลิป "กู้เงินออนไลน์ ทำไมห้ามโอนเงินก่อน" 1:27 นาที (87.3 วิ) เสียง GarnGluay, -15.4 LUFS + ปก + script.txt 244 ตัวอักษร (`videos/loan-upfront-fee/`) รอผู้ใช้ฟังยืนยันการออกเสียง
- `installment-zero`: เสร็จ คลิป "ผ่อนของ 0% ดีจริงไหม" 1:19 นาที (79.5 วิ) เสียง GarnGluay + เพลงพื้นหลังสร้างเอง ~10% ของเสียงพูด (มี ducking), -15.4 LUFS + ปก + script.txt 246 ตัวอักษร ฉากชุดใหม่ (mall, night, cafe, bank, park, studio 4 สี) อยู่ใน `tr/projects/installment-zero/scenes.py` และโค้ดเพลงใน `tr/projects/installment-zero/render.py`
- `mule-account`: เสร็จ คลิป "บัญชีม้าคืออะไร" 1:26 นาที (86.3 วิ) เสียง GarnGluay ไม่มีเพลง, -15.2 LUFS + ปก + script.txt 225 ตัวอักษร ฉากห้องจัดใหม่ room_d, room_e, office_d, living_c, class_c
- `debt-jail`: เสร็จ คลิป "ไม่มีเงินจ่ายหนี้ ติดคุกไหม" 1:22 นาที (82.2 วิ) เสียงเร็วขึ้น 10% (atempo 1.1), เพลง 15% ไมเนอร์→เมเจอร์ (`mood: hope` ใน segments.json), -15.4 LUFS + ปก + script.txt 247 ตัวอักษร โค้ดเพลงล่าสุดอยู่ใน `tr/projects/debt-jail/render.py`
- `credit-apply`: เสร็จ คลิป "สมัครสินเชื่อบ่อย กู้ไม่ผ่านจริงไหม" แนวใหม่ "นั่งฝั่งธนาคาร เทียบใบสมัคร A/B" (ไม่ใช้จำ 4 ข้อ) 1:22 นาที (82.3 วิ) เสียงเร็ว 10%, เพลงเมเจอร์ 20% (ทดลอง), -15.3 LUFS, ปก 3 สี (blue/green/pink) รอผู้ใช้เลือก
- `inflation`: เสร็จ คลิป "เงินเฟ้อคืออะไร ทำให้เงินเราหายไปได้ยังไง" แนวเรื่องสั้น "เงินแสนของป้ามาลี" 1:34 นาที (94.5 วิ) เสียงเร็ว 10%, เพลง 20% ไมเนอร์→เมเจอร์, -15.5 LUFS, ปก 3 สี (orange/teal/red) รอผู้ใช้เลือก, script.txt 247 ตัวอักษร
- `loan-shark`: เสร็จ คลิป "เงินกู้นอกระบบ อันตรายยังไง" แนวจริงหรือมั่ว 1:30 นาที (89.8 วิ) เสียงเร็ว 10%, เพลง 20% ไมเนอร์→เมเจอร์, -15.5 LUFS, ปก 3 สี (red/navy/yellow) รอผู้ใช้เลือก, script.txt 237 ตัวอักษร
- `court-summons`: เสร็จ คลิป "หมายศาลจริงดูยังไง" แนวจับผิดหมายจริง vs ปลอม 1:15 นาที (74.5 วิ) เสียงเร็ว 10%, เพลง 20% ไมเนอร์→เมเจอร์, -15.5 LUFS, ปก 3 สี (navy/green/orange) รอผู้ใช้เลือก, script.txt 249 ตัวอักษร
- `credit-bureau`: เสร็จ คลิป "เครดิตบูโรคืออะไร" แนวถามตอบ 5 คำถาม 1:30 นาที (89.6 วิ) เสียง Korn (SKRUiO9HMAwwK41bEXWs, ผู้ใช้ขอเฉพาะคลิปนี้; ฉบับ GarnGluay สำรองที่ credit-bureau_garngluay.mp4) เสียงเร็ว 10%, เพลงเมเจอร์ 20%, -15.3 LUFS, ปก 3 สี (teal/pink/yellow) รอผู้ใช้เลือก, script.txt 249 ตัวอักษร
- `virtual-bank`: เสร็จ คลิป "virtual bank คืออะไร" แนวศึก 4 ยก 1:34 นาที (94.0 วิ) เสียง GarnGluay เร็ว 10%, เพลงเมเจอร์ 20% + ไมเนอร์ช่วงเตือน (`mood: warn`), -15.5 LUFS, ปก 3 สี (blue/green/orange) รอผู้ใช้เลือก, script.txt 247 ตัวอักษร
- wrong-transfer-sender (โอนเงินผิดบัญชี ขอคืนได้ไหม): แนวไทม์ไลน์ ฝั่งผู้โอน, GarnGluay +10%, 85.4 วิ, เพลง 20%, ปก red/teal/yellow
- guarantor-friend (ค้ำประกันให้เพื่อน เสี่ยงแค่ไหน): แนวโดมิโน่ ถ้า...แล้ว... (anim "topple" ใหม่ใน render.py), GarnGluay +10%, 92.8 วิ, เพลง 20%, ปก blue/green/orange
- bonus-debt (ได้โบนัส 30,000 แต่มีหนี้ 30,000): แนวเลือกประตู A/B/C, GarnGluay +10%, 82.6 วิ, เพลง 20%, ปก red/teal/yellow
- coffee-60 (กาแฟวันละ 60 บาท ปีหนึ่งเสียเท่าไหร่): แนวซูมออก 1 วัน→10 ปี, GarnGluay +10%, 75.2 วิ, เพลงเมเจอร์ทั้งคลิป + ไมเนอร์ช่วง 10 ปี (mood hope ที่ seg1, warn ที่ seg6), ปก brown/pink/navy
- loan-19 (กู้ 100,000 ดอก 19% เสียเท่าไหร่): แนวใบเสร็จทีละบรรทัด, GarnGluay +10%, 83.0 วิ, เพลง 20% (hope ที่ seg8 โปะเพิ่ม), ปก teal/red/yellow
- used-installment (มอเตอร์ไซค์มือสอง + ผ่อนดอกแพง = แพงกว่ามือหนึ่ง): แนวสมการ, GarnGluay +10%, 87.0 วิ, เพลง 20%, ไม่มี 1213, ปก green/orange/navy. ตัดต่อชุดใหม่ใน render.py: anim "count" (ตัวเลขวิ่ง) และ anim "fx" (punch ซูมกระแทก / shake กล้องสั่น / flash แฟลชขาว) ใช้ผ่าน counter() และ hit() ใน scenes.py
- visa-mastercard (Visa vs Mastercard): แนวอุปมาถนน, GarnGluay +10%, 87.9 วิ, เพลงเมเจอร์ทั้งคลิป, ไม่มี 1213, แคปชัน Reels แทน .txt, ตัดต่อชุด counter/hit, ปก blue/pink/yellow
- jcb-unionpay-amex (JCB / UnionPay / Amex): แนวการ์ดโปรไฟล์, GarnGluay +10%, 90.0 วิ, เพลงเมเจอร์, ไม่มี 1213, ส่ง zip, ปก blue (หลัก) + green (JCB) + red (UnionPay). ผู้ใช้ขอ: ช่วงข้อมูล 0:11–1:03 ใช้กระดานในห้องธีมประเทศ class_jp (ฟูจิ โทริอิ ซากุระ เสื่อทาทามิ) / class_cn (โคมแดง กำแพงเมืองจีน) / class_us (ตึกระฟ้า เทพีเสรีภาพ ธง) ดาวต้องวาดด้วย star() เพราะ Kanit ไม่มี ★ และอักษรจีน
- cash-card (ทำไมบัตรกดเงินสดผ่อน 0% ได้นานกว่าบัตรเครดิต): แนวเปิดหลังป้ายโปร, คลิปแรกที่ใช้ชิบิ A4 + กระดาน B2 + เอฟเฟกต์นุ่ม (fly ease-out 0.5s, pop ไม่เด้ง, punch 0.02–0.03 ไม่มี shake/flash) ไม่มีช่วงกดติดตาม, 80.4 วิ, ปก blue/green/charcoal, build อยู่ที่ .work/cash-card/build
- ค่าประจำทุกคลิป (ผู้ใช้ยืนยัน): เพลงพื้นหลัง 20%, เสียงพูดเร็วขึ้น 10%, ปก 3 แบบ (3 สี) ให้เลือก
- ทุกคลิปต้องมี `script.txt` 200–250 ตัวอักษร (นับรวมช่องว่างและขึ้นบรรทัด)
- ผู้ใช้ยังไม่ได้ตัดสินใจว่าจะเร่งเสียง GarnGluay ให้คลิปสั้นลงหรือไม่ (เสนอ atempo 1.2 ไว้)
