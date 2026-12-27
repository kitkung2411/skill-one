"""Generate Thai voiceover per segment with ElevenLabs (voice: GarnGluay - Thai Storyteller).

Usage: ELEVENLABS_API_KEY=... python tts_eleven.py <out_dir>
Writes <out_dir>/segNN.mp3 and <out_dir>/timings.json (same format as tts.py, so render.py works unchanged).
Character-level timestamps from the API are grouped into words with PyThaiNLP (newmm).
"""
import base64
import json
import os
import sys
from pathlib import Path

import requests
from pythainlp.corpus import thai_words
from pythainlp.tokenize import word_tokenize
from pythainlp.util import dict_trie

# words newmm splits wrongly (e.g. "แอป" -> "แอ|ป"); keep them whole for captions
CUSTOM_WORDS = {"แอป", "แบล็กลิสต์", "แชต", "เซลฟี่", "แบงก์ชาติ", "โซเชียล", "ดำรงธรรม", "ใบอนุญาต", "ปลดล็อก", "วงเงิน", "สวมรอย", "ไลน์", "บอกว่า", "เพย์เลเตอร์", "วงเงิน", "ค่าธรรมเนียม", "ตัดบัญชี", "บัญชีม้า", "เอทีเอ็ม", "มิจฉาชีพ", "กรรมการ", "หมายศาล", "หมายจับ", "ไกล่เกลี่ย", "บัตรเครดิต", "ฉ้อโกง", "อายัด", "บอกว่า", "เครดิตบูโร", "เครดิตสกอร์", "สินเชื่อ", "ร้อนเงิน", "ยื่นกู้", "ใบสมัคร", "เงินเฟ้อ", "ออมทรัพย์", "ป้ามาลี", "ผลตอบแทน", "การันตี", "เงินฉุกเฉิน", "นอกระบบ", "ดอกลอย", "พิโกไฟแนนซ์", "กรรโชก", "พิษณุโลก", "ไซเบอร์", "หมายศาล", "เจ้าพนักงาน", "ตราครุฑ", "ฟอกเงิน", "คอลเซ็นเตอร์", "ศาลยุติธรรม", "เอสเอ็มเอส", "บัญชีม้า", "สมุดพก", "เอเอ", "หนี้เสีย", "ยื่นกู้"}
TRIE = dict_trie(dict_source=set(thai_words()) | CUSTOM_WORDS)

VOICE_ID = "SKRUiO9HMAwwK41bEXWs"  # Korn (user request for this clip)
MODEL = "eleven_v4"
HERE = Path(__file__).parent
URL = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128"


def synth(text, prev_text, next_text):
    body = {"text": text, "model_id": MODEL, "language_code": "th",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": 1.0}}
    if prev_text:
        body["previous_text"] = prev_text
    if next_text:
        body["next_text"] = next_text
    r = requests.post(URL, headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, json=body, timeout=180)
    if r.status_code != 200:
        raise RuntimeError(f"ElevenLabs {r.status_code}: {r.text[:300]}")
    return r.json()


def words_from_alignment(text, al):
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    if "".join(chars) != text:
        raise RuntimeError("alignment text mismatch")
    words, pos = [], 0
    for tok in word_tokenize(text, custom_dict=TRIE, engine="newmm", keep_whitespace=False):
        i = text.find(tok, pos)
        j = i + len(tok)
        words.append({"t": st[i], "d": max(0.02, en[j - 1] - st[i]), "w": tok})
        pos = j
    return words


def main(out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    segs = json.loads((HERE / "segments.json").read_text(encoding="utf-8"))
    timings = {}
    for k, s in enumerate(segs):
        prev_text = segs[k - 1]["th"] if k > 0 else None
        next_text = segs[k + 1]["th"] if k + 1 < len(segs) else None
        d = synth(s["th"], prev_text, next_text)
        (out / f"seg{s['id']:02d}.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
        timings[s["id"]] = words_from_alignment(s["th"], d["alignment"])
        w = timings[s["id"]]
        print(s["id"], len(w), "words", round(w[-1]["t"] + w[-1]["d"], 2), "s")
    (out / "timings.json").write_text(json.dumps(timings, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
