#!/usr/bin/env python3
"""톡해부 글로벌 9:16 숏폼 공통 모듈 — 카드 조판·배경·오버레이·오디오 합성.

영문 자막/숫자는 전부 Noto Sans CJK KR(라틴 포함) 직접 조판. 이모지 미사용.
"""
import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

INK = (247, 248, 252)
DIM = (183, 190, 208)
DARK = (15, 20, 38)
NAVY = (11, 15, 30)
YELLOW = (255, 214, 10)
YELLOW_D = (198, 158, 0)
PURPLE = (140, 96, 250)
RED = (255, 86, 68)
GREEN = (52, 211, 153)

_fc = {}


def font(size):
    f = _fc.get(size)
    if f is None:
        f = ImageFont.truetype(FONT, size)
        _fc[size] = f
    return f


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_io(t):
    t = max(0.0, min(1.0, t))
    return 0.5 - 0.5 * math.cos(math.pi * t)


def clamp01(t):
    return max(0.0, min(1.0, t))


# ---------------------------------------------------------------- text layers
def text_w(txt, size, weight=0):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    return d.textlength(txt, font=font(size)) + weight * 2


def text_layer(txt, size, color, weight=None, pad=14, tracking=0):
    """Tight RGBA layer of one line (bold simulated with stroke)."""
    if weight is None:
        weight = 1 if size < 48 else (2 if size < 100 else 3)
    if tracking:
        w = sum(text_w(c, size, weight) for c in txt) + tracking * (len(txt) - 1)
    else:
        w = text_w(txt, size, weight)
    asc, desc = font(size).getmetrics()
    lh = asc + desc
    lay = Image.new("RGBA", (int(w) + pad * 2 + 4, lh + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cy = lay.size[1] // 2
    if tracking:
        x = pad
        for c in txt:
            d.text((x, cy), c, font=font(size), fill=color, anchor="lm",
                   stroke_width=weight, stroke_fill=color)
            x += text_w(c, size, weight) + tracking
    else:
        d.text((lay.size[0] / 2, cy), txt, font=font(size), fill=color, anchor="mm",
               stroke_width=weight, stroke_fill=color)
    return lay


def grad_layer(txt, size, c1, c2, weight=3, pad=14):
    base = text_layer(txt, size, (255, 255, 255), weight=weight, pad=pad)
    mask = base.getchannel("A")
    w_, h_ = base.size
    g = Image.new("RGB", (w_, h_))
    gd = ImageDraw.Draw(g)
    for y in range(h_):
        t = y / max(1, h_ - 1)
        gd.line([(0, y), (w_, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    out = g.convert("RGBA")
    out.putalpha(mask)
    return out


def shadowed(layer, blur=18, alpha=170, dy=6, spread=6):
    """Add a soft dark halo behind a text layer (keeps readability on any bg)."""
    w_, h_ = layer.size
    pad = spread + blur
    out = Image.new("RGBA", (w_ + pad * 2, h_ + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.bitmap((pad, pad + dy), layer.getchannel("A").point(lambda v: int(v * alpha / 255)),
             fill=(0, 0, 0, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh)
    out.alpha_composite(layer, (pad, pad))
    return out


def line_layer(lines, size, color, weight=None, gap=1.28, align="center", max_w=940):
    """Multi-line text block, size auto-shrunk to fit max_w."""
    while size > 22 and max(text_w(l, size) for l in lines) > max_w:
        size -= 2
    layers = [text_layer(l, size, color, weight=weight) for l in lines]
    wmax = max(l.size[0] for l in layers)
    lh = int(size * gap)
    out = Image.new("RGBA", (wmax, lh * len(lines) + 20), (0, 0, 0, 0))
    for i, l in enumerate(layers):
        if align == "center":
            out.alpha_composite(l, ((wmax - l.size[0]) // 2, i * lh))
        else:
            out.alpha_composite(l, (0, i * lh))
    return out


def paste(frame, layer, alpha=1.0, dest=(0, 0)):
    if alpha <= 0.004:
        return
    if alpha >= 0.996:
        frame.alpha_composite(layer, (int(dest[0]), int(dest[1])))
        return
    lay = layer.copy()
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    frame.alpha_composite(lay, (int(dest[0]), int(dest[1])))


def paste_c(frame, layer, alpha=1.0, cx=None, cy=None):
    """Paste centred at (cx, cy)."""
    x = (W / 2 if cx is None else cx) - layer.size[0] / 2
    y = cy - layer.size[1] / 2
    paste(frame, layer, alpha, (x, y))


# ---------------------------------------------------------------- background
def make_bg(seed=3, glow_a=(255, 196, 30), glow_b=(120, 80, 255)):
    rng = np.random.default_rng(seed)
    base = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(base)
    top = (7, 10, 22)
    bot = (20, 26, 48)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    # soft colour glows
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-320, H - 900, 520, H - 60], fill=glow_a + (30,))
    gd.ellipse([W - 620, -260, W + 260, 620], fill=glow_b + (34,))
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    base = Image.alpha_composite(base.convert("RGBA"), glow)
    # faint grid
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 60):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 5))
    for y in range(0, H, 60):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 5))
    base = Image.alpha_composite(base, grid)
    return base


def make_bubbles(seed=5, n=16):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        w_ = int(rng.integers(90, 260))
        h_ = int(rng.integers(52, 88))
        x = float(rng.integers(-40, W - 40))
        y = float(rng.integers(80, H - 200))
        spd = float(rng.uniform(18, 52))
        a = int(rng.integers(5, 13))
        lay = Image.new("RGBA", (w_ + 8, h_ + 8), (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle([4, 4, w_ + 3, h_ + 3], radius=h_ // 2,
                                              fill=(255, 255, 255, a))
        out.append((lay, x, y, spd))
    return out


def draw_bubbles(frame, bubbles, t, dur):
    for lay, x, y, spd in bubbles:
        yy = (y - spd * t) % (H + 300) - 150
        paste(frame, lay, 1.0, (x, yy))


# ---------------------------------------------------------------- card pieces
CARD_W = 960
CARD_PAD = 44


def new_card(body_h, kicker, title, subtitle=None, title_size=68, kicker_size=24,
             kicker_col=YELLOW, header_col=(17, 22, 42)):
    """Browser-window report card. Header height is measured from its own copy."""
    kl = text_layer(kicker, kicker_size, kicker_col, weight=1, tracking=3, pad=6)
    tl = text_layer(title, title_size, INK, weight=3, pad=8)
    sl = text_layer(subtitle, 29, (166, 174, 196), weight=1, pad=6) if subtitle else None
    bar = 62
    head_h = 30 + kl.size[1] + 12 + 22 + tl.size[1] + 8 + (sl.size[1] if sl else 0) + 38
    total_h = bar + head_h + body_h
    img = Image.new("RGBA", (CARD_W + CARD_PAD * 2, total_h + CARD_PAD * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        [CARD_PAD, CARD_PAD + 26, CARD_PAD + CARD_W, CARD_PAD + total_h], radius=30,
        fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    x0, y0 = CARD_PAD, CARD_PAD
    d.rounded_rectangle([x0, y0, x0 + CARD_W, y0 + total_h], radius=30, fill=(250, 251, 254))
    d.rounded_rectangle([x0, y0, x0 + CARD_W, y0 + bar], radius=30, fill=(233, 236, 243))
    d.rectangle([x0, y0 + bar - 24, x0 + CARD_W, y0 + bar], fill=(233, 236, 243))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x0 + 28 + i * 30, y0 + 24, x0 + 28 + i * 30 + 16, y0 + 40], fill=c)
    d.rounded_rectangle([x0 + 132, y0 + 16, x0 + CARD_W - 26, y0 + 48], radius=16, fill=(255, 255, 255))
    d.text((x0 + 152, y0 + 32), "talkhaebu-global.pages.dev/report", font=font(24),
           fill=(126, 133, 150), anchor="lm")
    hy0 = y0 + bar
    d.rectangle([x0, hy0, x0 + CARD_W, hy0 + head_h], fill=header_col)
    ky = hy0 + 30
    img.alpha_composite(kl, (x0 + 40, ky))
    d = ImageDraw.Draw(img)
    d.rectangle([x0 + 46, ky + kl.size[1] - 4, x0 + 46 + 72, ky + kl.size[1] + 1], fill=kicker_col)
    ty = ky + kl.size[1] + 12 + 22
    img.alpha_composite(tl, (x0 + 38, ty))
    if sl:
        img.alpha_composite(sl, (x0 + 40, ty + tl.size[1] + 8))
    return img, (x0, y0 + bar + head_h), bar


def card_dest(card_img, y_top):
    return (60 - CARD_PAD, y_top - CARD_PAD)


def chip(d, x, y, txt, size=25, pad_x=22, fg=(86, 94, 116), bg=(240, 242, 247),
         edge=(220, 224, 234), h=48):
    w_ = text_w(txt, size) + pad_x * 2
    d.rounded_rectangle([x, y, x + w_, y + h], radius=h // 2, fill=bg, outline=edge, width=2)
    d.text((x + w_ / 2, y + h / 2), txt, font=font(size), fill=fg, anchor="mm")
    return w_


def pill_layer(txt, size=30, fg=(24, 20, 4), bg=YELLOW, pad=34, h=62):
    w_ = text_w(txt, size, 1) + pad * 2
    lay = Image.new("RGBA", (int(w_) + 12, h + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([6, 6, 6 + w_, 6 + h], radius=h // 2, fill=bg)
    d.text((6 + w_ / 2, 6 + h / 2), txt, font=font(size), fill=fg, anchor="mm",
           stroke_width=1, stroke_fill=fg)
    return lay


# ---------------------------------------------------------------- audio utils
SR = 44100
_rng = np.random.default_rng(11)


def decode(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def whoosh(dur=0.40, peak=0.30):
    n = int(SR * dur)
    noise = _rng.normal(0, 1, n)
    hp = np.diff(noise, prepend=0.0)
    t = np.linspace(0, 1, n, endpoint=False)
    e = (t ** 1.6) * np.clip((1 - t) / 0.35, 0, 1)
    return (hp * e * peak).astype(np.float32)


def thud(dur=0.55, peak=0.55):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    f = 62 - 22 * (t / dur)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-7 * t)
    click = _rng.normal(0, 1, n) * np.exp(-40 * t) * 0.35
    return ((body + click) * peak).astype(np.float32)


def ding(freq=1480, dur=0.35, peak=0.15):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    s = (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2 * t)) * np.exp(-12 * t)
    return (s * peak).astype(np.float32)


def tick(dur=0.06, peak=0.10):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    return ((_rng.normal(0, 1, n) * np.exp(-60 * t) * 0.5 +
             np.sin(2 * np.pi * 2400 * t) * np.exp(-45 * t)) * peak).astype(np.float32)


def riser(dur=1.0, peak=0.20):
    n = int(SR * dur)
    t = np.linspace(0, 1, n, endpoint=False)
    noise = _rng.normal(0, 1, n)
    hp = np.diff(noise, prepend=0.0)
    tone = np.sin(2 * np.pi * np.cumsum(180 + 900 * t ** 2) / SR) * 0.25
    return ((hp * 0.8 + tone) * (t ** 2.2) * peak).astype(np.float32)


def place(buf, sig, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def duck_env(n, spans, floor=0.42, ramp=0.14):
    env = np.ones(n, dtype=np.float32)
    for a, b in spans:
        i0 = max(0, int((a - ramp) * SR))
        i1 = min(n, int(a * SR))
        if i1 > i0:
            env[i0:i1] = np.minimum(env[i0:i1], np.linspace(1, floor, i1 - i0))
        i2 = int(a * SR)
        i3 = min(n, int((b + 0.12) * SR))
        if i3 > i2:
            env[i2:i3] = np.minimum(env[i2:i3], floor)
        i4 = i3
        i5 = min(n, i4 + int(0.26 * SR))
        if i5 > i4:
            env[i4:i5] = np.minimum(env[i4:i5], np.linspace(floor, 1, i5 - i4))
    return env


def best_segment(bgm, need, prefer=None):
    """Pick `need` seconds of BGM starting on a strong onset in an energetic area."""
    sr = SR
    hop = int(0.05 * sr)
    frames = len(bgm) // hop
    rms = np.array([np.sqrt(np.mean(bgm[i * hop:(i + 1) * hop] ** 2)) for i in range(frames)])
    if prefer:
        lo, hi = int(prefer[0] / 0.05), int(prefer[1] / 0.05)
    else:
        lo, hi = 0, frames
    best, best_s = None, -1
    win = int(need / 0.05)
    for s in range(lo, max(lo + 1, hi - win), 5):  # every 0.25s
        seg = rms[s:s + win]
        if len(seg) < win:
            break
        # reward steady energy + a rising edge at the start
        edge = rms[s] - (rms[s - 2] if s >= 2 else rms[s])
        sc = seg.mean() + 0.6 * max(0, edge)
        if sc > best_s:
            best_s, best = sc, s
    start = best * 0.05
    return bgm[int(start * sr): int(start * sr) + int(need * sr)]


def write_wav(path, buf):
    buf = np.clip(buf, -1, 1)
    with wave.open(path, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((buf * 32767).astype(np.int16).tobytes())


def normalize_wav(src_wav, dst_wav, I=-14.0, TP=-1.0, LRA=11.0):
    """Two-pass EBU R128 loudness normalisation (accurate to the target)."""
    import json, re
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src_wav,
                         "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1, re.S)
    if not m:
        raise RuntimeError("loudnorm measure failed: " + p1[-400:])
    d = json.loads(m.group(0))
    f = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={d['input_i']}:"
         f"measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
         f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src_wav, "-af", f,
                    "-ar", str(SR), "-ac", "1", dst_wav], check=True)
    return dst_wav


def encode_video(frames_iter, n_frames, out_path, audio_path):
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", audio_path,
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-level", "4.2", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-shortest", "-movflags", "+faststart", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i, fr in enumerate(frames_iter):
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        raise RuntimeError("ffmpeg failed")
    return out_path
