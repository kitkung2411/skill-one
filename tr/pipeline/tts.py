"""Generate Thai voiceover per segment with word timings (edge-tts, th-TH-NiwatNeural).

Usage: python tts.py <out_dir>
Writes <out_dir>/segNN.mp3 and <out_dir>/timings.json
"""
import asyncio
import json
import sys
from pathlib import Path

import edge_tts

VOICE = "th-TH-NiwatNeural"
RATE = "+15%"
HERE = Path(__file__).parent


async def synth(text, path):
    comm = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
    words = []
    with open(path, "wb") as f:
        async for ch in comm.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    return words


async def main(out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    segs = json.loads((HERE / "segments.json").read_text(encoding="utf-8"))
    timings = {}
    for s in segs:
        p = out / f"seg{s['id']:02d}.mp3"
        timings[s["id"]] = await synth(s["th"], p)
        print(s["id"], len(timings[s["id"]]), "words")
    (out / "timings.json").write_text(json.dumps(timings, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
