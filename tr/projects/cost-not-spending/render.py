"""Render the wrong-transfer explainer video.

Usage:
  python render.py <work_dir> sheet     # contact sheet preview -> <work_dir>/preview.jpg
  python render.py <work_dir> video     # full render -> <work_dir>/final.mp4
Requires: <work_dir>/audio/segNN.mp3 + timings.json (from tts.py), ffmpeg at <work_dir>/ffmpeg
"""
import json
import math
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import gfx as g
import scenes as sc

HERE = Path(__file__).resolve().parent
W, H, FPS = g.W, g.H, 30
SR = 24000
CAP_Y = 1330          # top of caption strip
CAP_MAXW = 900
CAP_SIZE = 82
EN_SIZE = 36
TAIL = 0.30           # pause after each segment
END_HOLD = 1.4        # hold on last shot


def load(work):
    segs = json.loads((HERE / "segments.json").read_text(encoding="utf-8"))
    tim = json.loads((work / "audio" / "timings.json").read_text(encoding="utf-8"))
    t = 0.0
    for s in segs:
        s["words"] = tim[str(s["id"])]
        speech = s["words"][-1]["t"] + s["words"][-1]["d"]
        s["speech_end"] = speech
        dur = speech + TAIL + (END_HOLD if s is segs[-1] else 0)
        s["frames"] = int(round(dur * FPS))
        s["dur"] = s["frames"] / FPS
        s["start"] = t
        t += s["dur"]
    for s in segs:
        s["total"] = t
    return segs


# ---------------------------------------------------------------- progress ring (user choice: R9 + R15 at L8)
# ring with chibi A4's face in the middle (R9) and a round knob at the progress head (R15); top-right corner (L8).
PR_CX, PR_CY, PR_R, PR_W = 980, 225, 58, 14
_pr = {}


FACE = 77  # user: face 20% smaller than the first R9+R15 version (96 px)


def _a4_face(expr="smile"):
    """A4's face for the ring; expression follows the segment ("face" key in segments.json)."""
    if expr not in _pr:
        import chibi
        from PIL import Image as _I
        im = chibi.character("boy", expr, "down").crop((30, 110, 310, 390)).resize((FACE, FACE), _I.LANCZOS)
        mask = _I.new("L", (FACE, FACE), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, FACE - 1, FACE - 1), fill=255)
        disc = _I.new("RGBA", (FACE, FACE), (255, 255, 255, 255))
        disc.alpha_composite(im)
        disc.putalpha(mask)
        _pr[expr] = disc
    return _pr[expr]


def draw_progress(base, frac, t, expr="smile"):
    frac = max(0.0, min(1.0, frac))
    d = ImageDraw.Draw(base)
    r = PR_R
    box = (PR_CX - r, PR_CY - r, PR_CX + r, PR_CY + r)
    d.ellipse((box[0] - PR_W / 2 - 4, box[1] - PR_W / 2 - 4, box[2] + PR_W / 2 + 4, box[3] + PR_W / 2 + 4), fill=(40, 40, 46))
    d.ellipse((box[0] - PR_W / 2, box[1] - PR_W / 2, box[2] + PR_W / 2, box[3] + PR_W / 2), fill=(205, 205, 212))
    if frac > 0.002:
        d.pieslice((box[0] - PR_W / 2, box[1] - PR_W / 2, box[2] + PR_W / 2, box[3] + PR_W / 2), -90, -90 + 360 * frac, fill=(250, 200, 40))
    d.ellipse((box[0] + PR_W / 2, box[1] + PR_W / 2, box[2] - PR_W / 2, box[3] - PR_W / 2), fill=(255, 255, 255))
    face = _a4_face(expr)
    base.paste(face, (PR_CX - face.width // 2, PR_CY - face.height // 2), face)
    a = math.radians(-90 + 360 * frac)
    kx, ky = PR_CX + r * math.cos(a), PR_CY + r * math.sin(a)
    d.ellipse((kx - 14, ky - 14, kx + 14, ky + 14), fill=(255, 255, 255), outline=(250, 200, 40), width=6)
    d.ellipse((kx - 16, ky - 16, kx + 16, ky + 16), outline=(40, 40, 46), width=2)


# ---------------------------------------------------------------- captions
def chunk_words(seg):
    text, words = seg["th"], seg["words"]
    pos, brk = 0, []
    for w in words:
        i = text.find(w["w"], pos)
        if i < 0:
            brk.append(False)
            continue
        brk.append(" " in text[pos:i])
        pos = i + len(w["w"])
    f = g.font(CAP_SIZE)
    chunks, cur = [], []
    for w, b in zip(words, brk):
        if cur:
            width = f.getlength("".join(x["w"] for x in cur + [w]))
            curw = f.getlength("".join(x["w"] for x in cur))
            if width > CAP_MAXW or len(cur) >= 6 or (b and len(cur) >= 2 and curw > 330):
                chunks.append(cur)
                cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    # english pieces proportional to Thai chunk length
    en = seg["en"].split()
    lens = [sum(len(x["w"]) for x in c) for c in chunks]
    tot = sum(lens)
    pieces, acc, start = [], 0, 0
    for i, L in enumerate(lens):
        acc += L
        end = len(en) if i == len(lens) - 1 else round(len(en) * acc / tot)
        pieces.append(" ".join(en[start:end]))
        start = end
    return chunks, pieces


_cap_cache = {}


def caption_img(key, chunk, active, en):
    if key in _cap_cache:
        return _cap_cache[key]
    im = Image.new("RGBA", (W, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = g.font(CAP_SIZE)
    total = f.getlength("".join(w["w"] for w in chunk))
    x0 = (W - total) / 2
    base = 100
    xs, x = [], x0
    for w in chunk:
        xs.append(x)
        x += f.getlength(w["w"])
    for w, x in zip(chunk, xs):
        d.text((x, base), w["w"], font=f, fill=g.BLACK, anchor="ls", stroke_width=9, stroke_fill=g.BLACK)
    for i, (w, x) in enumerate(zip(chunk, xs)):
        d.text((x, base), w["w"], font=f, fill=g.YELLOW if i == active else g.WHITE, anchor="ls")
    if en:
        d.text((W / 2, base + 62), en, font=g.font(EN_SIZE, "Medium"), fill=g.WHITE, anchor="ms",
               stroke_width=4, stroke_fill=g.BLACK)
    _cap_cache[key] = im
    return im


# ---------------------------------------------------------------- compositing
def ease_back(x):
    c1 = 1.70158
    c3 = c1 + 1
    x = min(max(x, 0), 1)
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def draw_topple(base, e, t):
    """Domino falling right around its bottom-right corner; (e.x, e.y) = pivot."""
    im = e.img
    w, h = im.size
    a = max(0.0, t - e.t0)
    ang = 0.0 if t < e.t0 else getattr(e, "max_ang", 62) * min(1.0, a / 0.45) ** 2
    if ang <= 0.01:
        base.paste(im, (int(e.x - w), int(e.y - h)), im)
        return
    c = Image.new("RGBA", (2 * h, 2 * h))
    c.paste(im, (h - w, 0), im)
    c = c.rotate(-ang, resample=Image.BICUBIC)
    base.paste(c, (int(e.x - h), int(e.y - h)), c)


def draw_el(base, e, t):
    if e.anim == "fx":
        return
    if e.anim == "count":
        if t < e.t0 or (e.t1 is not None and t >= e.t1):
            return
        a = t - e.t0
        fr = e.frames[min(len(e.frames) - 1, int(len(e.frames) * a / e.cdur))]
        x, y = e.x, e.y
        if e.shake:
            x += e.shake * math.sin(2 * math.pi * 5 * t)
        base.paste(fr, (int(x - fr.width / 2), int(y - fr.height / 2)), fr)
        return
    if e.anim == "topple":
        if e.t1 is None or t < e.t1:
            draw_topple(base, e, t)
        return
    if t < e.t0 or (e.t1 is not None and t >= e.t1):
        return
    a = t - e.t0
    im = e.img
    x, y = e.x, e.y
    if e.bob:
        y += e.bob * math.sin(2 * math.pi * 0.9 * t + e.x * 0.013)
    if e.shake:
        x += e.shake * math.sin(2 * math.pi * 5 * t)
    if e.spin:
        im = im.rotate(e.spin * t, resample=Image.BICUBIC)
    if e.anim == "fly":
        if a < 0.5:
            f = 1 - (1 - a / 0.5) ** 3  # soft ease-out, no overshoot
            x += getattr(e, "dx", 0) * (1 - f)
            y += getattr(e, "dy", 0) * (1 - f)
    elif e.anim == "pop" and a < 0.35:
        f = 1 - (1 - a / 0.35) ** 3
        s = 0.82 + 0.18 * f  # gentle grow-in, no overshoot
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v, f=f: int(v * min(1.0, 0.15 + f))))
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    elif e.anim == "wipe" and a < 0.5:
        fr = a / 0.5
        cw = max(1, int(im.width * fr))
        left = x - im.width / 2
        crop = im.crop((0, 0, cw, im.height))
        base.paste(crop, (int(left), int(y - im.height / 2)), crop)
        return
    elif e.anim == "grow" and a < 0.5:
        fr = 1 - (1 - a / 0.5) ** 3
        ch = max(1, int(im.height * fr))
        crop = im.crop((0, im.height - ch, im.width, im.height))
        bottom = y + im.height / 2
        base.paste(crop, (int(x - im.width / 2), int(bottom - ch)), crop)
        return
    base.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)


def build_shot(seg):
    ctx = sc.Ctx(seg["words"], seg["dur"])
    bg, els = sc.SCENES[seg["scene"]](ctx)
    return bg, els


def frame(seg, bg, els, chunks, pieces, t):
    base = bg.copy()
    for e in els:
        draw_el(base, e, t)
    z = 1 + 0.025 * (t / seg["dur"]) + 0.03 * (1 - min(1.0, t / 0.4)) ** 2
    ox = oy = 0.0
    flash = 0.0
    for e in els:
        if e.anim != "fx" or t < e.t0:
            continue
        a = t - e.t0
        if e.kind == "punch":      # quick camera push-in, eases back
            z += e.amt * math.exp(-a * 6) * min(1.0, a / 0.06)
        elif e.kind == "shake" and a < e.dur_:
            k = 1 - a / e.dur_
            ox += e.amt * k * math.sin(2 * math.pi * 23 * a)
            oy += e.amt * 0.7 * k * math.cos(2 * math.pi * 19 * a)
        elif e.kind == "flash" and a < 0.25:
            flash = max(flash, e.amt * (1 - a / 0.25))
    cw, chh = W / z, H / z
    cx, cy = W / 2 + ox, H / 2 + oy
    base = base.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - chh / 2, cx + cw / 2, cy + chh / 2))
    if flash > 0:
        base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), flash)
    draw_progress(base, (seg["start"] + t) / seg["total"], seg["start"] + t, seg.get("face", "smile"))
    # caption
    ci = 0
    for i, c in enumerate(chunks):
        if t >= c[0]["t"] - 0.05:
            ci = i
    chunk = chunks[ci]
    active = 0
    for j, w in enumerate(chunk):
        if t >= w["t"] - 0.03:
            active = j
    if t <= seg["speech_end"] + TAIL:
        cap = caption_img((seg["id"], ci, active), chunk, active, pieces[ci])
        base.paste(cap, (0, CAP_Y), cap)
    return base


def render_shot(args):
    work, seg = args
    bg, els = build_shot(seg)
    chunks, pieces = chunk_words(seg)
    out = work / "shots" / f"shot{seg['id']:02d}.mp4"
    cmd = [str(work / "ffmpeg"), "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(seg["frames"]):
        p.stdin.write(frame(seg, bg, els, chunks, pieces, i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    sfx = [e.t0 for e in els if e.sfx and e.anim in ("pop", "wipe", "grow", "fly", "topple", "count") and e.t0 > 0.02]
    return seg["id"], sfx


# ---------------------------------------------------------------- audio
def decode(work, path):
    raw = subprocess.run([str(work / "ffmpeg"), "-loglevel", "error", "-i", str(path), "-f", "s16le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def pop_sfx():
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f = 520 + 900 * t / t[-1]
    return 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38)


def whoosh_sfx():
    n = int(0.32 * SR)
    rng = np.random.default_rng(1)
    noise = rng.standard_normal(n)
    k = 30
    noise = np.convolve(noise, np.ones(k) / k, mode="same")
    env = np.sin(np.pi * np.arange(n) / n) ** 2
    return 1.6 * noise * env


def build_audio(work, segs, sfx_events):
    total = segs[-1]["start"] + segs[-1]["dur"]
    voice = np.zeros(int(total * SR) + SR, np.float32)
    fx = np.zeros_like(voice)
    for s in segs:
        a = decode(work, work / "audio" / f"seg{s['id']:02d}.mp3")
        a = a[: int((s["speech_end"] + 0.25) * SR)]
        i = int(s["start"] * SR)
        voice[i:i + len(a)] += a
    pop, wh = pop_sfx(), whoosh_sfx()
    for s in segs:
        if s.get("whoosh"):
            i = max(0, int((s["start"] - 0.12) * SR))
            fx[i:i + len(wh)] += wh[: len(fx) - i]
        for t0 in sfx_events.get(s["id"], []):
            i = int((s["start"] + t0) * SR)
            fx[i:i + len(pop)] += pop[: len(fx) - i]
    voice /= max(1e-6, np.abs(voice).max())
    mask = speech_mask(segs, len(voice))
    v_rms = np.sqrt(np.mean(voice[mask > 0.5] ** 2))
    sw = next((s["start"] for s in segs if s.get("mood") == "hope"), None)
    WARN[:] = [(s["start"], s["start"] + s["dur"]) for s in segs if s.get("mood") == "warn"]
    bed = music_bed(len(voice), sw)
    bed *= MUSIC_LEVEL * v_rms / max(1e-6, np.sqrt(np.mean(bed ** 2)))
    env = 1.0 - (1.0 - DUCK) * mask
    env /= np.mean(env)            # keep the average level at MUSIC_LEVEL
    bed *= env
    print("music/voice RMS: speech %.3f, gaps %.3f" % (
        np.sqrt(np.mean(bed[mask > 0.5] ** 2)) / v_rms, np.sqrt(np.mean(bed[mask < 0.05] ** 2)) / v_rms))
    mix = 0.9 * voice + 0.22 * fx + 0.9 * bed
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    mix = mix[: int(total * SR)]
    wav = work / "mix.wav"
    subprocess.run([str(work / "ffmpeg"), "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1",
                    "-i", "-", str(wav)], input=mix.astype(np.float32).tobytes(), check=True)
    return wav


# ---------------------------------------------------------------- background music
WARN = []  # (start, end) seconds of minor-key "warn" segments
MUSIC_LEVEL = 0.20    # music RMS relative to voice RMS (average)
DUCK = 0.7            # extra reduction while someone is speaking


MINOR = [(110.00, 261.63, 329.63, 440.00), (87.31, 261.63, 349.23, 440.00), (130.81, 261.63, 329.63, 392.00), (98.00, 246.94, 293.66, 392.00)]  # Am-F-C-G: serious
MAJOR = [(130.81, 261.63, 329.63, 392.00), (98.00, 246.94, 293.66, 392.00), (110.00, 261.63, 329.63, 440.00), (87.31, 261.63, 349.23, 440.00)]  # C-G-Am-F: hopeful


def music_bed(n, switch_t=None):
    """Original pad + pluck loop. Minor progression until switch_t (seconds), then major. Generated here, no licensing issues."""
    t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    bar = 2.4
    nb = int(n / SR / bar) + 2
    for k in range(nb):
        tk = k * bar
        minor = (switch_t is not None and tk < switch_t) or any(a0_ <= tk < b0_ for a0_, b0_ in WARN)
        f = (MINOR if minor else MAJOR)[k % 4]
        a, b = int((k * bar - 0.4) * SR), int(((k + 1) * bar + 0.4) * SR)
        a0, b0 = max(0, a), min(n, b)
        if a0 >= b0:
            continue
        tt = t[a0:b0]
        w = np.sin(np.pi * (np.arange(a0, b0) - a) / (b - a)) ** 2
        pad = sum(np.sin(2 * np.pi * x * tt) + 0.5 * np.sin(2 * np.pi * x * 1.004 * tt) for x in f[1:])
        pad = pad / 4.5 + 0.6 * np.sin(2 * np.pi * f[0] * tt)
        out[a0:b0] += (0.5 * pad * w).astype(np.float32)
        # gentle pluck arpeggio, eighth notes
        notes = [f[1] * 2, f[2] * 2, f[3] * 2, f[2] * 2]
        for j in range(8):
            st = int((k * bar + j * bar / 8) * SR)
            ln = int(0.5 * SR)
            if st >= n:
                break
            e = min(n, st + ln)
            tp = np.arange(e - st) / SR
            note = notes[j % 4]
            pl = (np.sin(2 * np.pi * note * tp) + 0.3 * np.sin(4 * np.pi * note * tp)) * np.exp(-tp * 7)
            out[st:e] += (0.22 * pl).astype(np.float32)
    k = int(0.004 * SR)
    out = np.convolve(out, np.ones(k) / k, mode="same").astype(np.float32)
    fade = int(1.0 * SR)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))
    return out


def speech_mask(segs, n):
    m = np.zeros(n, np.float32)
    for s in segs:
        a = int((s["start"] + s["words"][0]["t"]) * SR)
        b = int((s["start"] + s["speech_end"]) * SR)
        m[max(0, a):min(n, b)] = 1
    k = int(0.3 * SR)
    return np.convolve(m, np.ones(k) / k, mode="same").astype(np.float32)


# ---------------------------------------------------------------- main
def sheet(work, segs):
    thumbs = []
    for s in segs:
        bg, els = build_shot(s)
        chunks, pieces = chunk_words(s)
        for fr in (0.45, 0.97):
            im = frame(s, bg, els, chunks, pieces, s["dur"] * fr if s is not segs[-1] else (s["speech_end"] * fr))
            thumbs.append(im.resize((270, 480), Image.LANCZOS))
    cols = 8
    rows = math.ceil(len(thumbs) / cols)
    out = Image.new("RGB", (cols * 270, rows * 480), "black")
    for i, t in enumerate(thumbs):
        out.paste(t, ((i % cols) * 270, (i // cols) * 480))
    out.save(work / "preview.jpg", quality=85)
    print("preview", out.size)


def video(work, segs):
    (work / "shots").mkdir(exist_ok=True)
    with Pool(8) as pool:
        res = pool.map(render_shot, [(work, s) for s in segs])
    sfx = dict(res)
    wav = build_audio(work, segs, sfx)
    lst = work / "shots" / "list.txt"
    lst.write_text("".join(f"file 'shot{s['id']:02d}.mp4'\n" for s in segs))
    out = work / "final.mp4"
    subprocess.run([str(work / "ffmpeg"), "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    print("done", out, "duration", round(segs[-1]["start"] + segs[-1]["dur"], 2))


if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve()
    segs = load(work)
    {"sheet": sheet, "video": video}[sys.argv[2]](work, segs)
