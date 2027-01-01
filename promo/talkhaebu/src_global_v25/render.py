#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v25 — 1080x1920 / 30fps 영문 렌더러 (The “ONE DRINK” NEVER-LEAVER편).

v10/v11 단일 결 집중형 표준을 글로벌 영문판에 적용
- 컷 전환: 0.24~0.30초 페이드/슬라이드/줌 시네마틱 전환
- 자막: 하단 단일 자막존(1~2줄) — Anton 대문자 + 노란 마커/코랄 강조
- 구성: 한 가지 결('The “ONE DRINK” NEVER-LEAVER')을 4개 코스(더 프라미스 → 더 루프 → 나이트 레저 → 판결)로 관통
- 컷 길이 1.8~2.5초, 총 22컷, 약 44.0초
- 목업은 가상 단톡방 'The Firepit Club' (가상 인물 Milo / Ari / Sana / Dev / You)

사용:
  python3 render.py stills 0.5,3.0,...
  python3 render.py video build/v25_video.mp4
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
CAP_CY = 1425
CAP_SIZE = 100

WHITE = (255, 255, 255)
BLACK = (6, 5, 9)
YELLOW = (255, 229, 0)
CORAL = (255, 92, 72)
RED = (255, 55, 40)
LIME = (206, 255, 40)
PURPLE = (158, 120, 255)
PINK = (255, 72, 168)
CYAN = (86, 230, 255)
INK = (18, 14, 22)
GREY = (168, 174, 194)
DIM = (122, 128, 148)
PANEL = (50, 300, 1030, 1282)

_fc = {}


def A(size):
    """Anton — 영문 디스플레이 폰트."""
    key = ("a", int(size))
    f = _fc.get(key)
    if f is None:
        f = ImageFont.truetype(F_DISPLAY, int(size))
        _fc[key] = f
    return f


def F(size, weight=900):
    """Inter 가변 — 캡션·채팅 목업·UI 텍스트."""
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


def atw(s, size):
    return A(size).getlength(s)


def tw(s, size, weight=900):
    return F(size, weight).getlength(s)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def clamp01(t):
    return max(0.0, min(1.0, t))


def btext(d, xy, s, size, fill, bw=None, ow=None, anchor="la"):
    """Anton + 검정 외곽선 셸."""
    if ow is None:
        ow = min(max(3, int(size * 0.055)), 14)
    if bw is None:
        bw = max(1, int(size * 0.011))
    d.text(xy, s, font=A(size), fill=BLACK, anchor=anchor,
           stroke_width=bw + ow, stroke_fill=BLACK)
    d.text(xy, s, font=A(size), fill=fill, anchor=anchor,
           stroke_width=bw, stroke_fill=fill)


def shadow_add(layer, blur=14, alpha=180, dy=9):
    pad = blur + 10
    out = Image.new("RGBA", (layer.size[0] + pad * 2, layer.size[1] + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = layer.getchannel("A").point(lambda v: int(v * alpha / 255))
    sh.paste((0, 0, 0, 255), (pad, pad + dy), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh)
    out.alpha_composite(layer, (pad, pad))
    return out


def paste_c(fr, lay, cx, cy, alpha=1.0, dy=0, dx=0, scale=1.0):
    if scale != 1.0:
        lay = lay.resize((max(1, int(lay.size[0] * scale)), max(1, int(lay.size[1] * scale))),
                         Image.LANCZOS)
    x = int(cx - lay.size[0] / 2 + dx)
    y = int(cy - lay.size[1] / 2 + dy)
    if alpha >= 0.99:
        fr.alpha_composite(lay, (x, y))
    elif alpha > 0.01:
        l2 = lay.copy()
        l2.putalpha(l2.getchannel("A").point(lambda v: int(v * alpha)))
        fr.alpha_composite(l2, (x, y))


# ------------------------------------------------------------------ caption (v10 clean lower-third, Anton)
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


def cap_layer(lines, size=CAP_SIZE, maxw=980, gap=1.14):
    size = int(size)
    px = int(size * 0.13)

    def lw(l, sz):
        p = int(sz * 0.13)
        return sum(atw(s, sz) + (p * 2 if k == "y" else 0) for s, k in parse(l))

    while size > 46 and max(lw(l, size) for l in lines) > maxw:
        size -= 2
    px = int(size * 0.13)
    widths = [lw(l, size) for l in lines]
    lh = int(size * gap)
    lw_tot = int(max(widths)) + 48
    lh_tot = lh * len(lines) + 44
    lay = Image.new("RGBA", (lw_tot, lh_tot), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = A(size)
    for li, l in enumerate(lines):
        y = 22 + li * lh
        x = (lw_tot - widths[li]) // 2
        for seg, kind in parse(l):
            w = atw(seg, size)
            if kind == "y":
                bb = d.textbbox((x, y), seg, font=f, anchor="la")
                d.rounded_rectangle([bb[0] - px, bb[1] - int(size * 0.06), bb[2] + px, bb[3] + int(size * 0.13)],
                                    radius=int(size * 0.14), fill=YELLOW)
                d.text((x, y), seg, font=f, fill=INK, anchor="la")
                x += w + px * 2
            elif kind == "r":
                btext(d, (x, y), seg, size, CORAL)
                x += w
            else:
                btext(d, (x, y), seg, size, WHITE)
                x += w
    return lay


def draw_cap(fr, layer, lt, cy=CAP_CY):
    e = ease_out(clamp01((lt - 0.02) / 0.22))
    if e <= 0.01:
        return
    paste_c(fr, layer, W / 2, cy + int(22 * (1 - e)), alpha=min(1.0, e * 1.15))
    bw_ = int(62 * e)
    ybar = int(cy - layer.size[1] / 2 - 4 + 22 * (1 - e))
    d = ImageDraw.Draw(fr)
    d.rounded_rectangle([W / 2 - bw_, ybar, W / 2 + bw_, ybar + 8], 4, fill=YELLOW)


def with_cap(f, cap_lines, size=CAP_SIZE):
    if not cap_lines:
        return f
    lay = shadow_add(cap_layer(cap_lines, size), 13, 175, 8)

    def g(fr, lt, dur):
        f(fr, lt, dur)
        draw_cap(fr, lay, lt)
    return g


# ------------------------------------------------------------------ backgrounds
def _bg(c1, c2, glow, gpos=(0.5, 0.28), rays=True):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    glowim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glowim)
    gx, gy = gpos[0] * W, gpos[1] * H
    gd.ellipse([gx - 760, gy - 760, gx + 760, gy + 760], fill=glow + (44,))
    gd.ellipse([gx - 330, gy - 330, gx + 330, gy + 330], fill=glow + (40,))
    glowim = glowim.filter(ImageFilter.GaussianBlur(170))
    img = Image.alpha_composite(img.convert("RGBA"), glowim)
    if rays:
        st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        for i in range(-H, W + H, 170):
            sd.line([(i, 0), (i + H, H)], fill=(255, 255, 255, 3), width=36)
        img = Image.alpha_composite(img, st)
    return img


BG = {}
OV = []
SCRIM = None
TOPSCRIM = None
RINGS = None


def init_bg():
    global SCRIM, TOPSCRIM, RINGS
    BG["ink"] = _bg((10, 6, 18), (26, 12, 40), (255, 72, 168))
    BG["red"] = _bg((26, 6, 14), (52, 10, 24), (255, 84, 96), (0.5, 0.24))
    BG["gold"] = _bg((19, 13, 5), (38, 26, 8), (255, 200, 0), (0.5, 0.24))
    BG["plum"] = _bg((14, 7, 24), (34, 13, 48), (188, 96, 255), (0.5, 0.26))
    BG["deep"] = _bg((6, 5, 12), (14, 10, 26), (90, 70, 220), (0.5, 0.30), rays=False)

    rng = np.random.default_rng(77)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1.0 - 0.62 * np.clip(((xx - W / 2) ** 2 / (W * 0.78) ** 2 +
                              (yy - H / 2) ** 2 / (H * 0.86) ** 2) - 0.25, 0, 1) ** 1.1
    for i in range(3):
        n = rng.normal(0, 9, (H, W)).astype(np.float32)
        ov = np.zeros((H, W, 4), dtype=np.uint8)
        ov[:, :, 3] = np.clip(240 * (1.0 - v) + n, 0, 255).astype(np.uint8)
        OV.append(Image.fromarray(ov, "RGBA"))

    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    y0 = 1140
    for i in range(H - y0):
        gd.line([(0, y0 + i), (W, y0 + i)], fill=(4, 3, 8, int(238 * (i / (H - y0)) ** 1.5)))
    for i in range(0, 360):
        a = int(170 * (1 - i / 360) ** 1.6)
        gd.line([(0, i), (W, i)], fill=(4, 3, 8, a))
    SCRIM = g

    rings = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rings)
    cy = 660
    for r in range(9, 0, -1):
        rr = 150 + r * 78
        rd.ellipse([W / 2 - rr, cy - rr, W / 2 - rr + 2 * rr, cy - rr + 2 * rr],
                   outline=(255, 229, 0, 16), width=2)
    RINGS = rings


def bg_for(shot):
    return BG.get(shot.bg, BG["ink"])


# ------------------------------------------------------------------ shared mini helpers
def pill(text, size=34, fg=INK, bg=YELLOW, padx=30, pady=14, weight=800, font="ui"):
    if font == "a":
        w = int(atw(text, size)) + padx * 2
    else:
        w = int(tw(text, size, weight)) + padx * 2
    h = int(size * 1.12) + pady * 2
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg)
    if font == "a":
        d.text((w / 2, h / 2 - 2), text, font=A(size), fill=fg, anchor="mm")
    else:
        d.text((w / 2, h / 2 - 1), text, font=F(size, weight), fill=fg, anchor="mm")
    return lay


def chip_outline(text, size=40, fg=WHITE, line=CORAL, bg=(26, 14, 20, 255)):
    w = int(tw(text, size, 800)) + 56
    h = int(size * 1.2) + 28
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg, outline=line, width=3)
    d.text((w / 2, h / 2 - 1), text, font=F(size, 800), fill=fg, anchor="mm")
    return lay


def card_layer(w, h, fill=(20, 20, 30, 246), outline=(74, 74, 96, 255), r=44, width=4):
    lay = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 38, 30 + w, 38 + h], r, fill=(0, 0, 0, 180))
    sh = sh.filter(ImageFilter.GaussianBlur(20))
    lay.alpha_composite(sh)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([30, 30, 30 + w - 1, 30 + h - 1], r, fill=fill, outline=outline, width=width)
    return lay, 30


def paste_card(fr, lay, off, cx, cy, alpha=1.0, dy=0):
    paste_c(fr, lay, cx, cy + dy - off, alpha=alpha)


# ------------------------------------------------------------------ chat panel builder
def build_chat_base(pw, ph, room, sub):
    lay = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 44, fill=255)
    body = Image.new("RGBA", (pw, ph), (16, 16, 24, 250))
    bd = ImageDraw.Draw(body)
    bd.rectangle([0, 0, pw, 118], fill=(26, 26, 38, 255))
    bd.line([(0, 117), (pw, 117)], fill=(58, 58, 80, 255), width=2)
    bd.text((40, 58), "‹", font=F(72, 800), fill=(224, 228, 242), anchor="lm")
    bd.ellipse([112, 28, 174, 90], fill=(64, 66, 92))
    bd.text((143, 59), room[0], font=F(36, 900), fill=(222, 226, 242), anchor="mm")
    rsz = 42
    while rsz > 28 and tw(room, rsz, 800) > pw - 196 - 96:
        rsz -= 1
    bd.text((196, 44), room, font=F(rsz, 800), fill=(240, 242, 250), anchor="lm")
    bd.text((196, 86), sub, font=F(27, 600), fill=(146, 152, 172), anchor="lm")
    for k in range(3):
        bd.ellipse([pw - 62, 46 + k * 14, pw - 52, 56 + k * 14], fill=(200, 204, 220))
    lay.paste(body, (0, 0), mask)
    d.rounded_rectangle([2, 2, pw - 3, ph - 3], 44, outline=(76, 76, 100, 255), width=4)
    return lay


def panel_shadow_layer(pw, ph):
    lay = Image.new("RGBA", (pw + 120, ph + 120), (0, 0, 0, 0))
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 78, 60 + pw, 78 + ph], 44, fill=(0, 0, 0, 190))
    return sh.filter(ImageFilter.GaussianBlur(30))


def wrap(s, size, maxw, weight=600):
    out = []
    for raw in s.split("\n"):
        cur = ""
        for w in raw.split(" "):
            trial = w if not cur else cur + " " + w
            if tw(trial, size, weight) > maxw and cur:
                out.append(cur)
                cur = w
            else:
                cur = trial
        out.append(cur)
    return out


def make_bubble(text, side, fs=50, maxw=640, name=None):
    if text == "😂":
        em = emoji_img("😂", 96)
        bw = em.size[0] + 60
        bh = em.size[1] + 30
        name_h = int(fs * 0.86) if name else 0
        img = Image.new("RGBA", (bw, name_h + bh), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        if name:
            d.text((6, 0), name, font=F(int(fs * 0.60), 700), fill=(170, 176, 196), anchor="la")
        d.rounded_rectangle([0, name_h, bw - 1, name_h + bh - 1], int(fs * 0.42), fill=(46, 48, 64))
        img.alpha_composite(em, ((bw - em.size[0]) // 2, name_h + (bh - em.size[1]) // 2))
        return img, bw, bh, name_h
    lines = wrap(text, fs, maxw, 600)
    lh = int(fs * 1.34)
    px, py = 30, 19
    tmax = max(tw(l, fs, 600) for l in lines)
    bw = int(tmax + px * 2)
    bh = int(lh * len(lines) + py * 2)
    name_h = int(fs * 0.86) if name else 0
    img = Image.new("RGBA", (bw, name_h + bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if name:
        d.text((6, 0), name, font=F(int(fs * 0.60), 700), fill=(170, 176, 196), anchor="la")
    if side == "out":
        fill, tcol = (254, 229, 0), (30, 24, 4)
    else:
        fill, tcol = (46, 48, 64), (242, 244, 252)
    d.rounded_rectangle([0, name_h, bw - 1, name_h + bh - 1], int(fs * 0.42), fill=fill)
    for i, l in enumerate(lines):
        d.text((px, name_h + py + i * lh + lh // 2), l, font=F(fs, 600), fill=tcol, anchor="lm")
    return img, bw, bh, name_h


def make_sys(text, fs=33, hl=None):
    w = int(tw(text, fs, 700)) + 56
    h = int(fs * 1.5) + 18
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if hl:
        d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(84, 30, 30, 255), outline=hl, width=4)
        tc = (255, 214, 206)
    else:
        d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(52, 54, 72, 255))
        tc = (210, 214, 230)
    d.text((w / 2, h / 2 - 1), text, font=F(fs, 700), fill=tc, anchor="mm")
    return img, w, h



def make_photo(text, name=None, fs=40):
    """사진 첨부 버블 — 원형 테이블 위 접시 4개 + 캡션."""
    bw, bh = 440, 300
    name_h = int(fs * 0.86) if name else 0
    img = Image.new("RGBA", (bw, name_h + bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if name:
        d.text((6, 0), name, font=F(int(fs * 0.60), 700), fill=(170, 176, 196), anchor="la")
    y0 = name_h
    d.rounded_rectangle([0, y0, bw - 1, y0 + bh - 1], int(fs * 0.42), fill=(46, 48, 64))
    fx0, fy0, fx1, fy1 = 14, y0 + 14, bw - 14, y0 + bh - 66
    d.rounded_rectangle([fx0, fy0, fx1, fy1], 22, fill=(66, 46, 38))
    cx, cy = bw // 2, (fy0 + fy1) // 2 + 6
    d.ellipse([cx - 152, cy - 68, cx + 152, cy + 68], fill=(116, 84, 58))
    for px, py in ((cx - 80, cy - 12), (cx, cy - 34), (cx + 80, cy - 12), (cx, cy + 22)):
        d.ellipse([px - 27, py - 17, px + 27, py + 17], fill=(244, 242, 236),
                  outline=(198, 194, 186), width=3)
        d.ellipse([px - 12, py - 8, px + 12, py + 8], fill=(226, 178, 112))
    ts = 36
    while ts > 24 and atw(text.upper(), ts) > bw - 60:
        ts -= 2
    d.text((bw // 2, y0 + bh - 34), text.upper(), font=A(ts), fill=(244, 246, 252), anchor="mm")
    return img, bw, name_h + bh

def make_voice(dur_text, name=None, fs=46):
    """들어오는 보이스노트 버블 — 재생 버튼 + 파형 + 길이(4:52)."""
    bw, bh = 540, 102
    name_h = int(fs * 0.86) if name else 0
    img = Image.new("RGBA", (bw, name_h + bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if name:
        d.text((6, 0), name, font=F(int(fs * 0.60), 700), fill=(170, 176, 196), anchor="la")
    d.rounded_rectangle([0, name_h, bw - 1, name_h + bh - 1], int(fs * 0.42), fill=(46, 48, 64))
    cx, cy = 48, name_h + bh // 2
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=YELLOW)
    d.polygon([(cx - 7, cy - 11), (cx - 7, cy + 11), (cx + 12, cy)], fill=INK)
    rs = np.random.default_rng(31)
    x = 92
    for i in range(26):
        hh = int(10 + 26 * abs(math.sin(i * 0.55)) * (0.55 + 0.45 * rs.random()))
        col = LIME if i <= 5 else (132, 138, 164)
        d.rounded_rectangle([x, cy - hh, x + 5, cy + hh], 3, fill=col)
        x += 13
    d.text((bw - 26, cy - 1), dur_text, font=F(34, 800), fill=(238, 240, 250), anchor="rm")
    return img, bw, bh, name_h


def chat_drawer(room, sub, items, fs=50, maxw=640, panel=PANEL, at=None, hl=None, gap=24, top_pad=26,
                typing_name="Milo", sys_fs=33):
    """items: list of (side, name, text). side: in/out/sys/typing"""
    hl = hl or {}
    x0, y0, x1, y1 = panel
    PW, PH = x1 - x0, y1 - y0
    base = build_chat_base(PW, PH, room, sub)
    shadow = panel_shadow_layer(PW, PH)
    entries = []
    prev_name = None
    for i, (side, name, text) in enumerate(items):
        if side == "sys":
            img, w, h = make_sys(text, sys_fs, hl.get(i))
            entries.append({"img": img, "w": w, "h": h, "box": (0, 0, w, h), "side": "sys"})
            prev_name = None
            continue
        if side == "badge":
            img, w, h = make_promise_badge(text, sys_fs)
            entries.append({"img": img, "w": w, "h": h, "box": (0, 0, w, h), "side": "badge"})
            prev_name = None
            continue
        if side == "photo":
            img, bw, bh = make_photo(text, name, fs)
            entries.append({"img": img, "w": bw, "h": bh, "box": (0, 0, bw, bh), "side": "photo"})
            prev_name = None
            continue
        if side == "typing":
            entries.append({"img": None, "w": 240, "h": 124, "box": (0, 32, 240, 124), "side": "typing"})
            prev_name = None
            continue
        if side == "voice":
            nm = name if name != prev_name else None
            if name:
                prev_name = name
            img, bw, bh, nh = make_voice(text, nm, fs)
            entries.append({"img": img, "w": bw, "h": nh + bh, "box": (0, nh, bw, nh + bh), "side": "voice"})
            continue
        nm = name if (side == "in" and name != prev_name) else None
        if name:
            prev_name = name
        if side == "out":
            prev_name = None
        img, bw, bh, nh = make_bubble(text, side, fs, maxw, nm)
        entries.append({"img": img, "w": bw, "h": nh + bh, "box": (0, nh, bw, nh + bh), "side": side})
    total = sum(e["h"] for e in entries) + gap * (len(entries) - 1)
    avail = PH - 118 - 30
    y = 118 + 24 + max(0, (avail - total) // 2)
    for e in entries:
        if e["side"] in ("sys", "badge"):
            e["x"] = (PW - e["w"]) // 2
        elif e["side"] in ("in", "typing", "voice", "photo"):
            e["x"] = 40
        else:
            e["x"] = PW - 40 - e["w"]
        e["y"] = int(y)
        y += e["h"] + gap
    if at is None:
        at = [0.12 + i * 0.22 for i in range(len(entries))]

    def f(fr, lt, dur):
        fr.alpha_composite(shadow, (x0 - 60, y0 - 60))
        fr.alpha_composite(base, (x0, y0))
        d = ImageDraw.Draw(fr)
        for i, e in enumerate(entries):
            t = at[i] if i < len(at) else at[-1] + (i - len(at) + 1) * 0.2
            if lt < t:
                continue
            p = ease_out(clamp01((lt - t) / 0.16))
            ax, ay = x0 + e["x"], y0 + e["y"]
            if e["side"] == "typing":
                lay = Image.new("RGBA", (240, 92), (0, 0, 0, 0))
                td = ImageDraw.Draw(lay)
                td.rounded_rectangle([0, 0, 238, 90], 40, fill=(46, 48, 64, 255))
                for k in range(3):
                    a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(lt * 8.5 - k * 0.9))
                    c = int(205 * a + 40)
                    td.ellipse([66 + k * 44, 30, 100 + k * 44, 64], fill=(c, c, c + 12))
                fr.alpha_composite(lay, (int(ax), int(ay + 32)))
                d.text((ax + 6, ay), typing_name, font=F(30, 700), fill=(170, 176, 196), anchor="la")
            else:
                img = e["img"]
                sc = 1.0 + 0.09 * (1 - p)
                if sc > 1.003:
                    img = img.resize((int(img.size[0] * sc), int(img.size[1] * sc)), Image.LANCZOS)
                fr.alpha_composite(img, (int(ax - (img.size[0] - e["w"]) / 2), int(ay - (img.size[1] - e["h"]) / 2)))
                if i in hl and p > 0.5 and e["side"] != "sys":
                    bx0, by0, bx1, by1 = e["box"]
                    d.rounded_rectangle([ax + bx0 + 1, ay + by0 + 2, ax + bx1 - 1, ay + by1 - 2],
                                        int(fs * 0.42), outline=hl[i], width=6)
    return f


EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
_EMOJI_CACHE = {}


def emoji_img(ch="😂", px=96):
    """Noto Color Emoji 렌더 → px 크기 RGBA 이미지."""
    key = (ch, px)
    if key in _EMOJI_CACHE:
        return _EMOJI_CACHE[key]
    f = ImageFont.truetype(EMOJI_FONT, 109)
    tmp = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((110, 110), ch, font=f, anchor="mm", embedded_color=True)
    bb = tmp.getbbox()
    tmp = tmp.crop(bb)
    sc = px / max(tmp.size)
    tmp = tmp.resize((max(1, int(tmp.size[0] * sc)), max(1, int(tmp.size[1] * sc))), Image.LANCZOS)
    _EMOJI_CACHE[key] = tmp
    return tmp


def _big(text, size, color, maxw=1000, rot=0, shadow=(16, 185, 10)):
    """Anton 한 줄 레이어 — maxw에 맞게 자동 축소."""
    s = int(size)
    while s > 36 and atw(text, s) > maxw:
        s -= 2
    w = int(atw(text, s)) + 140
    l = Image.new("RGBA", (max(w, 420), int(s * 1.32)), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l), (l.size[0] / 2, s * 0.66), text, s, color, anchor="mm")
    if rot:
        l = l.rotate(rot, resample=Image.BICUBIC, expand=True)
    return shadow_add(l, *shadow)


def _sub(text, size, color=GREY, maxw=1000):
    """Anton 보조 한 줄 — 폭에 맞게 자동 축소."""
    s = int(size)
    while s > 30 and atw(text, s) > maxw:
        s -= 2
    l = Image.new("RGBA", (1080, 110), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l), (540, 55), text, s, color, anchor="mm")
    return l


def _rowfit(d, xy, s, size, fill, weight, maxw, anchor="ra"):
    sz = int(size)
    while sz > 22 and tw(s, sz, weight) > maxw:
        sz -= 1
    d.text(xy, s, font=F(sz, weight), fill=fill, anchor=anchor)


def _blend(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))




# ---------------------------------------------------------------- promise cards
def _glass_glyph(d, cx, cy, r, col):
    """가짜 ‘한 잔’ 글리프 — 컵 + 액체선 + 빨대."""
    w = max(2, int(r * 0.24))
    d.line([(cx - r * 0.74, cy - r * 0.74), (cx + r * 0.74, cy - r * 0.74),
            (cx + r * 0.46, cy + r * 0.86), (cx - r * 0.46, cy + r * 0.86),
            (cx - r * 0.74, cy - r * 0.74)], fill=col, width=w)
    d.line([(cx - r * 0.60, cy - r * 0.10), (cx + r * 0.60, cy - r * 0.10)], fill=col, width=w)
    d.line([(cx + r * 0.10, cy - r * 0.72), (cx + r * 0.62, cy - r * 1.16)], fill=col, width=w)


def make_promise_badge(text, fs=31):
    """‘원 드링크 배지’ — (🥃) ONE DRINK #3 · FRI 9:34 PM"""
    w = int(tw(text, fs, 800)) + 104
    h = int(fs * 1.5) + 18
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(38, 12, 30, 255),
                        outline=(255, 72, 168, 255), width=3)
    cx, cy = 36, h // 2
    d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=PINK)
    _glass_glyph(d, cx, cy, 9, INK)
    d.text((76, h // 2 - 1), text, font=F(fs, 800), fill=(255, 198, 228), anchor="lm")
    return img, w, h


def _promise_card(kind, when, quote, rows, footer, accent=PINK, status="PROMISE #1",
                  status_col=CYAN, team="THE FIREPIT CLUB · FRI NIGHT"):
    """가상 ‘약속 카드’ (940×576). rows: [(label, value), ...] 4행."""
    CW, CH = 940, 576
    lay = Image.new("RGBA", (CW + 60, CH + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + CW, 40 + CH], 44, fill=(0, 0, 0, 190))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    lay.alpha_composite(sh)
    body = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=(24, 13, 30, 255))
    _rowfit(bd, (44, 24), f"{kind} · {when}", 30, (240, 242, 250), 800, 600, anchor="la")
    sw = int(tw(status, 23, 800)) + 40
    sc_fill = (60, 20, 24, 255) if status_col == CORAL else (36, 16, 46, 255)
    bd.rounded_rectangle([CW - 44 - sw, 20, CW - 44, 64], 22, fill=sc_fill, outline=status_col, width=3)
    bd.text((CW - 44 - sw / 2, 42), status, font=F(23, 800), fill=status_col, anchor="mm")
    bd.line([(36, 80), (CW - 36, 80)], fill=(92, 52, 96, 255), width=2)
    bd.text((44, 92), team, font=F(24, 800), fill=(206, 150, 200), anchor="la")
    qs = 76
    while qs > 34 and atw(quote, qs) > CW - 88:
        qs -= 2
    bd.text((44, 122), quote, font=A(qs), fill=WHITE, anchor="la")
    for i, (label, val) in enumerate(rows):
        y = 206 + i * 68
        bd.rounded_rectangle([28, y, CW - 28, y + 60], 20, fill=(42, 24, 48, 255))
        _rowfit(bd, (56, y + 30), label, 25, (198, 172, 204), 800, 320, anchor="lm")
        _rowfit(bd, (CW - 56, y + 29), val, 37, accent, 800, 480, anchor="rm")
    bd.rounded_rectangle([44, CH - 88, CW - 44, CH - 24], 20, fill=(36, 20, 42, 255))
    _rowfit(bd, (CW / 2, CH - 56), footer, 25, (214, 204, 224), 800, CW - 120, anchor="mm")
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=255)
    lay.paste(body, (30, 30), mask)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([31, 31, 30 + CW - 1, 30 + CH - 1], 44, outline=(122, 74, 118, 255), width=4)
    return lay


def _night_log():
    """THE NIGHT LOG — 8번의 ‘한 잔’ 약속 전부(940×900)."""
    CW, CH = 940, 900
    lay = Image.new("RGBA", (CW + 60, CH + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + CW, 40 + CH], 44, fill=(0, 0, 0, 190))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    lay.alpha_composite(sh)
    body = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=(24, 13, 30, 255))
    bd.text((44, 24), "THE NIGHT LOG", font=F(32, 800), fill=(240, 242, 250), anchor="la")
    bd.text((CW - 44, 29), "8 PROMISES · 0 EXITS", font=F(24, 700), fill=(176, 158, 190), anchor="ra")
    bd.line([(36, 80), (CW - 36, 80)], fill=(92, 52, 96, 255), width=2)
    rows = [
        ("01", "“ok but one drink only. then i'm gone. 7 am shift”", "FRI 4:15 PM"),
        ("02", "“here!! one drink. then i'm out.”", "FRI 8:58 PM"),
        ("03", "“ok that was one. ok. one more then i'm gone.”", "FRI 9:34 PM"),
        ("04", "“ok last one. i'm leaving at 10:30.”", "FRI 10:11 PM"),
        ("05", "“ok 10:30 was a lie. one more. then i go.”", "FRI 10:52 PM"),
        ("06", "“ok one more and then i'm actually leaving.”", "FRI 11:47 PM"),
        ("07", "“ok one more. then home. i swear.”", "SAT 12:38 AM"),
        ("08", "“ok final one. then i'm gone for real.”", "SAT 1:26 AM"),
    ]
    for i, (num, q, when) in enumerate(rows):
        y = 84 + i * 94
        bd.rounded_rectangle([24, y, CW - 24, y + 86], 18, fill=(42, 24, 48, 255))
        bd.rounded_rectangle([38, y + 22, 38 + 38, y + 60], 10, fill=(70, 34, 62, 255))
        bd.text((57, y + 41), num, font=F(20, 800), fill=(236, 240, 250), anchor="mm")
        _rowfit(bd, (90, y + 20), q, 27, (244, 246, 252), 800, 580, anchor="la")
        _rowfit(bd, (90, y + 56), "NO EXIT", 18, CORAL, 800, 580, anchor="la")
        _rowfit(bd, (CW - 44, y + 30), when, 24, PINK, 800, 240, anchor="rm")
        _rowfit(bd, (CW - 44, y + 58), "“ONE DRINK”", 18, (198, 172, 204), 800, 240, anchor="rm")
    _rowfit(bd, (CW / 2, CH - 34), "8 “ONE DRINK”S · 6 HOURS 4 MINUTES · STILL THERE AT 3:02 AM",
            22, (186, 168, 196), 800, CW - 60, anchor="mm")
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=255)
    lay.paste(body, (30, 30), mask)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([31, 31, 30 + CW - 1, 30 + CH - 1], 44, outline=(122, 74, 118, 255), width=4)
    return lay


def _one_drink_ledger():
    """THE ONE-DRINK LEDGER (940×800)."""
    CW, CH = 940, 800
    lay = Image.new("RGBA", (CW + 60, CH + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + CW, 40 + CH], 44, fill=(0, 0, 0, 190))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    lay.alpha_composite(sh)
    body = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=(24, 13, 30, 255))
    bd.text((44, 24), "THE ONE-DRINK LEDGER", font=F(32, 800), fill=(240, 242, 250), anchor="la")
    bd.text((CW - 44, 29), "THE FIREPIT CLUB · 5 FRIENDS", font=F(24, 700), fill=(176, 158, 190), anchor="ra")
    bd.line([(36, 80), (CW - 36, 80)], fill=(92, 52, 96, 255), width=2)
    rows = [
        ("THE NIGHT", "FRI · FIREPIT · 8 PM · BRING A CHAIR", "1", YELLOW),
        ("“ONE DRINK” PROMISES", "4:15 · 8:58 · 9:34 · 10:11 · 10:52 · 11:47 · 12:38 · 1:26", "8", PINK),
        ("PROMISED OUT", "FRI 10:30 PM · “I'M LEAVING AT 10:30”", "1", CYAN),
        ("ACTUAL EXIT", "STILL THERE AT 3:02 AM", "0", CORAL),
        ("SINCE HE ARRIVED", "8:58 PM → 3:02 AM", "6H 04M", CYAN),
        ("UNTIL THE 7 AM SHIFT", "3:02 AM → 7:00 AM", "3H 58M", CORAL),
    ]
    for i, (nm, sub, val, col) in enumerate(rows):
        y = 92 + i * 84
        bd.rounded_rectangle([28, y, CW - 28, y + 76], 20, fill=(42, 24, 48, 255))
        _rowfit(bd, (56, y + 10), nm, 26, (240, 242, 250), 800, CW - 112 - 250, anchor="la")
        _rowfit(bd, (56, y + 42), sub, 21, (176, 158, 190), 700, CW - 112 - 250, anchor="la")
        _rowfit(bd, (CW - 56, y + 36), val, 42, col, 800, 250, anchor="rm")
    bd.rounded_rectangle([28, 604, CW - 28, 716], 24, fill=(60, 20, 34, 255), outline=CORAL, width=3)
    bd.text((56, 618), "THE SCORE", font=F(26, 800), fill=CORAL, anchor="la")
    _rowfit(bd, (56, 654), "8 PROMISES · 6H 04M · STILL THERE AT 3:02 AM", 23, (226, 214, 228), 800,
            CW - 112 - 280, anchor="la")
    sc_sz = 46
    while sc_sz > 26 and atw("0 EXITS", sc_sz) > 270:
        sc_sz -= 2
    bd.text((CW - 56, 658), "0 EXITS", font=A(sc_sz), fill=YELLOW, anchor="rm")
    _rowfit(bd, (CW / 2, CH - 30), "8 PROMISES · 6 HOURS 4 MINUTES · 0 EXITS · STILL THERE AT 3:02 AM",
            22, (176, 158, 190), 700, CW - 80, anchor="mm")
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CH - 1], 44, fill=255)
    lay.paste(body, (30, 30), mask)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([31, 31, 30 + CW - 1, 30 + CH - 1], 44, outline=(122, 74, 118, 255), width=4)
    return lay


# ---------------------------------------------------------------- COURSE 01 · THE PROMISE
def sc_hook1(cap):
    kick = pill("TALKHAEBU · SINGLE-VILLAIN ROAST", 34, INK, YELLOW, 34, 15)
    kick = shadow_add(kick, 10, 120, 6)
    l1 = _big("EVERY GROUP CHAT", 94, WHITE, 980, shadow=(14, 170, 9))
    l2 = _big("HAS ONE:", 112, WHITE, 1040, shadow=(14, 170, 9))
    l3 = _big("“ONE DRINK”", 150, YELLOW, 1020, shadow=(16, 190, 10))
    l4 = _big("NEVER-LEAVER", 172, WHITE, 1000, rot=-3, shadow=(22, 190, 14))
    chip = chip_outline("8 “ONE DRINK”S · 6H 04M · 0 EXITS", 44, (255, 214, 230), PINK,
                        bg=(34, 12, 30, 255))
    chip = shadow_add(chip, 12, 150, 8)

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 322, alpha=clamp01(lt / 0.16), dy=int(16 * (1 - clamp01(lt / 0.16))))
        e1 = ease_out(clamp01(lt / 0.22))
        paste_c(fr, l1, W / 2, 440 + int(30 * (1 - e1)), alpha=e1)
        e2 = ease_out(clamp01((lt - 0.10) / 0.20))
        paste_c(fr, l2, W / 2, 560 + int(26 * (1 - e2)), alpha=e2)
        e3 = ease_out(clamp01((lt - 0.24) / 0.22))
        paste_c(fr, l3, W / 2, 722 + int(24 * (1 - e3)), alpha=e3, scale=1.12 - 0.12 * e3)
        e4 = ease_out(clamp01((lt - 0.42) / 0.22))
        paste_c(fr, l4, W / 2, 898 + int(26 * (1 - e4)), alpha=e4, scale=1.22 - 0.22 * e4)
        e5 = ease_out(clamp01((lt - 0.62) / 0.20))
        if e5 > 0:
            paste_c(fr, chip, W / 2, 1104 + int(14 * (1 - e5)), alpha=e5)
    return with_cap(f, cap)


def sc_sp1(cap):
    items = [("sys", None, "FRIDAY · 4:12 PM"),
             ("in", "Ari", "firepit at ours tonight. 8 pm. bring a chair"),
             ("out", "You", "in!!"),
             ("in", "Sana", "in!!"),
             ("in", "Dev", "i'm in"),
             ("in", "Milo", "ok but ONE drink only. then i'm gone. 7 am shift"),
             ("badge", None, "ONE DRINK #1 · FRI 4:15 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=34, gap=10, maxw=720,
                       at=[0.03, 0.06, 0.22, 0.32, 0.40, 0.48, 0.72])
    return with_cap(base, cap)


def sc_sp2(cap):
    kick = pill("FRI 4:15 PM · THE PACT", 40, INK, YELLOW, 32, 14)
    kick = shadow_add(kick, 10, 120, 6)
    q = _big("“ONE DRINK ONLY”", 146, WHITE, 1020, shadow=(16, 180, 10))
    card = _promise_card("PROMISE CARD 01", "FRI 4:15 PM", "“ONE DRINK ONLY”",
                         [("THE PLAN", "FIREPIT · FRI 8 PM"),
                          ("SAID BY", "MILO · FRI 4:15 PM"),
                          ("PROMISED", "ONE DRINK ONLY"),
                          ("EXIT PLAN", "RIGHT AFTER THAT")],
                         "1 PROMISE · 1 DRINK · 7 AM SHIFT", PINK, "PROMISE #1", CYAN)
    res = _big("“ONE DRINK ONLY” · 7 AM SHIFT →", 96, CORAL, 1000, shadow=(16, 180, 10))

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 292, alpha=clamp01(lt / 0.16), dy=int(14 * (1 - clamp01(lt / 0.16))))
        e1 = ease_out(clamp01((lt - 0.04) / 0.20))
        paste_c(fr, q, W / 2, 402 + int(24 * (1 - e1)), alpha=e1, scale=1.14 - 0.14 * e1)
        e2 = ease_out(clamp01((lt - 0.20) / 0.24))
        paste_c(fr, card, W / 2, 792 + int(30 * (1 - e2)), alpha=e2)
        e3 = ease_out(clamp01((lt - 0.62) / 0.20))
        paste_c(fr, res, W / 2, 1166 + int(20 * (1 - e3)), alpha=e3)
    return with_cap(f, cap)


def sc_sp3(cap):
    items = [("sys", None, "FRIDAY · 8:58 PM"),
             ("in", "Milo", "here!! one drink. then i'm out."),
             ("in", "Ari", "you said that at 4:15."),
             ("badge", None, "ONE DRINK #2 · FRI 8:58 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=40, gap=14, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.62])
    return with_cap(base, cap)


# ---------------------------------------------------------------- COURSE 02 · THE LOOP
def sc_ch1(cap):
    items = [("sys", None, "FRIDAY · 9:34 PM"),
             ("in", "Milo", "ok that was one. ok. ONE more then i'm gone."),
             ("in", "Sana", "you said one drink"),
             ("badge", None, "ONE DRINK #3 · FRI 9:34 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=38, gap=13, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.60])
    return with_cap(base, cap)


def sc_ch2(cap):
    items = [("sys", None, "FRIDAY · 10:11 PM"),
             ("in", "Milo", "ok last one. i'm leaving at 10:30."),
             ("in", "Dev", "10:30. noted."),
             ("badge", None, "ONE DRINK #4 · LEAVING 10:30 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=40, gap=14, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.60])
    return with_cap(base, cap)


def sc_ch3(cap):
    items = [("sys", None, "FRIDAY · 10:52 PM"),
             ("in", "Milo", "ok 10:30 was a lie. ONE more. then i go."),
             ("out", "You", "it's 10:52."),
             ("badge", None, "ONE DRINK #5 · FRI 10:52 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=38, gap=13, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.62])
    return with_cap(base, cap)


def sc_ch4(cap):
    items = [("sys", None, "FRIDAY · 11:47 PM"),
             ("in", "Milo", "ok ONE more and then i'm actually leaving."),
             ("in", "Sana", "you promised. 10:30."),
             ("badge", None, "ONE DRINK #6 · FRI 11:47 PM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=38, gap=13, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.60])
    return with_cap(base, cap)


def sc_ch5(cap):
    items = [("sys", None, "SATURDAY · 12:38 AM"),
             ("in", "Ari", "it's saturday now. it's 12:38."),
             ("in", "Milo", "ok ONE more. then home. i swear."),
             ("badge", None, "ONE DRINK #7 · SAT 12:38 AM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=38, gap=13, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.62])
    return with_cap(base, cap)


# ---------------------------------------------------------------- COURSE 03 · THE NIGHT LEDGER
def sc_sr1(cap):
    kick = pill("FRI 10:11 PM · THE CURFEW", 40, INK, YELLOW, 32, 14)
    kick = shadow_add(kick, 10, 120, 6)
    q = _big("“I'M LEAVING AT 10:30.”", 116, WHITE, 1020, shadow=(16, 180, 10))
    card = _promise_card("CURFEW CARD", "FRI 10:11 PM", "“I'M LEAVING AT 10:30.”",
                         [("THE NIGHT", "FIREPIT · FRI 8 PM"),
                          ("PROMISED OUT", "FRI · 10:30 PM"),
                          ("CLOCK NOW", "PAST MIDNIGHT"),
                          ("OUT THE DOOR", "0 TIMES")],
                         "3 PROMISES LATER · STILL THERE", CYAN, "CURFEW 10:30 PM", CORAL)
    res = _big("10:30 PM · STILL HERE →", 108, CORAL, 1000, shadow=(16, 180, 10))

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 292, alpha=clamp01(lt / 0.16), dy=int(14 * (1 - clamp01(lt / 0.16))))
        e1 = ease_out(clamp01((lt - 0.04) / 0.20))
        paste_c(fr, q, W / 2, 402 + int(24 * (1 - e1)), alpha=e1, scale=1.12 - 0.12 * e1)
        e2 = ease_out(clamp01((lt - 0.20) / 0.24))
        paste_c(fr, card, W / 2, 792 + int(30 * (1 - e2)), alpha=e2)
        e3 = ease_out(clamp01((lt - 0.62) / 0.20))
        paste_c(fr, res, W / 2, 1166 + int(20 * (1 - e3)), alpha=e3)
    return with_cap(f, cap)


def sc_sr2(cap):
    items = [("sys", None, "SATURDAY · 1:26 AM"),
             ("in", "Milo", "ok FINAL one. then i'm gone for real."),
             ("in", "Dev", "that's eight, milo."),
             ("badge", None, "ONE DRINK #8 · SAT 1:26 AM")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=38, gap=13, maxw=700,
                       at=[0.03, 0.06, 0.34, 0.62])
    return with_cap(base, cap)


def sc_sr3(cap):
    items = [("sys", None, "SATURDAY · 2:14 AM"),
             ("in", "Milo", "wait where are we going next?? i'm not even tired"),
             ("in", "Sana", "milo it's 2:14 am"),
             ("badge", None, "2:14 AM · STILL THERE")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=36, gap=12, maxw=700,
                       at=[0.03, 0.06, 0.40, 0.66])
    return with_cap(base, cap)


def sc_sr4(cap):
    items = [("sys", None, "SATURDAY · 3:02 AM"),
             ("in", "Milo", "so next friday same time??"),
             ("in", "Sana", "you said one drink at 4:15. it's 3:02 am."),
             ("in", "Dev", "6 hours 4 minutes. since 8:58."),
             ("badge", None, "STILL THERE · 0 EXITS")]
    base = chat_drawer("The Firepit Club", "5 friends", items, fs=34, gap=10, maxw=720,
                       at=[0.03, 0.06, 0.26, 0.56, 0.82])
    return with_cap(base, cap)


def sc_sr5(cap):
    top = pill("FRI 8:58 PM → SAT 3:02 AM", 40, INK, YELLOW, 32, 14)
    top = shadow_add(top, 10, 130, 6)
    l1 = _big("8 “ONE DRINK”S", 190, PINK, 980, shadow=(18, 190, 12))
    l2 = _big("6 HOURS 4 MINUTES", 112, WHITE, 1000, shadow=(16, 185, 12))
    l3 = _big("STILL THERE", 176, CORAL, 1000, shadow=(16, 185, 12))
    chip = chip_outline("7 AM SHIFT IN 3H 58M", 42, (255, 214, 230), PINK,
                        bg=(34, 12, 30, 255))
    chip = shadow_add(chip, 12, 150, 8)
    sub = _sub("8 PROMISES · 6 HOURS 4 MINUTES · 0 EXITS · STILL THERE AT 3:02 AM", 46, GREY, 1000)

    def f(fr, lt, dur):
        paste_c(fr, top, W / 2, 322, alpha=clamp01(lt / 0.14), dy=int(14 * (1 - clamp01(lt / 0.14))))
        e1 = ease_out(clamp01((lt - 0.02) / 0.16))
        paste_c(fr, l1, W / 2, 486 + int(30 * (1 - e1)), alpha=e1, scale=1.22 - 0.22 * e1)
        e2 = ease_out(clamp01((lt - 0.20) / 0.16))
        paste_c(fr, l2, W / 2, 700 + int(20 * (1 - e2)), alpha=e2, scale=1.12 - 0.12 * e2)
        e3 = ease_out(clamp01((lt - 0.40) / 0.18))
        paste_c(fr, l3, W / 2, 892 + int(20 * (1 - e3)), alpha=e3, scale=1.10 - 0.10 * e3)
        e4 = ease_out(clamp01((lt - 0.58) / 0.16))
        if e4 > 0:
            paste_c(fr, chip, W / 2, 1068 + int(14 * (1 - e4)), alpha=e4)
        e5 = ease_out(clamp01((lt - 0.72) / 0.16))
        if e5 > 0:
            paste_c(fr, sub, W / 2, 1170 + int(14 * (1 - e5)), alpha=e5)
    return with_cap(f, cap)


def sc_sr6(cap):
    lay = _night_log()
    CY = 800
    kick = pill("THE NIGHT LOG", 36, INK, YELLOW, 32, 14)
    kick = shadow_add(kick, 10, 120, 6)

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 288, alpha=clamp01(lt / 0.16), dy=int(14 * (1 - clamp01(lt / 0.16))))
        e = ease_out(clamp01(lt / 0.24))
        paste_c(fr, lay, W / 2, CY + int(30 * (1 - e)), alpha=e)
    return with_cap(f, cap)


def sc_sr7(cap):
    lay = _one_drink_ledger()
    CY = 790
    kick = pill("THE ONE-DRINK LEDGER", 36, INK, YELLOW, 32, 14)
    kick = shadow_add(kick, 10, 120, 6)

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 302, alpha=clamp01(lt / 0.16), dy=int(14 * (1 - clamp01(lt / 0.16))))
        e = ease_out(clamp01(lt / 0.24))
        paste_c(fr, lay, W / 2, CY + int(30 * (1 - e)), alpha=e)
    return with_cap(f, cap)


# ---------------------------------------------------------------- COURSE 04 · THE VERDICT
def sc_verdict1(cap):
    chip = pill("TALKHAEBU VERDICT", 36, INK, YELLOW, 30, 13)
    chip = shadow_add(chip, 10, 120, 6)
    l1 = _big("THAT'S THE", 112, WHITE, 1000, shadow=(14, 170, 9))
    l2 = _big("“ONE DRINK”", 140, YELLOW, 1020, shadow=(16, 190, 12))
    l3 = _big("NEVER-LEAVER", 168, WHITE, 980, rot=-3, shadow=(22, 190, 14))

    def f(fr, lt, dur):
        paste_c(fr, chip, W / 2, 380, alpha=clamp01(lt / 0.2), dy=int(14 * (1 - clamp01(lt / 0.2))))
        p1 = ease_out(clamp01((lt - 0.06) / 0.20))
        paste_c(fr, l1, W / 2, 548 + int(26 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.22) / 0.20))
        paste_c(fr, l2, W / 2, 748 + int(24 * (1 - p2)), alpha=p2, scale=1.16 - 0.16 * p2)
        p3 = ease_out(clamp01((lt - 0.42) / 0.22))
        paste_c(fr, l3, W / 2, 982 + int(24 * (1 - p3)), alpha=p3, scale=1.22 - 0.22 * p3)
    return with_cap(f, cap)


def sc_verdict2(cap):
    top = Image.new("RGBA", (900, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((450, 50), "THE VERDICT, PART ONE", font=F(40, 800), fill=GREY, anchor="mm")
    l1 = _big("8 “ONE DRINK”S", 196, WHITE, 1000, shadow=(18, 190, 12))
    l2 = _big("0 EXITS", 220, YELLOW, 1020, shadow=(16, 180, 10))
    sub = _sub("8 PROMISES · 6 HOURS 4 MINUTES · STILL THERE AT 3:02 AM", 50, GREY, 1000)

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.20))
        paste_c(fr, top, W / 2, 408 + int(16 * (1 - p0)), alpha=p0)
        p1 = ease_out(clamp01((lt - 0.06) / 0.22))
        paste_c(fr, l1, W / 2, 590 + int(30 * (1 - p1)), alpha=p1, scale=1.20 - 0.20 * p1)
        p2 = ease_out(clamp01((lt - 0.26) / 0.24))
        paste_c(fr, l2, W / 2, 850 + int(28 * (1 - p2)), alpha=p2, scale=1.10 - 0.10 * p2)
        paste_c(fr, sub, W / 2, 1050, alpha=clamp01((lt - 0.60) / 0.25))
    return with_cap(f, cap)


def sc_verdict3(cap):
    top = Image.new("RGBA", (900, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((450, 50), "THE VERDICT, PART TWO", font=F(40, 800), fill=GREY, anchor="mm")
    l1 = _big("6 HOURS 4 MINUTES", 184, CORAL, 1000, shadow=(18, 190, 12))
    l2 = _big("STILL NOT HOME.", 150, YELLOW, 960, shadow=(16, 180, 10))
    sub = _sub("ARRIVED 8:58 PM · PROMISED OUT 10:30 PM · STILL THERE 3:02 AM", 48, GREY, 1000)

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.20))
        paste_c(fr, top, W / 2, 352 + int(16 * (1 - p0)), alpha=p0)
        p1 = ease_out(clamp01((lt - 0.04) / 0.22))
        paste_c(fr, l1, W / 2, 590 + int(30 * (1 - p1)), alpha=p1, scale=1.24 - 0.24 * p1)
        p2 = ease_out(clamp01((lt - 0.20) / 0.22))
        paste_c(fr, l2, W / 2, 880 + int(28 * (1 - p2)), alpha=p2, scale=1.14 - 0.14 * p2)
        paste_c(fr, sub, W / 2, 1052, alpha=clamp01((lt - 0.44) / 0.25))
    return with_cap(f, cap)


def sc_verdict4(cap):
    top = Image.new("RGBA", (900, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((450, 50), "THE THREAD", font=F(40, 800), fill=GREY, anchor="mm")
    l1 = _big("“ONE DRINK ONLY”", 108, YELLOW, 1020, shadow=(16, 180, 10))
    l2 = _big("FRI · 4:15 PM · MILO", 76, WHITE, 1000, shadow=(16, 180, 10))
    arrow = Image.new("RGBA", (140, 80), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arrow)
    ad.polygon([(48, 6), (92, 6), (70, 46)], fill=GREY)
    ad.rounded_rectangle([62, 40, 78, 74], 6, fill=GREY)
    l3 = _big("“SO NEXT FRIDAY SAME TIME??”", 112, CORAL, 1020, shadow=(16, 180, 10))
    sub = _sub("SAT · 3:02 AM · MILO · EIGHT PROMISES LATER · STILL THERE", 50, GREY, 1000)

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.16))
        paste_c(fr, top, W / 2, 330 + int(16 * (1 - p0)), alpha=p0)
        p1 = ease_out(clamp01((lt - 0.04) / 0.20))
        paste_c(fr, l1, W / 2, 436 + int(26 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.18) / 0.22))
        paste_c(fr, l2, W / 2, 566 + int(28 * (1 - p2)), alpha=p2, scale=1.14 - 0.14 * p2)
        p3 = ease_out(clamp01((lt - 0.36) / 0.16))
        if p3 > 0:
            paste_c(fr, arrow, W / 2, 692, alpha=p3, dy=int(-16 * (1 - p3)))
        p4 = ease_out(clamp01((lt - 0.44) / 0.22))
        paste_c(fr, l3, W / 2, 856 + int(26 * (1 - p4)), alpha=p4, scale=1.10 - 0.10 * p4)
        paste_c(fr, sub, W / 2, 1030, alpha=clamp01((lt - 0.80) / 0.25))
    return with_cap(f, cap)


def stamp_layer(word, size=126, col=CORAL, rot=-6):
    sw = max(4, int(size * 0.07))
    lines = word.split("\n")
    pad = int(min(80, max(46, size * 0.34)))
    lh = int(size * 1.28)
    wmax = max(atw(l, size) for l in lines) + sw * 2 + int(size * 0.18)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10, 10, lay.size[0] - 10, lay.size[1] - 10], 34,
                        outline=col + (255,), width=max(8, int(size * 0.05)))
    for i, l in enumerate(lines):
        btext(d, (lay.size[0] / 2, pad + lh * i + lh / 2 - int(size * 0.04)), l, size, col,
              max(1, int(size * 0.010)), max(4, int(size * 0.04)), anchor="mm")
    return lay.rotate(rot, resample=Image.BICUBIC, expand=True)


def sc_verdict5(cap):
    top = pill("TALKHAEBU VERDICT", 44, INK, YELLOW, 36, 16)
    top = shadow_add(top, 10, 130, 6)
    st = stamp_layer("ROAST CERTIFIED", 120, CORAL, -6)
    st = shadow_add(st, 22, 205, 16)
    sub = _big("8 “ONE DRINK”S · 6H 04M · 0 EXITS", 64, YELLOW, 1020, shadow=(12, 170, 8))
    impact = 0.56

    def f(fr, lt, dur):
        pa = ease_out(clamp01(lt / 0.2))
        paste_c(fr, top, W / 2, 380 + int(14 * (1 - pa)), alpha=pa)
        if lt < impact:
            return
        t = lt - impact
        sc = 1.0 + 0.75 * (1 - ease_out(clamp01(t / 0.13)))
        paste_c(fr, st, W / 2, 790, alpha=min(1.0, 0.4 + t * 6), scale=sc)
        if t < 0.30:
            a = (1 - t / 0.30) ** 2
            ov = Image.new("RGBA", (W, H), (255, 236, 90, int(70 * a)))
            fr.alpha_composite(ov)
        ps = ease_out(clamp01((t - 0.18) / 0.22))
        if ps > 0:
            paste_c(fr, sub, W / 2, 1106 + int(16 * (1 - ps)), alpha=ps)
    return with_cap(f, cap)


def sc_end():
    t1 = Image.new("RGBA", (1000, 320), (0, 0, 0, 0))
    btext(ImageDraw.Draw(t1), (500, 150), "TALKHAEBU", 230, WHITE, anchor="mm")
    t1 = shadow_add(t1, 18, 180, 12)
    t2 = Image.new("RGBA", (1000, 120), (0, 0, 0, 0))
    ImageDraw.Draw(t2).text((500, 60), "talkhaebu-global.pages.dev", font=F(64, 900), fill=YELLOW, anchor="mm",
                            stroke_width=4, stroke_fill=BLACK)
    t3 = Image.new("RGBA", (1000, 60), (0, 0, 0, 0))
    ImageDraw.Draw(t3).text((500, 30), "Group chat roast report", font=F(40, 700), fill=GREY, anchor="mm")
    t4 = Image.new("RGBA", (1000, 60), (0, 0, 0, 0))
    ImageDraw.Draw(t4).text((500, 30), "$9.90 once per report", font=F(36, 600), fill=GREY, anchor="mm")
    cta = Image.new("RGBA", (900, 110), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cta)
    cd.rounded_rectangle([4, 4, 895, 105], 50, fill=(10, 9, 18, 200), outline=YELLOW, width=4)
    cta_txt = "TAG THE FRIEND WHO SAYS ONE DRINK"
    csz = 50
    while csz > 28 and tw(cta_txt, csz, 900) > 820:
        csz -= 2
    cd.text((450, 54), cta_txt, font=F(csz, 900), fill=WHITE, anchor="mm")
    t5 = Image.new("RGBA", (1000, 50), (0, 0, 0, 0))
    ImageDraw.Draw(t5).text((500, 25), "all characters and chats are fictional", font=F(28, 500), fill=DIM,
                            anchor="mm")

    def f(fr, lt, dur):
        fr.alpha_composite(RINGS)
        p1 = ease_out(clamp01(lt / 0.26))
        paste_c(fr, t1, W / 2, 600 + int(26 * (1 - p1)), alpha=p1, scale=1.10 - 0.10 * p1)
        p2 = ease_out(clamp01((lt - 0.22) / 0.26))
        if p2 > 0:
            d = ImageDraw.Draw(fr)
            wbar = int(150 * p2)
            d.rounded_rectangle([W / 2 - wbar, 762, W / 2 + wbar, 780], 9, fill=YELLOW)
        p3 = ease_out(clamp01((lt - 0.34) / 0.26))
        paste_c(fr, t2, W / 2, 870 + int(16 * (1 - p3)), alpha=p3)
        paste_c(fr, t3, W / 2, 960, alpha=clamp01((lt - 0.48) / 0.25))
        paste_c(fr, t4, W / 2, 1020, alpha=clamp01((lt - 0.56) / 0.25))
        p4 = ease_out(clamp01((lt - 0.68) / 0.26))
        if p4 > 0:
            paste_c(fr, cta, W / 2, 1170 + int(16 * (1 - p4)), alpha=p4, scale=1.08 - 0.08 * p4)
        paste_c(fr, t5, W / 2, 1290, alpha=clamp01((lt - 0.85) / 0.3))
    return f


class Shot:
    def __init__(self, t0, t1, draw, bg="ink", sec="first", cue=None, trans="rise",
                 shake=None, flash=None):
        self.t0, self.t1, self._draw = t0, t1, draw
        self.bg, self.sec, self.cue, self.trans = bg, sec, cue, trans
        self.shake, self.flash = shake, flash

    def draw(self, fr, lt):
        self._draw(fr, lt, self.t1 - self.t0)


SECTION_CHIP = {
    "open": ("COURSE 01", "THE PROMISE", YELLOW),
    "chain": ("COURSE 02", "THE LOOP", PINK),
    "search": ("COURSE 03", "THE NIGHT LEDGER", CYAN),
    "verdict": ("COURSE 04", "THE VERDICT", PINK),
    "end": None,
}
CHIP_CACHE = {}


def get_chip(sec):
    if sec in CHIP_CACHE:
        return CHIP_CACHE[sec]
    info = SECTION_CHIP.get(sec)
    if not info:
        return None
    a, b, col = info
    txt = f"{a} · {b}"
    w = int(tw(txt, 30, 800)) + 88
    h = 62
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(10, 7, 16, 205), outline=(140, 120, 160, 90), width=2)
    d.ellipse([24, h / 2 - 9, 42, h / 2 + 9], fill=col)
    d.text((58, h / 2 - 1), txt, font=F(30, 800), fill=(238, 240, 250), anchor="lm")
    CHIP_CACHE[sec] = lay
    return lay


def load_timeline():
    return json.load(open(os.path.join(BASE, "timeline_v25.json")))


def build_shots(tl):
    m = tl["marks"]
    seg = {s["id"]: s for s in tl["segments"]}
    ids = [s["id"] for s in tl["segments"]]
    end = tl["duration"]

    def span(sid):
        i = ids.index(sid)
        t0 = m[sid]
        t1 = m[ids[i + 1]] if i + 1 < len(ids) else end
        return t0, t1

    plan = [
        ("hook1", sc_hook1, "red", "open", [("boom", 0.85), ("whoosh", 0.55)], "none"),
        ("sp1", sc_sp1, "ink", "open", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("sp2", sc_sp2, "plum", "open", [("whoosh", 0.5), ("zap", 0.4)], "zoom"),
        ("sp3", sc_sp3, "ink", "open", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("ch1", sc_ch1, "ink", "chain", [("pop", 0.5), ("typing", 0.26)], "slide_l"),
        ("ch2", sc_ch2, "ink", "chain", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("ch3", sc_ch3, "ink", "chain", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("ch4", sc_ch4, "ink", "chain", [("pop", 0.5), ("typing", 0.26)], "slide_l"),
        ("ch5", sc_ch5, "ink", "chain", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("sr1", sc_sr1, "plum", "search", [("whoosh", 0.5), ("zap", 0.4)], "zoom"),
        ("sr2", sc_sr2, "ink", "search", [("pop", 0.5), ("typing", 0.26)], "slide_l"),
        ("sr3", sc_sr3, "ink", "search", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("sr4", sc_sr4, "ink", "search", [("pop", 0.5), ("typing", 0.26)], "slide_l"),
        ("sr5", sc_sr5, "red", "search", [("pop", 0.45), ("boom", 0.5)], "rise"),
        ("sr6", sc_sr6, "gold", "search", [("boom", 0.6), ("pop", 0.45)], "zoom"),
        ("sr7", sc_sr7, "gold", "search", [("boom", 0.6), ("pop", 0.45)], "zoom"),
        ("verdict1", sc_verdict1, "ink", "verdict", [("whoosh", 0.5), ("pop", 0.45)], "slide_l"),
        ("verdict2", sc_verdict2, "red", "verdict", [("pop", 0.45), ("zap", 0.45)], "zoom"),
        ("verdict3", sc_verdict3, "red", "verdict", [("pop", 0.45), ("boom", 0.5)], "rise"),
        ("verdict4", sc_verdict4, "red", "verdict", [("pop", 0.45), ("zap", 0.45)], "rise"),
        ("verdict5", sc_verdict5, "red", "verdict", [("stamp_hit", 0.95, 0.56), ("crash", 0.3, 0.56)], "zoom"),
        ("end", sc_end, "deep", "end", [("whoosh", 0.5), ("boom", 0.5)], "fade"),
    ]
    S = []
    for sid, fn, bg, sec, cue, trans in plan:
        t0, t1 = span(sid)
        draw = fn() if fn is sc_end else fn(seg[sid]["cap"])
        shake = (0.40, 20) if sid == "verdict5" else None
        S.append(Shot(t0, t1, draw, bg=bg, sec=sec, cue=cue, trans=trans, shake=shake))
    return S, end



# ------------------------------------------------------------------ render
TRANS_DUR = {"rise": 0.24, "slide_l": 0.30, "slide_r": 0.30, "zoom": 0.26, "fade": 0.30, "none": 0.0}


def draw_chip(fr, shot, lt):
    chip = get_chip(shot.sec)
    if chip is not None:
        p = ease_out(clamp01((lt - 0.02) / 0.24))
        if p > 0:
            paste_c(fr, chip, 50 + chip.size[0] / 2, 168 + int(10 * (1 - p)), alpha=p)
    if shot.sec != "end":
        br = Image.new("RGBA", (240, 50), (0, 0, 0, 0))
        ImageDraw.Draw(br).text((230, 25), "TALKHAEBU", font=F(32, 800), fill=(255, 255, 255, 120), anchor="rm")
        fr.alpha_composite(br, (W - 240 - 46, 146))


def render_shot(shots, idx, t, lt_override=None):
    shot = shots[idx]
    lt = (t - shot.t0) if lt_override is None else lt_override
    fr = bg_for(shot).copy()
    shot.draw(fr, lt)
    draw_chip(fr, shot, lt)
    fr.alpha_composite(SCRIM)
    fr.alpha_composite(OV[idx % len(OV)])
    if shot.flash and lt < 0.10:
        col = shot.flash + (int(110 * (1 - lt / 0.10) ** 2),)
        ov = Image.new("RGBA", (W, H), col)
        fr.alpha_composite(ov)
    if shot.shake and lt < shot.shake[0]:
        amp = shot.shake[1] * (1 - lt / shot.shake[0]) ** 1.5
        dx = int(amp * math.sin(lt * 78))
        dy = int(amp * 0.6 * math.cos(lt * 64))
        out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        out.paste(fr, (dx, dy))
        fr = out
    return fr


def render_frame(shots, t, idx):
    cur = next((i for i, s in enumerate(shots) if s.t0 <= t < s.t1), len(shots) - 1)
    shot = shots[cur]
    lt = t - shot.t0
    fr_new = render_shot(shots, cur, t)
    td = TRANS_DUR.get(shot.trans, 0.24)
    if cur > 0 and td > 0 and lt < td:
        e = ease_io(lt / td)
        prev = shots[cur - 1]
        fr_old = render_shot(shots, cur - 1, prev.t1 - 0.0001, lt_override=(prev.t1 - prev.t0) - 0.0001)
        A_ = fr_old.convert("RGB")
        B_ = fr_new.convert("RGB")
        if shot.trans == "slide_l":
            dx = int(W * 0.16 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A_, (-dx, 0))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B_, (W - dx if dx else 0, 0))
            out = Image.blend(old, new, min(1.0, 0.25 + e * 0.75))
        elif shot.trans == "slide_r":
            dx = int(W * 0.16 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A_, (dx, 0))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B_, (-W + dx, 0))
            out = Image.blend(old, new, min(1.0, 0.25 + e * 0.75))
        elif shot.trans == "zoom":
            z = 1.05 - 0.05 * e
            nw, nh = int(W * z), int(H * z)
            Bz = B_.resize((nw, nh), Image.BILINEAR).crop(((nw - W) // 2, (nh - H) // 2,
                                                           (nw - W) // 2 + W, (nh - H) // 2 + H))
            out = Image.blend(A_, Bz, e)
        elif shot.trans == "fade":
            out = Image.blend(A_, B_, e)
        else:  # rise
            dy_o = int(-46 * e)
            dy_n = int(64 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A_, (0, dy_o))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B_, (0, dy_n))
            out = Image.blend(old, new, e)
        return out
    return fr_new.convert("RGB")


def main():
    init_bg()
    tl = load_timeline()
    shots, total = build_shots(tl)
    n = int(round(total * FPS))
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "stills":
        times = [float(x) for x in sys.argv[2].split(",")]
        tag = sys.argv[3] if len(sys.argv) > 3 else "still"
        os.makedirs(os.path.join(BASE, "build"), exist_ok=True)
        for t in times:
            fr = render_frame(shots, t, int(t * FPS))
            p = os.path.join(BASE, "build", f"{tag}_{t:06.2f}.png")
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
        if i % 120 == 0:
            print(f"frame {i}/{f1}", flush=True)
    p.stdin.close()
    p.wait()
    print("video done", out, n)


if __name__ == "__main__":
    main()
