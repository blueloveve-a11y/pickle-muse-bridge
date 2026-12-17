#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v3 — 1080x1920 / 30fps 영문 렌더러 (Work / Team Group Chat 3 Types).

- 대본 타임라인(timeline_v3.json)은 build_timeline.py가 TTS 실측으로 자동 계산
- 컷은 0.5~1.5초, 자막은 예능형 마커박스(노랑) + 빨강 강조 + 검정 셸/그림자
- 목업은 Slack 스타일 워크 채널(가상 인물·가상 채널), 시각·요일 카드, 판정 도장
사용:
  python3 render.py stills 1.2,4.4,6.9,12.2
  python3 render.py video ../tiktok-global-roast-v3-work.mp4
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)                       # promo/talkhaebu
F_DISPLAY = os.path.join(BASE, "fonts/Anton-Regular.ttf")
F_UI = os.path.join(BASE, "fonts/Inter.ttf")

W, H, FPS = 1080, 1920, 30
CAP_CY = 1372
TYPE_CY = 940

WHITE = (255, 255, 255)
BLACK = (6, 5, 9)
YELLOW = (255, 229, 0)
RED = (255, 55, 40)
LIME = (206, 255, 40)
PURPLE = (138, 100, 255)
INK = (14, 12, 18)
GREY = (150, 156, 172)

_fc = {}


def F(size, weight=None):
    """Anton — 큰 자막·도장용 디스플레이 폰트."""
    key = ("d", int(size))
    f = _fc.get(key)
    if f is None:
        f = ImageFont.truetype(F_DISPLAY, int(size))
        _fc[key] = f
    return f


def FI(size, weight=500):
    """Inter — 채팅 목업·작은 UI 텍스트."""
    key = ("u", int(size), int(weight))
    f = _fc.get(key)
    if f is None:
        f = ImageFont.truetype(F_UI, int(size))
        try:
            f.set_variation_by_axes([min(32, max(14, int(size / 2))), int(weight)])
        except Exception:
            pass
        _fc[key] = f
    return f


def tw(s, size, weight=None):
    return F(size).getlength(s)


def twi(s, size, weight=500):
    return FI(size, weight).getlength(s)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def clamp01(t):
    return max(0.0, min(1.0, t))


# ------------------------------------------------------------------ display type
def btext(d, xy, s, size, fill, bw=None, ow=None, anchor="la"):
    """Anton + 검정 외곽선 셸."""
    if ow is None:
        ow = min(max(3, int(size * 0.055)), 14)
    if bw is None:
        bw = max(1, int(size * 0.011))
    d.text(xy, s, font=F(size), fill=BLACK, anchor=anchor,
           stroke_width=bw + ow, stroke_fill=BLACK)
    d.text(xy, s, font=F(size), fill=fill, anchor=anchor,
           stroke_width=bw, stroke_fill=fill)


def parse(s):
    out, cur, kind = [], "", "n"
    for ch in s:
        if ch == "{":
            if cur:
                out.append((cur, kind))
            cur, kind = "", "y"
        elif ch == "}":
            if cur:
                out.append((cur, kind))
            cur, kind = "", "n"
        elif ch == "[":
            if cur:
                out.append((cur, kind))
            cur, kind = "", "r"
        elif ch == "]":
            if cur:
                out.append((cur, kind))
            cur, kind = "", "n"
        else:
            cur += ch
    if cur:
        out.append((cur, kind))
    return out


def line_w(s, size, pad_y):
    w = 0
    for seg, kind in parse(s):
        w += tw(seg, size)
        if kind == "y":
            w += pad_y * 2
    return w


def cap_layer(lines, size, maxw=900, gap=1.14, pad_y=None, align="c"):
    size = int(size)
    if pad_y is None:
        pad_y = int(size * 0.13)

    def lay_w(sz, py):
        return max(line_w(l, sz, py) for l in lines) + py * 2 + int(sz * 0.16) * 2

    while size > 24 and lay_w(size, pad_y) > maxw:
        size -= 2
        pad_y = int(size * 0.13)
    m = int(size * 0.16)
    lh = int(size * gap)
    tw_max = max(line_w(l, size, pad_y) for l in lines)
    lay = Image.new("RGBA", (int(tw_max + pad_y * 2 + m * 2), lh * len(lines) + m * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ow = min(max(3, int(size * 0.055)), 14)
    bw = max(1, int(size * 0.011))
    for li, s in enumerate(lines):
        y = m + li * lh + int(size * 0.06)
        wsum = line_w(s, size, pad_y)
        x0 = m + pad_y + ((tw_max - wsum) / 2 if align == "c" else 0)
        x = x0
        for seg, kind in parse(s):
            w = tw(seg, size)
            if kind == "y":
                bb = d.textbbox((x + pad_y, y), seg, font=F(size), anchor="la")
                d.rounded_rectangle([bb[0] - int(size * 0.10), bb[1] - int(size * 0.04),
                                     bb[2] + int(size * 0.10), bb[3] + int(size * 0.10)],
                                    radius=int(size * 0.10), fill=YELLOW)
            x += w + (pad_y * 2 if kind == "y" else 0)
        x = x0
        for seg, kind in parse(s):
            w = tw(seg, size)
            if kind == "y":
                x += pad_y
                d.text((x, y), seg, font=F(size), fill=INK, anchor="la")
                x += w + pad_y
            elif kind == "r":
                btext(d, (x, y), seg, size, RED, bw, ow)
                x += w
            else:
                btext(d, (x, y), seg, size, WHITE, bw, ow)
                x += w
    return lay


def shadow_add(layer, blur=14, alpha=205, dy=9):
    pad = blur + 10
    out = Image.new("RGBA", (layer.size[0] + pad * 2, layer.size[1] + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = layer.getchannel("A").point(lambda v: int(v * alpha / 255))
    sh.paste((0, 0, 0, 255), (pad, pad + dy), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh)
    out.alpha_composite(layer, (pad, pad))
    return out


def pop_steps(layer, factors=(1.20, 1.09, 1.02, 1.0)):
    return [layer.resize((max(1, int(layer.size[0] * k)), max(1, int(layer.size[1] * k))),
                         Image.LANCZOS) for k in factors]


def paste_c(fr, lay, cx, cy, alpha=1.0, dy=0):
    x = int(cx - lay.size[0] / 2)
    y = int(cy - lay.size[1] / 2 + dy)
    if alpha >= 0.99:
        fr.alpha_composite(lay, (x, y))
    elif alpha > 0.01:
        l2 = lay.copy()
        l2.putalpha(l2.getchannel("A").point(lambda v: int(v * alpha)))
        fr.alpha_composite(l2, (x, y))


def scrim(fr, y0=1040, y1=1920, a=232, pow=1.5):
    g = Image.new("RGBA", (W, y1 - y0), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for i in range(y1 - y0):
        gd.line([(0, i), (W, i)], fill=(3, 2, 6, int(a * (i / (y1 - y0)) ** pow)))
    fr.alpha_composite(g, (0, y0))


# ------------------------------------------------------------------ backgrounds
def _bg(seed, c1=(9, 6, 20), c2=(24, 10, 44), glow=(255, 40, 60), gpos=(0.5, 0.30)):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    glowim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glowim)
    gx, gy = gpos[0] * W, gpos[1] * H
    gd.ellipse([gx - 700, gy - 700, gx + 700, gy + 700], fill=glow + (46,))
    gd.ellipse([gx - 320, gy - 320, gx + 320, gy + 320], fill=glow + (44,))
    glowim = glowim.filter(ImageFilter.GaussianBlur(160))
    img = Image.alpha_composite(img.convert("RGBA"), glowim)
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i in range(-H, W + H, 150):
        sd.line([(i, 0), (i + H, H)], fill=(255, 255, 255, 3), width=34)
    img = Image.alpha_composite(img, st)
    return img


BG = {}
CHATBASE = None


def init_bg():
    BG["dark"] = _bg(1, (6, 5, 12), (16, 11, 30), (120, 90, 255), (0.5, 0.22))
    BG["red"] = _bg(2, (30, 7, 10), (58, 10, 18), (255, 62, 46), (0.5, 0.30))
    BG["purple"] = _bg(3, (10, 6, 24), (28, 12, 54), (150, 90, 255), (0.5, 0.28))
    BG["night"] = _bg(4, (4, 6, 18), (8, 14, 40), (60, 120, 255), (0.5, 0.26))
    BG["office"] = _bg(5, (8, 12, 10), (18, 26, 20), (40, 220, 140), (0.5, 0.26))
    rng = np.random.default_rng(42)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1.0 - 0.60 * np.clip(((xx - W / 2) ** 2 / (W * 0.76) ** 2 +
                              (yy - H / 2) ** 2 / (H * 0.84) ** 2) - 0.22, 0, 1) ** 1.1
    for i in range(4):
        n = rng.normal(0, 10, (H, W)).astype(np.float32)
        ov = np.zeros((H, W, 4), dtype=np.uint8)
        ov[:, :, 3] = np.clip(250 * (1.0 - v) + n, 0, 255).astype(np.uint8)
        BG[f"ov{i}"] = Image.fromarray(ov, "RGBA")


def build_chat_base():
    """가상 워크 채널 목업 — Slack 스타일 다크 (가상 채널·가상 인원)."""
    lay = Image.new("RGBA", (W, H), (17, 17, 22, 255))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, W, 286], fill=(25, 25, 32, 255))
    d.rectangle([0, 284, W, 288], fill=(48, 48, 60, 255))
    # 채널 아이콘
    d.rounded_rectangle([44, 78, 116, 150], 22, fill=(45, 45, 58, 255))
    d.text((80, 114), "#", font=FI(52, 700), fill=(196, 202, 216), anchor="mm")
    d.text((136, 88), "product-team", font=FI(50, 700), fill=(240, 242, 248), anchor="la")
    d.text((136, 150), "12 members · 3 online", font=FI(28, 500), fill=(140, 146, 162), anchor="la")
    for k in range(3):
        d.ellipse([W - 108 + k * 22, 106, W - 98 + k * 22, 116], fill=(150, 156, 172))
    # 상단 검색바 느낌
    d.rounded_rectangle([W - 250, 196, W - 60, 250], 16, fill=(34, 34, 44, 255))
    d.text((W - 232, 223), "Search", font=FI(26, 500), fill=(120, 126, 142), anchor="lm")
    # 채팅 입력창
    d.rounded_rectangle([40, 1742, W - 40, 1854], 26, fill=(30, 30, 40, 255),
                        outline=(56, 56, 72, 255), width=3)
    d.text((76, 1798), "Message #product-team", font=FI(32, 500), fill=(118, 124, 140), anchor="lm")
    d.rounded_rectangle([W - 176, 1762, W - 64, 1834], 18, fill=(58, 58, 76, 255))
    d.text((W - 120, 1798), "Send", font=FI(28, 700), fill=(170, 176, 192), anchor="mm")
    return lay


def bg_for(shot):
    if shot.bg == "chat":
        return CHATBASE
    return BG[shot.bg]


# ------------------------------------------------------------------ Slack mockup
AV = {
    "you": ((255, 229, 0), "Y"),
    "Dan": ((255, 100, 80), "D"),
    "Priya": ((138, 100, 255), "P"),
    "Marco": ((40, 200, 255), "M"),
}


def wrap(s, size, maxw, weight=500):
    out = []
    for raw in s.split("\n"):
        cur = ""
        for word in raw.split(" "):
            cand = word if not cur else cur + " " + word
            if twi(cand, size, weight) > maxw and cur:
                out.append(cur)
                cur = word
            else:
                cur = cand
        out.append(cur)
    return out


def msg_layer(name, text, time=None, fs=44, maxw=806, mention=False, pinned=False):
    """Slack 메시지 한 줄 — 아바타 + 이름/시각 + 본문(+멘션 칩)."""
    lines = wrap(text, fs, maxw)
    lh = int(fs * 1.36)
    col, ini = AV.get(name, ((110, 116, 132), name[:1].upper()))
    av = 74
    hh = max(av, int(fs * 1.34) + lh * len(lines)) + 34
    lay = Image.new("RGBA", (W, hh + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([44, 10, 44 + av, 10 + av], fill=col)
    d.text((44 + av / 2, 10 + av / 2 + 2), ini, font=FI(36, 700), fill=INK, anchor="mm")
    x, y = 140, 8
    d.text((x, y), name, font=FI(36, 700), fill=(255, 229, 0) if name == "you" else (245, 246, 250),
           anchor="la")
    nx = x + twi(name, 36, 700) + 16
    if time:
        d.text((nx, y + 6), time, font=FI(26, 500), fill=(138, 144, 160), anchor="la")
    yb = y + int(fs * 1.34)
    if mention:
        d.rounded_rectangle([x, yb - 2, x + 152, yb + 40], 8, fill=(42, 74, 140, 255))
        d.text((x + 12, yb + 19), "@here", font=FI(28, 700), fill=(150, 200, 255), anchor="lm")
        yb += 48
    for i, l in enumerate(lines):
        d.text((x, yb + i * lh), l, font=FI(fs, 450), fill=(214, 218, 228), anchor="la")
    if pinned:
        d.text((x, yb + lh * len(lines) + 6), "pinned", font=FI(24, 600), fill=(140, 146, 162), anchor="la")
    used = max(twi(l, fs, 450) for l in lines)
    if mention:
        used = max(used, 172)
    return lay, min(W - 152, used + 26)


def chat_stages(items, fs=46, maxw=806, gap=28):
    """items: (kind, ...) — kind=msg (name,text,time) / sys (pill text)."""
    rows, offs, widths = [], [], []
    for it in items:
        if it[0] == "msg":
            _, name, text, time = it[:4]
            mention = len(it) > 4 and it[4] == "mention"
            lay_r, cw = msg_layer(name, text, time, fs=fs, maxw=maxw, mention=mention)
            rows.append(lay_r)
            widths.append((132, cw))
        else:
            _, text = it[:2]
            w_ = int(twi(text, 30, 600)) + 56
            l = Image.new("RGBA", (w_ + 16, 72), (0, 0, 0, 0))
            ld = ImageDraw.Draw(l)
            ld.rounded_rectangle([8, 8, 8 + w_, 64], 28, fill=(38, 38, 50, 255))
            ld.text((8 + w_ / 2, 36), text, font=FI(30, 600), fill=(168, 174, 190), anchor="mm")
            rows.append(l)
            widths.append((None, w_ - 8))
        offs.append(0)

    def compose(n, pop_last=False):
        tot = sum(rows[i].size[1] for i in range(n)) + gap * (n - 1)
        lay = Image.new("RGBA", (W, tot + 14), (0, 0, 0, 0))
        y = 0
        for i in range(n):
            if pop_last and i == n - 1:
                y += rows[i].size[1] + gap
                continue
            x = 0 if rows[i].size[0] >= W - 8 else (W - rows[i].size[0]) // 2
            lay.alpha_composite(rows[i], (int(x), int(y)))
            y += rows[i].size[1] + gap
        if pop_last and n:
            b = rows[n - 1]
            k = 1.06
            pb = b.resize((int(b.size[0] * k), int(b.size[1] * k)), Image.LANCZOS)
            px = 0 if b.size[0] >= W - 8 else (W - pb.size[0]) // 2
            lay.alpha_composite(pb, (int(px), int(tot - b.size[1] / 2 - b.size[1] * k / 2)))
        return lay

    stages = [compose(n) for n in range(1, len(rows) + 1)]
    pops = [compose(n) for n in range(1, len(rows) + 1)]
    rects, y = [], 0
    for b, (wx, cw) in zip(rows, widths):
        x0 = (W - cw) // 2 if wx is None else wx
        rects.append((x0 - 6, y + 4, cw + 12, b.size[1] - 12))
        y += b.size[1] + gap
    return stages, pops, rects


def stamp_layer(word, size=110, col=RED, rot=-9):
    lines = word.split("\n")
    while size > 40 and max(tw(l, size) for l in lines) > 760:
        size -= 2
    sw = max(4, int(size * 0.085))
    pad = int(min(60, max(44, size * 0.36)))
    lh = int(size * 1.24)
    wmax = max(tw(l, size) for l in lines) + sw * 2 + int(size * 0.14)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([8, 8, lay.size[0] - 8, lay.size[1] - 8], 30,
                        outline=col + (255,), width=max(7, int(size * 0.06)))
    for i, l in enumerate(lines):
        btext(d, (lay.size[0] / 2 - tw(l, size) / 2, pad + lh * i + (lh - size) / 2),
              l, size, col, max(1, int(size * 0.010)), max(3, int(size * 0.045)))
    return lay.rotate(rot, resample=Image.BICUBIC, expand=True)


# ------------------------------------------------------------------ shots
class Shot:
    def __init__(self, t0, t1, draw, bg="dark", flash=None, shake=None, cue=None):
        self.t0, self.t1, self._draw = t0, t1, draw
        self.bg, self.flash, self.shake, self.cue = bg, flash, shake, cue

    def draw(self, fr, lt):
        self._draw(fr, lt, self.t1 - self.t0)


def sc_cap(lines, size, cy=TYPE_CY, maxw=900, tilt=0.0, deco=None):
    base = shadow_add(cap_layer(lines, size, maxw))
    steps = pop_steps(base)

    def f(fr, lt, dur):
        k = min(len(steps) - 1, int(lt / 0.045))
        lay = steps[k] if lt < 0.2 else steps[-1]
        lay2 = lay.rotate(tilt, resample=Image.BICUBIC, expand=True) if tilt else lay
        paste_c(fr, lay2, W / 2, cy)
        if deco == "underline" and lt > 0.04:
            k2 = ease_out((lt - 0.04) / 0.22)
            d = ImageDraw.Draw(fr)
            y = cy + lay.size[1] / 2 - 30
            d.rounded_rectangle([W / 2 - 250 * k2, y, W / 2 + 250 * k2, y + 14], 7, fill=YELLOW)
    return f


def sc_name(label, name_lines, cy=900, size=148):
    """유형 소개 카드 — 노란 칩 라벨 + 큰 이름 + 빨강 밑줄."""
    chip_w = int(twi(label, 38, 700)) + 64
    base = shadow_add(cap_layer(name_lines, size, 900))

    def f(fr, lt, dur):
        a = clamp01(lt / 0.09)
        d = ImageDraw.Draw(fr)
        chip = Image.new("RGBA", (chip_w, 76), (0, 0, 0, 0))
        cd = ImageDraw.Draw(chip)
        cd.rounded_rectangle([0, 0, chip_w - 1, 75], 38, fill=YELLOW)
        cd.text((chip_w / 2, 38), label, font=FI(38, 700), fill=INK, anchor="mm")
        paste_c(fr, chip, W / 2, cy - base.size[1] / 2 - 78, a)
        paste_c(fr, base, W / 2, cy + 14, a, dy=int(26 * (1 - ease_out(lt / 0.22))))
        if lt > 0.04:
            k2 = ease_out((lt - 0.04) / 0.24)
            y = cy + 18 + base.size[1] / 2 - 22
            d.rounded_rectangle([W / 2 - 240 * k2, y, W / 2 + 240 * k2, y + 16], 8, fill=RED)
    return f


def sc_slack(items, cap=None, cap_size=90, top=None, cy=742, fs=46, step_times=None, pop=0.13,
             circle=None, maxw=806, cap_cy=1250):
    stages, pops, rects = chat_stages(items, fs=fs, maxw=maxw)
    if step_times is None:
        step_times = [i * 0.26 for i in range(len(stages))]
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        n = sum(1 for t in step_times if lt >= t)
        i = max(0, min(len(stages) - 1, n - 1))
        lay = pops[i] if (n and lt - step_times[i] < pop) else stages[i]
        yy = top if top is not None else max(330, cy - stages[-1].size[1] / 2)
        fr.alpha_composite(lay, (0, int(yy)))
        if circle is not None:
            ci = circle[0]
            if n > ci and ci < len(rects):
                a = clamp01((lt - step_times[ci] - 0.02) / 0.12)
                if a > 0:
                    x, y, bw, bh = rects[ci]
                    col = (255, 60, 50, int(238 * a))
                    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    od = ImageDraw.Draw(ov)
                    od.rounded_rectangle([max(14, x), int(yy) + y, min(W - 14, x + bw),
                                          int(yy) + y + bh], 26, outline=col, width=9)
                    fr.alpha_composite(ov)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, cap_cy)
    return f


def sc_quote(lines, cap=None, size=96, cy=830, cap_size=88, cap_cy=CAP_CY, sub=None):
    q = pop_steps(shadow_add(cap_layer(lines, size, maxw=940)))
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None
    chip = None
    if sub:
        w_ = int(twi(sub, 32, 600)) + 60
        chip = Image.new("RGBA", (w_ + 20, 90), (0, 0, 0, 0))
        cd = ImageDraw.Draw(chip)
        cd.rounded_rectangle([10, 10, 10 + w_, 80], 35, fill=(30, 30, 42, 250),
                             outline=(255, 70, 55, 200), width=3)
        cd.text((10 + w_ / 2, 45), sub, font=FI(32, 600), fill=(255, 150, 135), anchor="mm")

    def f(fr, lt, dur):
        k = min(len(q) - 1, int(lt / 0.045))
        paste_c(fr, q[k] if lt < 0.18 else q[-1], W / 2, cy)
        if chip and lt > 0.10:
            paste_c(fr, chip, W / 2, cy + q[-1].size[1] / 2 + 72, clamp01((lt - 0.10) / 0.10))
        if cap_s:
            k2 = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k2] if lt < 0.16 else cap_s[-1], W / 2, cap_cy)
    return f


def sc_stamp(word, color=RED, size=110, cy=820, cap=None):
    base = stamp_layer(word, size, color)
    st_s = pop_steps(shadow_add(base, 26, 215, 18), (1.85, 1.32, 1.06, 1.0))
    extra = pop_steps(shadow_add(cap_layer(cap, 74))) if cap else None

    def f(fr, lt, dur):
        k = min(len(st_s) - 1, int(lt / 0.035))
        lay = st_s[k] if lt < 0.16 else st_s[-1]
        paste_c(fr, lay, W / 2, cy, dy=int(18 * (1 - ease_out(lt / 0.22))))
        if extra and lt > 0.08:
            e = extra[min(len(extra) - 1, int((lt - 0.08) / 0.045))] if (lt - 0.08) < 0.16 else extra[-1]
            paste_c(fr, e, W / 2, cy + base.size[1] / 2 + 96)
    return f


def sc_friday(cap=None, cy=790, cap_size=88, clock="5:58", tag="FRIDAY"):
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        pulse = 1.0 + 0.012 * math.sin(lt * 9)
        lay = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.text((W / 2, 74), tag, font=FI(56, 700), fill=(140, 152, 190), anchor="mm")
        d.text((W / 2, 296), clock, font=F(int(300 * pulse)), fill=WHITE, anchor="mm",
               stroke_width=14, stroke_fill=BLACK)
        d.text((W / 2, 522), "PM", font=FI(54, 700), fill=(255, 120, 80), anchor="mm")
        paste_c(fr, lay, W / 2, cy)
        chips = [("1 minute to the weekend", (255, 120, 80)), ("0 drafts saved", (206, 255, 40))]
        widths = [int(twi(t, 32, 600)) + 56 for t, _ in chips]
        total = sum(widths) + 20
        row = Image.new("RGBA", (total + 40, 110), (0, 0, 0, 0))
        rd = ImageDraw.Draw(row)
        x = 20
        for i, (txt, col) in enumerate(chips):
            if lt >= 0.08 + i * 0.12:
                rd.rounded_rectangle([x, 20, x + widths[i], 90], 35, fill=(26, 28, 38, 245),
                                     outline=col + (150,), width=3)
                rd.text((x + widths[i] / 2, 55), txt, font=FI(32, 600), fill=col, anchor="mm")
            x += widths[i] + 20
        paste_c(fr, row, W / 2, cy + 366)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_days(cap=None, cy=800, cap_size=92):
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None
    days = [("TUE", "SEEN", LIME, "9:12 am"), ("WED", "SILENT", (120, 126, 146), "no reply"),
            ("THU", "REPLIED", RED, "3 days later")]

    def f(fr, lt, dur):
        bw, gap = 280, 26
        total = bw * 3 + gap * 2
        x0 = (W - total) / 2
        for i, (dd, lab, col, tag) in enumerate(days):
            on = lt >= 0.06 + i * 0.16
            lay = Image.new("RGBA", (bw, 300), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            d.rounded_rectangle([0, 0, bw - 1, 299], 30,
                                fill=(34, 34, 46, 255) if on else (22, 22, 30, 255),
                                outline=(col + (255,)) if on else (56, 56, 72, 255), width=6)
            d.text((bw / 2, 66), dd, font=FI(52, 700), fill=(206, 210, 224), anchor="mm")
            d.text((bw / 2, 164), lab, font=F(52) if on else F(44),
                   fill=col if on else (86, 92, 106), anchor="mm")
            d.text((bw / 2, 244), tag, font=FI(26, 500), fill=(130, 136, 152), anchor="mm")
            paste_c(fr, lay, x0 + i * (bw + gap) + bw / 2, cy)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_end(final=False, cap=None, tagline=None, cta=None, cy=744):
    cap_s = pop_steps(shadow_add(cap_layer(cap, 118))) if cap else None
    rings = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rings)
    for r in range(8, 0, -1):
        rr = 150 + r * 72
        rd.ellipse([W / 2 - rr, cy - rr, W / 2 - rr + 2 * rr, cy - rr + 2 * rr],
                   fill=(255, 229, 0, 7))
    rings = rings.filter(ImageFilter.GaussianBlur(2))

    def f(fr, lt, dur):
        fr.alpha_composite(rings)
        lay = Image.new("RGBA", (W, 720), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        pop = 1.0 + 0.05 * (1 - ease_out(lt / 0.22))
        lg = "TALKHAEBU"
        wl = tw(lg, int(146 * pop))
        ld.text((W / 2 - wl / 2, 30), lg, font=F(int(146 * pop)),
                fill=WHITE, stroke_width=13, stroke_fill=BLACK)
        ld.rounded_rectangle([W / 2 - 118, 232, W / 2 + 118, 250], 9, fill=YELLOW)
        ld.text((W / 2, 318), "talkhaebu-global.pages.dev", font=FI(50, 700), fill=YELLOW,
                anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        if tagline:
            ld.text((W / 2, 396), tagline, font=FI(38, 500), fill=(196, 202, 220), anchor="mm")
        ld.text((W / 2, 458), "$9.90 once per report", font=FI(34, 600), fill=(150, 156, 180),
                anchor="mm")
        paste_c(fr, lay, W / 2, cy)
        if final and cta:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            pulse = 0.5 + 0.5 * math.sin(lt * 8)
            od.rounded_rectangle([W / 2 - 372, 1136, W / 2 + 372, 1274], 69,
                                 outline=(255, 229, 0, int(150 + 105 * pulse)), width=6)
            od.text((W / 2, 1205), cta, font=FI(52, 700), fill=WHITE, anchor="mm")
            fr.alpha_composite(ov)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


# ------------------------------------------------------------------ timeline
def load_timeline():
    return json.load(open(os.path.join(BASE, "timeline_v3.json")))


# ------------------------------------------------------------------ shots
def build_shots(tl):
    m = tl["marks"]
    seg = {s["id"]: s for s in tl["segments"]}
    end = tl["duration"]

    YOU, DAN, PRI, MAR = "you", "Dan", "Priya", "Marco"

    S = []
    # ---------------------------------------------------------------- HOOK
    S.append(Shot(m["h1"], m["h1"] + 0.86, sc_cap(["YOUR", "WORK CHAT"], 250, cy=880, tilt=-2),
                  bg="red", flash=(255, 55, 40), shake=(0.30, 24),
                  cue=[("boom", 1.0), ("crash", 0.45)]))
    S.append(Shot(m["h1"] + 0.86, m["h2"], sc_cap(["{3 TYPES}"], 330, cy=940),
                  bg="red", flash=(255, 55, 40), shake=(0.22, 18),
                  cue=[("zap", 0.9), ("crash", 0.3)]))
    S.append(Shot(m["h2"], m["h2"] + 0.72, sc_cap(["YOU ALREADY"], 260, cy=880), bg="dark",
                  flash=(255, 255, 255), shake=(0.18, 16), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["h2"] + 0.72, m["a1"], sc_cap(["[KNOW WHO]"], 320, cy=950), bg="dark",
                  flash=(255, 229, 0), shake=(0.20, 18), cue=[("zap", 0.85)]))

    # ---------------------------------------------------------------- TYPE 1 · "SOUNDS GOOD" GHOST
    S.append(Shot(m["a1"], m["a1"] + 0.70,
                  sc_name("TYPE 1", ["{THE SOUNDS GOOD}", "GHOST"]), bg="dark",
                  flash=(255, 255, 255), shake=(0.20, 18), cue=[("whoosh", 0.85), ("pop", 0.7)]))
    S.append(Shot(m["a1"] + 0.70, m["a2"],
                  sc_slack([("msg", YOU, "can you own the deck? due 10am", "9:02 AM"),
                            ("sys", "Dan is typing…")], cy=720, step_times=[0.0, 0.14]),
                  bg="chat", shake=(0.12, 10), cue=[("typing", 0.5), ("pop", 0.75)]))
    S.append(Shot(m["a2"], m["a2"] + 0.86,
                  sc_slack([("msg", YOU, "can you own the deck? due 10am", "9:02 AM"),
                            ("msg", DAN, "sounds good!!", "9:02 AM")],
                           cy=740, step_times=[0.0, 0.16], circle=(1,)), bg="chat",
                  flash=(255, 255, 255), shake=(0.18, 16), cue=[("pop", 0.8), ("typing", 0.3)]))
    S.append(Shot(m["a2"] + 0.86, m["a3"],
                  sc_quote(["“sounds good!!”"], cap=["REPLIES IN", "[0.4 SECONDS]"], size=126,
                           cy=800, cap_cy=1240, sub="same minute · 9:02 AM"),
                  bg="dark", shake=(0.12, 10), cue=[("pop", 0.6)]))
    S.append(Shot(m["a3"], m["a3"] + 0.58,
                  sc_slack([("msg", YOU, "can you own the deck? due 10am", "9:02 AM"),
                            ("msg", DAN, "sounds good!!", "9:02 AM"),
                            ("sys", "10:00 AM · deck is still blank")],
                           cy=720, step_times=[0.0, 0.0, 0.10]), bg="chat",
                  flash=(255, 255, 255), shake=(0.12, 10), cue=[("beep", 0.5), ("pop", 0.6)]))
    S.append(Shot(m["a3"] + 0.58, m["a4"], sc_cap(["DELIVERS IN", "[NEVER]"], 270, cy=900), bg="red",
                  flash=(255, 55, 40), shake=(0.24, 22), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["a4"], m["b1"], sc_stamp("THE “SOUNDS GOOD”\nGHOST", RED, 120, cy=800,
                                              cap=["TYPE 1 · CONFIRMED"]),
                  bg="dark", flash=(255, 55, 40), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- TYPE 2 · 5:58 PM FRIDAY NOVELIST
    S.append(Shot(m["b1"], m["b1"] + 0.72,
                  sc_name("TYPE 2", ["{THE 5:58 PM}", "NOVELIST"]), bg="dark",
                  flash=(255, 255, 255), shake=(0.20, 18), cue=[("whoosh", 0.85), ("pop", 0.7)]))
    S.append(Shot(m["b1"] + 0.72, m["b2"],
                  sc_slack([("msg", YOU, "quick status on the launch?", "MON 9:04 AM"),
                            ("sys", "4 days later · no reply")], cy=720,
                           step_times=[0.0, 0.12]), bg="chat",
                  shake=(0.10, 8), cue=[("typing", 0.35), ("shush", 0.7)]))
    S.append(Shot(m["b2"], m["b2"] + 0.50, sc_cap(["SILENT"], 300, cy=930), bg="chat",
                  flash=(255, 255, 255), shake=(0.14, 12), cue=[("zap", 0.8)]))
    S.append(Shot(m["b2"] + 0.50, m["b3"], sc_cap(["[ALL WEEK]"], 300, cy=930), bg="chat",
                  flash=(255, 255, 255), shake=(0.16, 14), cue=[("whoosh", 0.8)]))
    S.append(Shot(m["b3"], m["b3"] + 0.92, sc_friday(cap=["A NOVEL AT", "{5:58 PM}"], cap_size=92),
                  bg="night", flash=(60, 120, 255), cue=[("whoosh", 0.8), ("pop", 0.6)]))
    S.append(Shot(m["b3"] + 0.92, m["b4"],
                  sc_slack([("msg", PRI, "ok sorry for the delay!! quick context: the deck needs a "
                                         "rewrite, the numbers moved, and legal has thoughts. can we "
                                         "push it to Monday? happy to walk through it then!",
                             "FRI 5:58 PM")], cy=740, fs=42), bg="chat",
                  flash=(255, 255, 255), shake=(0.14, 12), cue=[("typing", 0.35), ("pop", 0.7)]))
    S.append(Shot(m["b4"], m["c1"], sc_stamp("THE 5:58 PM\nFRIDAY NOVELIST", PURPLE, 120, cy=800,
                                              cap=["TYPE 2 · CONFIRMED"]),
                  bg="dark", flash=(140, 90, 255), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- TYPE 3 · JUST SAW THIS TIME TRAVELER
    S.append(Shot(m["c1"], m["c1"] + 0.52,
                  sc_name("TYPE 3", ["{“JUST SAW THIS”}", "TIME TRAVELER"], size=132), bg="dark",
                  flash=(255, 255, 255), shake=(0.20, 18), cue=[("whoosh", 0.85), ("pop", 0.7)]))
    S.append(Shot(m["c1"] + 0.52, m["c2"],
                  sc_slack([("msg", YOU, "need your input on the deck by EOD", "TUE 9:12 AM", "mention"),
                            ("sys", "seen by 7 · replied nobody")], cy=700,
                           step_times=[0.0, 0.10]), bg="chat",
                  shake=(0.10, 8), cue=[("typing", 0.35), ("pop", 0.7)]))
    S.append(Shot(m["c2"], m["c3"], sc_cap(["SEEN", "{TUESDAY}"], 270, cy=940), bg="chat",
                  flash=(255, 255, 255), shake=(0.12, 12), cue=[("zap", 0.8)]))
    S.append(Shot(m["c3"], m["c3"] + 0.55, sc_days(cap=["REPLIED", "[THURSDAY]"], cap_size=96),
                  bg="chat", flash=(255, 255, 255), cue=[("pop", 0.6), ("shush", 0.5)]))
    S.append(Shot(m["c3"] + 0.55, m["c4"] + 0.16,
                  sc_slack([("msg", YOU, "need your input on the deck by EOD", "TUE 9:12 AM", "mention"),
                            ("msg", MAR, "just saw this!!", "THU 4:41 PM")],
                           cap=["{“JUST SAW THIS!!”}"], cap_size=96, cy=760,
                           step_times=[0.0, 0.12], circle=(1,)),
                  bg="chat", flash=(255, 255, 255), shake=(0.16, 16),
                  cue=[("pop", 0.8), ("typing", 0.3)]))
    S.append(Shot(m["c4"] + 0.16, m["c5"], sc_quote(["“JUST SAW THIS!!”"], cap=["{3 DAYS LATER}"],
                           size=112, cy=780, cap_size=104, cap_cy=1250,
                           sub="TUE 9:12 AM → THU 4:41 PM"), bg="dark",
                  shake=(0.14, 12), cue=[("pop", 0.6), ("crash", 0.25)]))
    S.append(Shot(m["c5"], m["d1"], sc_stamp("THE 3-DAYS-LATER\nTIME TRAVELER", LIME, 120, cy=800,
                                              cap=["TYPE 3 · CONFIRMED"]),
                  bg="dark", flash=(206, 255, 40), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- OUTRO
    S.append(Shot(m["d1"], m["d1"] + 0.56, sc_cap(["YOUR CHAT HAS", "{ALL THREE}"], 240, cy=930),
                  bg="purple", flash=(255, 255, 255), shake=(0.20, 20), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["d1"] + 0.56, m["d2"], sc_cap(["ONE OF THEM", "[IS YOU]"], 250, cy=940),
                  bg="red", flash=(255, 55, 40), shake=(0.22, 20), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["d2"], m["d2"] + 0.40, sc_cap(["FIND OUT"], 300, cy=930), bg="dark",
                  flash=(255, 255, 255), shake=(0.16, 14), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["d2"] + 0.40, m["d3"], sc_cap(["[WHO'S WHO]"], 300, cy=960), bg="dark",
                  flash=(255, 229, 0), shake=(0.18, 16), cue=[("zap", 0.85)]))
    S.append(Shot(m["d3"], m["d3"] + 0.62, sc_cap(["GROUP CHAT", "{ROAST REPORT}"], 240, cy=940),
                  bg="dark", flash=(255, 229, 0), shake=(0.16, 16), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["d3"] + 0.62, end, sc_end(final=True, tagline="Group chat roast report",
                                              cta="tag your ghost"), bg="dark",
                  cue=[("boom", 1.0), ("riser", 0.35)]))

    # 컷이 서로 겹치지 않게 정리
    S.sort(key=lambda s: s.t0)
    for i in range(len(S) - 1):
        if S[i].t1 > S[i + 1].t0:
            S[i].t1 = S[i + 1].t0
    S = [s for s in S if s.t1 - s.t0 > 0.06]
    return S, end


# ------------------------------------------------------------------ render
def render_frame(shots, t, idx):
    shot = next((s for s in shots if s.t0 <= t < s.t1), shots[-1])
    lt = t - shot.t0
    fr = bg_for(shot).copy()
    shot.draw(fr, lt)
    if shot.bg == "chat":
        fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 6)))
    fr.alpha_composite(BG[f"ov{idx % 4}"], (0, 0))
    if shot.flash and lt < 0.10:
        col = shot.flash + (int(150 * (1 - lt / 0.10) ** 2),)
        fr.alpha_composite(Image.new("RGBA", (W, H), col))
    if shot.shake and lt < shot.shake[0]:
        amp = shot.shake[1] * (1 - lt / shot.shake[0]) ** 1.6
        dx = int(amp * math.sin(lt * 95))
        dy = int(amp * 0.7 * math.cos(lt * 81))
        out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        out.paste(fr, (dx, dy))
        fr = out
    return fr.convert("RGB")


def main():
    global CHATBASE
    init_bg()
    CHATBASE = build_chat_base()
    tl = load_timeline()
    shots, total = build_shots(tl)
    n = int(round(total * FPS))
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "stills":
        times = [float(x) for x in sys.argv[2].split(",")]
        os.makedirs(os.path.join(BASE, "build"), exist_ok=True)
        for t in times:
            fr = render_frame(shots, t, int(t * FPS))
            p = os.path.join(BASE, "build", f"still_{t:05.2f}.png")
            fr.save(p)
            print(p)
        return
    out = sys.argv[2]
    f0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    f1 = int(sys.argv[4]) if len(sys.argv) > 4 else n
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-level", "4.2", "-r", str(FPS),
           "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(f0, f1):
        p.stdin.write(render_frame(shots, i / FPS, i).tobytes())
        if i % 60 == 0:
            print(f"frame {i}/{f1}", flush=True)
    p.stdin.close()
    p.wait()
    print("video done", out, n)


if __name__ == "__main__":
    main()
