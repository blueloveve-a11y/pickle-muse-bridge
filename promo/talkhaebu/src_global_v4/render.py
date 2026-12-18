#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v4 — 1080x1920 / 30fps 영문 렌더러 (The "Sounds Good" Ghost편).

v10/v11 단일 결 집중형 표준을 글로벌 영문판에 적용
- 컷 전환: 0.24~0.30초 페이드/슬라이드/줌 시네마틱 전환
- 자막: 하단 단일 자막존(1~2줄) — Anton 대문자 + 노란 마커/코랄 강조
- 구성: 한 가지 결('The “Sounds Good” Ghost')을 4개 코스(첫 인상 → 실종 → 한 방 → 판결)로 관통
- 컷 길이 1.7~2.5초, 총 19컷, 약 40초
- 목업은 가상 단톡방 'Weekend Crew' (가상 인물 Min / Jay / Alex)

사용:
  python3 render.py stills 0.5,3.0,...
  python3 render.py video build/v4_video.mp4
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
    BG["ink"] = _bg((7, 6, 15), (19, 13, 34), (116, 92, 255))
    BG["red"] = _bg((22, 6, 9), (42, 9, 15), (255, 70, 50), (0.5, 0.24))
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
    bd.text((196, 44), room, font=F(42, 800), fill=(240, 242, 250), anchor="lm")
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


def chat_drawer(room, sub, items, fs=50, maxw=640, panel=PANEL, at=None, hl=None, gap=24, top_pad=26,
                typing_name="Jay"):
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
            img, w, h = make_sys(text, 33, hl.get(i))
            entries.append({"img": img, "w": w, "h": h, "box": (0, 0, w, h), "side": "sys"})
            prev_name = None
            continue
        if side == "typing":
            entries.append({"img": None, "w": 240, "h": 124, "box": (0, 32, 240, 124), "side": "typing"})
            prev_name = None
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
        if e["side"] == "sys":
            e["x"] = (PW - e["w"]) // 2
        elif e["side"] in ("in", "typing"):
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


# ------------------------------------------------------------------ scenes
def sc_hook1(cap):
    kick = pill("TALKHAEBU · SINGLE-VILLAIN ROAST", 34, INK, YELLOW, 34, 15)
    kick = shadow_add(kick, 10, 120, 6)
    l1 = Image.new("RGBA", (1040, 200), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (520, 100), "EVERY GROUP CHAT", 104, WHITE, anchor="mm")
    l1 = shadow_add(l1, 14, 170, 9)
    l2 = Image.new("RGBA", (1040, 250), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (520, 125), "HAS ONE:", 122, WHITE, anchor="mm")
    l2 = shadow_add(l2, 14, 170, 9)
    l3 = Image.new("RGBA", (1040, 250), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l3), (520, 125), "“SOUNDS GOOD”", 142, YELLOW, anchor="mm")
    l3 = shadow_add(l3, 16, 190, 10)
    l4 = Image.new("RGBA", (760, 360), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l4), (380, 180), "GHOST", 290, WHITE, anchor="mm")
    l4 = l4.rotate(-3, resample=Image.BICUBIC, expand=True)
    l4 = shadow_add(l4, 22, 190, 14)

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 356, alpha=clamp01(lt / 0.16), dy=int(16 * (1 - clamp01(lt / 0.16))))
        e1 = ease_out(clamp01(lt / 0.26))
        paste_c(fr, l1, W / 2, 520 + int(30 * (1 - e1)), alpha=e1)
        e2 = ease_out(clamp01((lt - 0.12) / 0.24))
        paste_c(fr, l2, W / 2, 668 + int(26 * (1 - e2)), alpha=e2)
        e3 = ease_out(clamp01((lt - 0.28) / 0.26))
        paste_c(fr, l3, W / 2, 830 + int(24 * (1 - e3)), alpha=e3, scale=1.12 - 0.12 * e3)
        e4 = ease_out(clamp01((lt - 0.46) / 0.26))
        paste_c(fr, l4, W / 2, 1048 + int(26 * (1 - e4)), alpha=e4, scale=1.22 - 0.22 * e4)
        if lt > 0.70:
            k = ease_out(clamp01((lt - 0.70) / 0.25))
            img = Image.new("RGBA", (W, 30), (0, 0, 0, 0))
            idd = ImageDraw.Draw(img)
            idd.rounded_rectangle([W / 2 - 300 * k, 6, W / 2 + 300 * k, 22], 8, fill=CORAL)
            fr.alpha_composite(img, (0, 1190))
    return with_cap(f, cap)


def sc_first1(cap):
    items = [("sys", None, "FRIDAY · 9:12 AM"),
             ("in", "Min", "Friday dinner? Vote in the poll"),
             ("in", "Min", "Friday 7pm or Saturday 7pm")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.06, 0.24, 0.70], hl={1: YELLOW})
    return with_cap(base, cap)


def sc_first2(cap):
    items = [("sys", None, "FRIDAY · 9:12 AM"),
             ("in", "Min", "Friday 7pm or Saturday 7pm"),
             ("in", "Jay", "Sounds good! Count me in!!"),
             ("sys", None, "JAY · REPLIED BEFORE ANYONE ELSE"),
             ("in", "Min", "well that was fast")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.04, 0.22, 0.44, 0.86, 1.14],
                       hl={2: YELLOW})
    return with_cap(base, cap)


def sc_first3(cap):
    qm = Image.new("RGBA", (260, 220), (0, 0, 0, 0))
    ImageDraw.Draw(qm).text((10, 0), "“", font=A(260), fill=YELLOW, anchor="la")
    lines = [("SOUNDS GOOD!", 150, WHITE), ("COUNT ME IN!!”", 138, CORAL)]
    lays = []
    for txt, sz, col in lines:
        w = int(atw(txt, sz)) + 120
        l = Image.new("RGBA", (w, int(sz * 1.30)), (0, 0, 0, 0))
        btext(ImageDraw.Draw(l), (w / 2, sz * 0.66), txt, sz, col, anchor="mm")
        lays.append(shadow_add(l, 14, 170, 9))
    att = Image.new("RGBA", (900, 60), (0, 0, 0, 0))
    ImageDraw.Draw(att).text((450, 30), "— JAY · WEEKEND CREW", font=F(40, 800), fill=GREY, anchor="mm")
    tag = pill("SO NICE · FOR NOW", 44, INK, LIME, 34, 14)
    tag = shadow_add(tag, 12, 150, 8)
    ys = [640, 800]

    def f(fr, lt, dur):
        paste_c(fr, qm, 220, 500, alpha=clamp01(lt / 0.2))
        for i, (l, y) in enumerate(zip(lays, ys)):
            at = 0.05 + i * 0.18
            p = ease_out(clamp01((lt - at) / 0.24))
            if p <= 0:
                continue
            paste_c(fr, l, W / 2 + 20, y + int(26 * (1 - p)), alpha=p)
        p3 = ease_out(clamp01((lt - 0.52) / 0.30))
        if p3 > 0:
            d = ImageDraw.Draw(fr)
            wbar = int(430 * p3)
            d.rounded_rectangle([W / 2 + 20 - wbar, 915, W / 2 + 20 + wbar, 931], 8, fill=CORAL)
        paste_c(fr, att, W / 2, 1005, alpha=clamp01((lt - 0.70) / 0.25))
        p4 = ease_out(clamp01((lt - 0.95) / 0.22))
        if p4 > 0:
            paste_c(fr, tag, W / 2, 1100 + int(16 * (1 - p4)), alpha=p4, scale=1.12 - 0.12 * p4)
    return with_cap(f, cap)


def sc_vanish1(cap):
    cy = 760
    CW, CH = 900, 610
    lay, off = card_layer(CW, CH, fill=(20, 20, 31, 248), outline=(80, 80, 106, 255))
    d = ImageDraw.Draw(lay)
    o = 30
    ch = pill("POLL · FRIDAY DINNER", 30, INK, YELLOW, 24, 11)
    lay.alpha_composite(ch, (o + 44, o + 36))
    d.text((o + 44, o + 130), "Which night works?", font=F(58, 800), fill=WHITE, anchor="lm")
    rows = [("FRIDAY 7:00 PM", 0.84, True), ("SATURDAY 7:00 PM", 0.13, False)]
    box_lays = []
    for label, frac, hot in rows:
        rl = Image.new("RGBA", (CW - 88, 118), (0, 0, 0, 0))
        rd = ImageDraw.Draw(rl)
        rd.rounded_rectangle([0, 0, CW - 89, 117], 26,
                             fill=(50, 44, 14, 255) if hot else (28, 28, 40, 255),
                             outline=YELLOW if hot else (62, 62, 84, 255), width=4 if hot else 2)
        rd.text((34, 34), label, font=F(40, 800), fill=WHITE if hot else (176, 182, 200), anchor="lm")
        if hot:
            rd.rounded_rectangle([CW - 88 - 168, 20, CW - 88 - 28, 50], 15, fill=YELLOW)
            rd.text((CW - 88 - 98, 35), "WINNING", font=F(22, 900), fill=INK, anchor="mm")
        bx0, bx1, by0, by1 = 34, CW - 88 - 34, 78, 98
        rd.rounded_rectangle([bx0, by0, bx1, by1], 10, fill=(44, 46, 62, 255))
        wid = int((bx1 - bx0) * frac)
        rd.rounded_rectangle([bx0, by0, bx0 + wid, by1], 10, fill=YELLOW if hot else (96, 100, 128))
        box_lays.append(rl)
    foot = chip_outline("JAY · NO VOTE YET", 34, (255, 214, 206), CORAL)
    lay = shadow_add(lay, 18, 150, 14)
    top = cy - CH / 2

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, lay, W / 2, cy + int(30 * (1 - e)), alpha=e)
        for i, rl in enumerate(box_lays):
            at = 0.16 + i * 0.16
            if lt < at:
                continue
            p = ease_out(clamp01((lt - at) / 0.16))
            cyr = top + 196 + i * 130 + 59
            paste_c(fr, rl, W / 2 + int(46 * (1 - p)), cyr, alpha=p)
        pf = ease_out(clamp01((lt - 0.62) / 0.2))
        if pf > 0:
            paste_c(fr, foot, W / 2, top + 500 + int(14 * (1 - pf)), alpha=pf, scale=1.10 - 0.10 * pf)
    return with_cap(f, cap)


def sc_vanish2(cap):
    items = [("sys", None, "FRIDAY · 6:40 PM"),
             ("in", "Min", "Friday 7pm works for everyone?"),
             ("in", "Alex", "works for me"),
             ("in", "Min", "@Jay you good with Friday 7?")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.05, 0.22, 0.62, 0.96], hl={3: YELLOW})
    return with_cap(base, cap)


def sc_vanish3(cap):
    items = [("in", "Min", "@Jay you good with Friday 7?"),
             ("sys", None, "JAY · READ · 6:41 PM"),
             ("sys", None, "48 HOURS LATER"),
             ("in", "Alex", "hello??")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.04, 0.30, 0.78, 1.12], hl={1: CORAL})
    return with_cap(base, cap)


def sc_vanish4(cap):
    items = [("sys", None, "SUNDAY · 8:15 PM"),
             ("in", "Min", "@Jay hello??? we need a headcount"),
             ("in", "Alex", "yo, still in?"),
             ("sys", None, "JAY · READ · NO REPLY")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.05, 0.22, 0.66, 1.00], hl={3: CORAL})
    return with_cap(base, cap)


def sc_vanish5(cap):
    kick = pill("STATUS UPDATE", 36, (255, 214, 206), (70, 22, 22, 255), 32, 14)
    kick = shadow_add(kick, 10, 120, 6)
    l1 = Image.new("RGBA", (640, 420), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (320, 210), "48", 360, YELLOW, anchor="mm")
    l1 = shadow_add(l1, 20, 190, 12)
    l2 = Image.new("RGBA", (900, 240), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (450, 120), "HOURS", 190, WHITE, anchor="mm")
    l2 = shadow_add(l2, 16, 180, 10)
    c1 = chip_outline("SEEN: EVERYTHING", 34, (226, 230, 244), (96, 100, 130))
    c2 = chip_outline("SENT: NOTHING", 34, (255, 214, 206), CORAL)
    gapc = 14
    c1x = W / 2 - gapc / 2 - c1.size[0] / 2
    c2x = W / 2 + gapc / 2 + c2.size[0] / 2

    def f(fr, lt, dur):
        paste_c(fr, kick, W / 2, 370, alpha=clamp01(lt / 0.18), dy=int(14 * (1 - clamp01(lt / 0.18))))
        e1 = ease_out(clamp01((lt - 0.06) / 0.26))
        paste_c(fr, l1, W / 2, 640 + int(30 * (1 - e1)), alpha=e1, scale=1.16 - 0.16 * e1)
        e2 = ease_out(clamp01((lt - 0.22) / 0.24))
        paste_c(fr, l2, W / 2, 910 + int(24 * (1 - e2)), alpha=e2)
        p1 = ease_out(clamp01((lt - 0.52) / 0.2))
        if p1 > 0:
            paste_c(fr, c1, c1x, 1080 + int(14 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.70) / 0.2))
        if p2 > 0:
            paste_c(fr, c2, c2x, 1080 + int(14 * (1 - p2)), alpha=p2)
    return with_cap(f, cap)


def sc_blow1(cap):
    items = [("sys", None, "MONDAY · 10:02 AM"),
             ("in", "Min", "Nobody heard from Jay — booking Friday 7pm"),
             ("in", "Alex", "table for 5. locked."),
             ("in", "Min", "done. finally.")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.04, 0.20, 0.70, 1.02], hl={1: YELLOW})
    return with_cap(base, cap)


def sc_blow2(cap):
    cy = 760
    CW, CH = 880, 590
    lay, off = card_layer(CW, CH, fill=(24, 20, 10, 250), outline=(120, 104, 40, 255))
    d = ImageDraw.Draw(lay)
    o = 30
    ch = pill("RESERVATION", 30, INK, LIME, 24, 11)
    lay.alpha_composite(ch, (o + 44, o + 34))
    d.line([(o + 44, o + 110), (o + CW - 44, o + 110)], fill=(104, 90, 40), width=2)
    btext(d, (o + CW / 2, o + 210), "FRIDAY", 156, WHITE, anchor="mm")
    btext(d, (o + CW / 2, o + 356), "7:00 PM", 138, YELLOW, anchor="mm")
    d.line([(o + 44, o + 438), (o + CW - 44, o + 438)], fill=(104, 90, 40), width=2)
    d.text((o + 60, o + 494), "PARTY OF 5", font=F(44, 900), fill=WHITE, anchor="lm")
    d.text((o + CW - 60, o + 494), "WEEKEND CREW", font=F(34, 700), fill=GREY, anchor="rm")
    lay = shadow_add(lay, 18, 150, 14)

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, lay, W / 2, cy + int(32 * (1 - e)), alpha=e)
        if lt > 0.55:
            p = ease_out(clamp01((lt - 0.55) / 0.2))
            st = stamp_layer("CONFIRMED", 74, LIME, -8)
            st = shadow_add(st, 12, 170, 8)
            paste_c(fr, st, W / 2 + 240, cy - CH / 2 + 92, alpha=min(1.0, p * 1.4), scale=1.5 - 0.5 * p)
    return with_cap(f, cap)


def sc_blow3(cap):
    t1 = Image.new("RGBA", (900, 150), (0, 0, 0, 0))
    ImageDraw.Draw(t1).text((450, 75), "THURSDAY", font=F(104, 800), fill=GREY, anchor="mm")
    t2 = Image.new("RGBA", (900, 380), (0, 0, 0, 0))
    btext(ImageDraw.Draw(t2), (450, 190), "11:47", 330, WHITE, anchor="mm")
    t2 = shadow_add(t2, 18, 190, 12)
    t3 = Image.new("RGBA", (300, 150), (0, 0, 0, 0))
    btext(ImageDraw.Draw(t3), (150, 75), "PM", 132, CORAL, anchor="mm")
    t3 = shadow_add(t3, 12, 170, 8)
    txt_t = "JAY IS TYPING"
    pw_ = int(tw(txt_t, 40, 800)) + 68 + 104
    ph_ = int(40 * 1.12) + 32
    pill_lay = Image.new("RGBA", (pw_, ph_), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill_lay)
    pd.rounded_rectangle([0, 0, pw_ - 1, ph_ - 1], ph_ // 2, fill=(44, 46, 66, 255))
    pd.text((34, ph_ / 2 - 1), txt_t, font=F(40, 800), fill=WHITE, anchor="lm")
    pill_lay = shadow_add(pill_lay, 12, 150, 8)
    dots_x0 = W / 2 - pw_ / 2 + pw_ - 86

    def f(fr, lt, dur):
        p1 = ease_out(clamp01(lt / 0.22))
        paste_c(fr, t1, W / 2, 535 + int(20 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.10) / 0.26))
        paste_c(fr, t2, W / 2, 775 + int(26 * (1 - p2)), alpha=p2)
        p3 = ease_out(clamp01((lt - 0.28) / 0.22))
        paste_c(fr, t3, W / 2, 1005 + int(18 * (1 - p3)), alpha=p3)
        p4 = ease_out(clamp01((lt - 0.46) / 0.24))
        if p4 > 0:
            cy = 1152 + int(14 * (1 - p4))
            paste_c(fr, pill_lay, W / 2, cy, alpha=p4)
            d = ImageDraw.Draw(fr)
            for k in range(3):
                a = 0.30 + 0.70 * (0.5 + 0.5 * math.sin(lt * 8.5 - k * 0.9))
                c = int(240 * a + 15)
                px = dots_x0 + k * 26
                d.ellipse([px, cy - 8, px + 16, cy + 8], fill=(c, c, min(255, c + 14)))
    return with_cap(f, cap)


def sc_blow4(cap):
    qm = Image.new("RGBA", (260, 220), (0, 0, 0, 0))
    ImageDraw.Draw(qm).text((10, 0), "“", font=A(260), fill=YELLOW, anchor="la")
    lines = [("WAIT, I THOUGHT", 118, WHITE), ("WE SAID SATURDAY?”", 114, CORAL)]
    lays = []
    for txt, sz, col in lines:
        w = int(atw(txt, sz)) + 120
        l = Image.new("RGBA", (w, int(sz * 1.30)), (0, 0, 0, 0))
        btext(ImageDraw.Draw(l), (w / 2, sz * 0.66), txt, sz, col, anchor="mm")
        lays.append(shadow_add(l, 14, 170, 9))
    att = Image.new("RGBA", (1000, 60), (0, 0, 0, 0))
    ImageDraw.Draw(att).text((500, 30), "— JAY · THURSDAY · 11:47 PM", font=F(40, 800), fill=GREY, anchor="mm")
    ys = [640, 800]

    def f(fr, lt, dur):
        paste_c(fr, qm, 220, 500, alpha=clamp01(lt / 0.2))
        for i, (l, y) in enumerate(zip(lays, ys)):
            at = 0.05 + i * 0.18
            p = ease_out(clamp01((lt - at) / 0.24))
            if p <= 0:
                continue
            paste_c(fr, l, W / 2 + 20, y + int(26 * (1 - p)), alpha=p)
        p3 = ease_out(clamp01((lt - 0.52) / 0.30))
        if p3 > 0:
            d = ImageDraw.Draw(fr)
            wbar = int(430 * p3)
            d.rounded_rectangle([W / 2 + 20 - wbar, 915, W / 2 + 20 + wbar, 931], 8, fill=CORAL)
        paste_c(fr, att, W / 2, 1005, alpha=clamp01((lt - 0.70) / 0.25))
    return with_cap(f, cap)


def sc_blow5(cap):
    items = [("sys", None, "THURSDAY · 11:47 PM"),
             ("in", "Jay", "Wait, I thought we said Saturday?"),
             ("in", "Min", "we booked Friday. 3 days ago."),
             ("in", "Jay", "can we just move it to Saturday?")]
    base = chat_drawer("Weekend Crew", "5 friends", items, at=[0.04, 0.16, 0.52, 0.84], fs=46,
                       hl={2: CORAL, 3: YELLOW})
    return with_cap(base, cap)


def sc_verdict1(cap):
    chip = pill("TALKHAEBU VERDICT", 36, INK, YELLOW, 30, 13)
    chip = shadow_add(chip, 10, 120, 6)
    l1 = Image.new("RGBA", (900, 200), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (450, 100), "THAT'S THE", 112, WHITE, anchor="mm")
    l1 = shadow_add(l1, 14, 170, 9)
    l2 = Image.new("RGBA", (1040, 250), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (520, 125), "“SOUNDS GOOD”", 150, WHITE, anchor="mm")
    l2 = shadow_add(l2, 14, 170, 9)
    l3 = Image.new("RGBA", (760, 360), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l3), (380, 180), "GHOST", 286, YELLOW, anchor="mm")
    l3 = l3.rotate(-3, resample=Image.BICUBIC, expand=True)
    l3 = shadow_add(l3, 22, 190, 14)

    def f(fr, lt, dur):
        paste_c(fr, chip, W / 2, 400, alpha=clamp01(lt / 0.2), dy=int(14 * (1 - clamp01(lt / 0.2))))
        p1 = ease_out(clamp01((lt - 0.10) / 0.24))
        paste_c(fr, l1, W / 2, 590 + int(26 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.40) / 0.24))
        paste_c(fr, l2, W / 2, 780 + int(24 * (1 - p2)), alpha=p2)
        p3 = ease_out(clamp01((lt - 0.66) / 0.24))
        paste_c(fr, l3, W / 2, 1000 + int(24 * (1 - p3)), alpha=p3, scale=1.22 - 0.22 * p3)
    return with_cap(f, cap)


def sc_verdict2(cap):
    top = Image.new("RGBA", (900, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((450, 50), "THE VERDICT, PART ONE", font=F(40, 800), fill=GREY, anchor="mm")
    l1 = Image.new("RGBA", (1000, 420), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (500, 210), "ZERO", 320, WHITE, anchor="mm")
    l1 = shadow_add(l1, 18, 190, 12)
    l2 = Image.new("RGBA", (1000, 300), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (500, 150), "DECISIONS.", 208, YELLOW, anchor="mm")
    l2 = shadow_add(l2, 16, 180, 10)
    sub = Image.new("RGBA", (900, 80), (0, 0, 0, 0))
    btext(ImageDraw.Draw(sub), (450, 40), "NEVER VOTES. NEVER REPLIES.", 68, GREY, anchor="mm")

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.20))
        paste_c(fr, top, W / 2, 420 + int(16 * (1 - p0)), alpha=p0)
        p1 = ease_out(clamp01((lt - 0.10) / 0.26))
        paste_c(fr, l1, W / 2, 640 + int(30 * (1 - p1)), alpha=p1, scale=1.20 - 0.20 * p1)
        p2 = ease_out(clamp01((lt - 0.32) / 0.26))
        paste_c(fr, l2, W / 2, 900 + int(28 * (1 - p2)), alpha=p2, scale=1.14 - 0.14 * p2)
        paste_c(fr, sub, W / 2, 1090, alpha=clamp01((lt - 0.72) / 0.25))
    return with_cap(f, cap)


def sc_verdict3(cap):
    top = Image.new("RGBA", (900, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((450, 50), "THE VERDICT, PART TWO", font=F(40, 800), fill=GREY, anchor="mm")
    l1 = Image.new("RGBA", (1000, 440), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (500, 220), "100%", 360, CORAL, anchor="mm")
    l1 = shadow_add(l1, 18, 190, 12)
    l2 = Image.new("RGBA", (1040, 280), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (520, 140), "VETO POWER", 208, WHITE, anchor="mm")
    l2 = shadow_add(l2, 16, 180, 10)
    sub = Image.new("RGBA", (1000, 80), (0, 0, 0, 0))
    btext(ImageDraw.Draw(sub), (500, 40), "SHOWS UP LATE · CANCELS EVERYTHING", 56, GREY, anchor="mm")

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.20))
        paste_c(fr, top, W / 2, 400 + int(16 * (1 - p0)), alpha=p0)
        p1 = ease_out(clamp01((lt - 0.08) / 0.24))
        paste_c(fr, l1, W / 2, 630 + int(30 * (1 - p1)), alpha=p1, scale=1.24 - 0.24 * p1)
        p2 = ease_out(clamp01((lt - 0.34) / 0.24))
        paste_c(fr, l2, W / 2, 900 + int(28 * (1 - p2)), alpha=p2, scale=1.14 - 0.14 * p2)
        paste_c(fr, sub, W / 2, 1090, alpha=clamp01((lt - 0.78) / 0.25))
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


def sc_verdict4(cap):
    top = pill("TALKHAEBU VERDICT", 44, INK, YELLOW, 36, 16)
    top = shadow_add(top, 10, 130, 6)
    st = stamp_layer("THE “SOUNDS GOOD”\nGHOST", 112, CORAL, -6)
    st = shadow_add(st, 22, 205, 16)
    sub = Image.new("RGBA", (1040, 80), (0, 0, 0, 0))
    btext(ImageDraw.Draw(sub), (520, 40), "ZERO DECISIONS · 100% VETO POWER", 62, YELLOW, anchor="mm")
    sub = shadow_add(sub, 12, 170, 8)
    impact = 0.56

    def f(fr, lt, dur):
        pa = ease_out(clamp01(lt / 0.2))
        paste_c(fr, top, W / 2, 380 + int(14 * (1 - pa)), alpha=pa)
        if lt < impact:
            return
        t = lt - impact
        sc = 1.0 + 0.75 * (1 - ease_out(clamp01(t / 0.13)))
        paste_c(fr, st, W / 2, 800, alpha=min(1.0, 0.4 + t * 6), scale=sc)
        if t < 0.30:
            a = (1 - t / 0.30) ** 2
            ov = Image.new("RGBA", (W, H), (255, 236, 90, int(70 * a)))
            fr.alpha_composite(ov)
        ps = ease_out(clamp01((t - 0.18) / 0.22))
        if ps > 0:
            paste_c(fr, sub, W / 2, 1110 + int(16 * (1 - ps)), alpha=ps)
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
    cta = Image.new("RGBA", (680, 110), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cta)
    cd.rounded_rectangle([4, 4, 675, 105], 50, fill=(10, 9, 18, 200), outline=YELLOW, width=4)
    cd.text((340, 54), "TAG YOUR GHOST", font=F(50, 900), fill=WHITE, anchor="mm")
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


# ------------------------------------------------------------------ shots
class Shot:
    def __init__(self, t0, t1, draw, bg="ink", sec="first", cue=None, trans="rise",
                 shake=None, flash=None):
        self.t0, self.t1, self._draw = t0, t1, draw
        self.bg, self.sec, self.cue, self.trans = bg, sec, cue, trans
        self.shake, self.flash = shake, flash

    def draw(self, fr, lt):
        self._draw(fr, lt, self.t1 - self.t0)


SECTION_CHIP = {
    "first": ("COURSE 01", "FIRST IMPRESSION", YELLOW),
    "vanish": ("COURSE 02", "THE VANISHING", CORAL),
    "blow": ("COURSE 03", "THE BLOW", PURPLE),
    "verdict": ("COURSE 04", "THE VERDICT", LIME),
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
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(8, 7, 14, 205), outline=(120, 120, 150, 90), width=2)
    d.ellipse([24, h / 2 - 9, 42, h / 2 + 9], fill=col)
    d.text((58, h / 2 - 1), txt, font=F(30, 800), fill=(238, 240, 250), anchor="lm")
    CHIP_CACHE[sec] = lay
    return lay


def load_timeline():
    return json.load(open(os.path.join(BASE, "timeline_v4.json")))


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
        ("hook1", sc_hook1, "red", "first", [("boom", 0.85), ("whoosh", 0.55)], "none"),
        ("first1", sc_first1, "ink", "first", [("pop", 0.5), ("typing", 0.26)], "rise"),
        ("first2", sc_first2, "ink", "first", [("pop", 0.45), ("whoosh", 0.5)], "rise"),
        ("first3", sc_first3, "gold", "first", [("pop", 0.45), ("zap", 0.4)], "rise"),
        ("vanish1", sc_vanish1, "ink", "vanish", [("whoosh", 0.6), ("pop", 0.4)], "slide_l"),
        ("vanish2", sc_vanish2, "ink", "vanish", [("pop", 0.5), ("typing", 0.3)], "rise"),
        ("vanish3", sc_vanish3, "ink", "vanish", [("pop", 0.45), ("shush", 0.35)], "rise"),
        ("vanish4", sc_vanish4, "ink", "vanish", [("pop", 0.45), ("zap", 0.4)], "rise"),
        ("vanish5", sc_vanish5, "plum", "vanish", [("pop", 0.45), ("shush", 0.4)], "rise"),
        ("blow1", sc_blow1, "ink", "blow", [("whoosh", 0.55), ("typing", 0.32)], "slide_r"),
        ("blow2", sc_blow2, "gold", "blow", [("pop", 0.5), ("zap", 0.4)], "rise"),
        ("blow3", sc_blow3, "plum", "blow", [("whoosh", 0.5), ("boom", 0.5)], "rise"),
        ("blow4", sc_blow4, "red", "blow", [("boom", 0.6), ("shush", 0.3)], "zoom"),
        ("blow5", sc_blow5, "ink", "blow", [("pop", 0.45), ("shush", 0.35)], "rise"),
        ("verdict1", sc_verdict1, "ink", "verdict", [("whoosh", 0.5), ("pop", 0.45)], "slide_l"),
        ("verdict2", sc_verdict2, "red", "verdict", [("pop", 0.45), ("zap", 0.45)], "zoom"),
        ("verdict3", sc_verdict3, "red", "verdict", [("pop", 0.4), ("boom", 0.5)], "rise"),
        ("verdict4", sc_verdict4, "red", "verdict", [("stamp_hit", 0.95, 0.56), ("crash", 0.3, 0.56)], "zoom"),
        ("end", sc_end, "deep", "end", [("whoosh", 0.5), ("boom", 0.5)], "fade"),
    ]
    S = []
    for sid, fn, bg, sec, cue, trans in plan:
        t0, t1 = span(sid)
        draw = fn() if fn is sc_end else fn(seg[sid]["cap"])
        shake = (0.40, 20) if sid == "verdict4" else None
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
