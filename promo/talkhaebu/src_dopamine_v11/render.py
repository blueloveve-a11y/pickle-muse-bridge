#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 단일 결 집중형 쇼츠 v11 — 1080x1920 / 30fps 렌더러 (정산 미루기 빌런 편).

v10 표준 유지
- 컷 전환: 0.24~0.30초 페이드/슬라이드/줌 시네마틱 전환 (하드컷 남발 없음)
- 자막: 하단 단일 자막존(1~3줄), 또렷한 고딕 + 노란 마커/코랄 강조
- 구성: 한 가지 결('정산 미루기 빌런')을 먹방 코스처럼 4개 코스(첫 입·3일 뒤·2주 뒤·판결)로 깊게 파는 단일 흐름
- 컷 길이 1.8~2.6초, 총 20컷, 42초 내외

사용:
  python3 render.py stills 0.5,3.0,...
  python3 render.py video build/v11_video.mp4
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
FONT = os.path.join(AS, "src_dopamine/fonts/NotoSansKR.ttf")
FONT_ALT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

W, H, FPS = 1080, 1920, 30
CAP_CY = 1452
CAP_SIZE = 98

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
PANEL = (17, 17, 26)

_fc = {}
_VAR = os.path.exists(FONT)


def F(size, weight=900, serif=False):
    key = (int(size), int(weight), bool(serif))
    f = _fc.get(key)
    if f is None:
        if serif:
            f = ImageFont.truetype(SERIF, int(size))
        else:
            f = ImageFont.truetype(FONT if _VAR else FONT_ALT, int(size))
            if _VAR:
                try:
                    f.set_variation_by_axes([int(weight)])
                except Exception:
                    pass
        _fc[key] = f
    return f


def tw(s, size, weight=900, serif=False):
    return F(size, weight, serif).getlength(s)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def clamp01(t):
    return max(0.0, min(1.0, t))


def btext(d, xy, s, size, fill, bw=None, ow=None, anchor="la", weight=900):
    if ow is None:
        ow = min(max(3, int(size * 0.050)), 13)
    if bw is None:
        bw = max(1, int(size * 0.012))
    d.text(xy, s, font=F(size, weight), fill=BLACK, anchor=anchor,
           stroke_width=bw + ow, stroke_fill=BLACK)
    d.text(xy, s, font=F(size, weight), fill=fill, anchor=anchor,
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


# ------------------------------------------------------------------ caption (v10 clean lower-third)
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


def cap_layer(lines, size=CAP_SIZE, maxw=930, gap=1.24):
    size = int(size)
    while size > 44:
        px = int(size * 0.17)
        widths = [sum(tw(s, size, 900) + (px * 2 if k == "y" else 0) for s, k in parse(l)) for l in lines]
        if max(widths) <= maxw:
            break
        size -= 2
    px = int(size * 0.17)
    widths = [sum(tw(s, size, 900) + (px * 2 if k == "y" else 0) for s, k in parse(l)) for l in lines]
    lh = int(size * gap)
    lw = int(max(widths)) + 44
    lh_tot = lh * len(lines) + 44
    lay = Image.new("RGBA", (lw, lh_tot), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = F(size, 900)
    vis_h = int(size * 1.02)
    for li, l in enumerate(lines):
        y = 22 + li * lh + (lh - vis_h) // 2
        x = (lw - widths[li]) // 2
        for seg, kind in parse(l):
            w = tw(seg, size, 900)
            if kind == "y":
                bb = d.textbbox((0, 0), seg, font=f, anchor="la")
                d.rounded_rectangle([x + bb[0] - int(size * 0.10), y + bb[1] - int(size * 0.10),
                                     x + bb[2] + int(size * 0.10), y + bb[3] + int(size * 0.10)],
                                    radius=int(size * 0.20), fill=YELLOW)
                d.text((x + 0, y), seg, font=f, fill=INK, anchor="la")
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
    # small yellow tick above the caption block
    bw_ = int(62 * e)
    ybar = int(cy - layer.size[1] / 2 - 2 + 22 * (1 - e))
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
    # top gradient for chip readability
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
def pill(text, size=34, fg=INK, bg=YELLOW, padx=30, pady=14, weight=800):
    w = int(tw(text, size, weight)) + padx * 2
    h = int(size * 1.12) + pady * 2
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg)
    d.text((w / 2, h / 2 - 1), text, font=F(size, weight), fill=fg, anchor="mm")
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


def avatar(d, cx, cy, r, ch, fill=(66, 68, 92), tcol=(224, 228, 244), size=None):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    d.text((cx, cy - 1), ch, font=F(size or int(r * 1.0), 800), fill=tcol, anchor="mm")


# ------------------------------------------------------------------ chat panel builder
PANEL = (50, 300, 1030, 1282)      # 980 x 982


def build_chat_base(pw, ph, room, sub):
    lay = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 44, fill=255)
    body = Image.new("RGBA", (pw, ph), (16, 16, 24, 250))
    bd = ImageDraw.Draw(body)
    bd.rectangle([0, 0, pw, 118], fill=(26, 26, 38, 255))
    bd.line([(0, 117), (pw, 117)], fill=(58, 58, 80, 255), width=2)
    # header
    bd.text((40, 58), "‹", font=F(72), fill=(224, 228, 242), anchor="lm")
    bd.ellipse([112, 28, 174, 90], fill=(64, 66, 92))
    bd.text((143, 59), room[0], font=F(36), fill=(222, 226, 242), anchor="mm")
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
        for ch in raw:
            if tw(cur + ch, size, weight) > maxw and cur:
                out.append(cur)
                cur = ch
            else:
                cur += ch
        out.append(cur)
    return out


def make_bubble(text, side, fs=50, maxw=640, name=None):
    lines = wrap(text, fs, maxw)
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


def chat_drawer(room, sub, items, fs=50, maxw=640, panel=PANEL, at=None, hl=None, gap=24, top_pad=26):
    """items: list of (side, name, text). side: in/out/sys/typing
    at: optional list of reveal times (default first=0.12, cadence 0.22)"""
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
    # layout vertically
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
                d.text((ax + 6, ay), "정훈", font=F(30, 700), fill=(170, 176, 196), anchor="la")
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
    kick = pill("톡해부 · 단일 결 해부", 36, INK, YELLOW, 34, 15)
    kick = shadow_add(kick, 10, 120, 6)
    l1 = Image.new("RGBA", (1000, 280), (0, 0, 0, 0))
    d1 = ImageDraw.Draw(l1)
    btext(d1, (500, 132), "정산 미루기", 174, WHITE, anchor="mm")
    l2 = Image.new("RGBA", (900, 430), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(l2)
    btext(d2, (450, 205), "빌런", 340, YELLOW, anchor="mm")
    l2 = l2.rotate(-4, resample=Image.BICUBIC, expand=True)
    l1 = shadow_add(l1, 16, 150, 10)
    l2 = shadow_add(l2, 22, 190, 14)

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.28))
        paste_c(fr, kick, W / 2, 400, alpha=clamp01(lt / 0.16), dy=int(16 * (1 - clamp01(lt / 0.16))))
        paste_c(fr, l1, W / 2, 620 + int(34 * (1 - e)), alpha=e)
        e2 = ease_out(clamp01((lt - 0.14) / 0.26))
        sc = 1.28 - 0.28 * e2
        paste_c(fr, l2, W / 2, 930 + int(24 * (1 - e2)), alpha=e2, scale=sc)
        if lt > 0.42:
            k = ease_out(clamp01((lt - 0.42) / 0.25))
            img = Image.new("RGBA", (W, 30), (0, 0, 0, 0))
            idd = ImageDraw.Draw(img)
            idd.rounded_rectangle([W / 2 - 300 * k, 6, W / 2 + 300 * k, 22], 8, fill=CORAL)
            fr.alpha_composite(img, (0, 1105))
    return with_cap(f, cap)


def sc_first1(cap):
    items = [("sys", None, "오늘 회식 영수증 · 1인 32,500원"),
             ("in", "서연", "회식 영수증 올려요!"),
             ("in", "서연", "1인 32,500원입니당ㅎㅎ"),
             ("in", "도윤", "확인~ 고생했어요 총대!"),
             ("in", "하은", "서연 짱! 바로 보낼게요")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.08, 0.30, 0.60, 0.96, 1.30],
                       hl={2: YELLOW})
    return with_cap(base, cap)


def sc_first2(cap):
    items = [("sys", None, "오늘 회식 정산 · 1인 32,500원"),
             ("in", "서연", "각자 32,500원씩 보내주시면 돼요~"),
             ("in", "정훈", "어? 나 빼고 계산했어?ㅋㅋ"),
             ("in", "서연", "아니 다 같이 계산했지ㅋㅋ"),
             ("in", "정훈", "아하ㅋㅋㅋㅋ")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.05, 0.24, 0.50, 0.80, 1.08],
                       hl={2: YELLOW})
    return with_cap(base, cap)


def sc_first3(cap):
    cy = 750
    CW, CH = 900, 600
    lay, off = card_layer(CW, CH, fill=(20, 20, 31, 248), outline=(80, 80, 106, 255))
    d = ImageDraw.Draw(lay)
    o = 30
    d.ellipse([o + 44, o + 44, o + 124, o + 124], fill=YELLOW)
    d.text((o + 84, o + 83), "정", font=F(46, 900), fill=INK, anchor="mm")
    d.text((o + 146, o + 50), "정훈 (가명)", font=F(38, 800), fill=WHITE, anchor="la")
    d.text((o + 146, o + 102), "금요일 회식방", font=F(28, 600), fill=GREY, anchor="la")
    bx0, by0 = o + 44, o + 168
    bw, bh = CW - 88, 132
    d.rounded_rectangle([bx0, by0, bx0 + bw, by0 + bh], 40, fill=(254, 229, 0))
    d.text((bx0 + 46, by0 + bh / 2 - 2), "오케이, 바로 보낼게~", font=F(60, 900), fill=(30, 24, 4), anchor="lm")
    d.rounded_rectangle([o + 44, o + 346, o + CW - 44, o + 456], 28, fill=(28, 28, 40, 255),
                        outline=(62, 62, 84, 255), width=3)
    d.text((o + 84, o + 401), "송금 내역", font=F(38, 700), fill=(150, 156, 174), anchor="lm")
    d.text((o + CW - 84, o + 401), "아직 없음", font=F(44, 900), fill=CORAL, anchor="rm")
    lay = shadow_add(lay, 18, 150, 14)
    tag = pill("쿨한 척", 54, INK, LIME, 40, 18, 900)
    tag = shadow_add(tag, 12, 150, 8)
    top = cy - CH / 2

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, lay, W / 2, cy + int(34 * (1 - e)), alpha=e)
        if lt > 0.52:
            p = ease_out(clamp01((lt - 0.52) / 0.2))
            paste_c(fr, tag, W / 2 + 250, top + 86 + int(16 * (1 - p)), alpha=p, scale=1.35 - 0.35 * p)
    return with_cap(f, cap)


def sc_first4(cap):
    cy = 760
    CW, CH = 720, 660
    lay, off = card_layer(CW, CH, fill=(20, 20, 32, 248), outline=(80, 80, 108, 255))
    d = ImageDraw.Draw(lay)
    o = 30
    d.ellipse([o + CW / 2 - 92, o + 44, o + CW / 2 + 92, o + 228], fill=(66, 68, 96), outline=YELLOW, width=5)
    d.text((o + CW / 2, o + 134), "정", font=F(96, 900), fill=YELLOW, anchor="mm")
    d.text((o + CW / 2, o + 292), "정훈", font=F(74, 900), fill=WHITE, anchor="mm")
    d.text((o + CW / 2 + tw("정훈", 74, 900) / 2 + 16, o + 310), "(가명)", font=F(30, 700), fill=DIM, anchor="lm")
    d.text((o + CW / 2, o + 374), "금요일 회식방 · 6명", font=F(32, 600), fill=GREY, anchor="mm")
    tags = ["바로 보낼게~", "성격 좋음", "센스쟁이", "쿨한 척"]
    tag_lays = [pill(t, 36, (22, 40, 8), (206, 255, 40), 26, 12) for t in tags]
    tpos = []
    for row, idxs in enumerate(([0, 1], [2, 3])):
        row_w = sum(tag_lays[i].size[0] for i in idxs) + 18
        x = (CW - row_w) // 2
        for i in idxs:
            tpos.append((x, 432 + row * 80))
            x += tag_lays[i].size[0] + 18
    lay = shadow_add(lay, 18, 150, 14)
    left, top = W / 2 - CW / 2, cy - CH / 2

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, lay, W / 2, cy + int(36 * (1 - e)), alpha=e)
        for i, t in enumerate(tag_lays):
            at = 0.20 + i * 0.12
            if lt < at:
                continue
            p = ease_out(clamp01((lt - at) / 0.16))
            paste_c(fr, t, left + tpos[i][0] + t.size[0] / 2, top + tpos[i][1] + t.size[1] / 2,
                    alpha=p, scale=1.15 - 0.15 * p)
    return with_cap(f, cap)


def sc_mid1(cap):
    cy = 760
    CW, CH = 880, 600
    lay, off = card_layer(CW, CH, fill=(20, 20, 31, 248), outline=(80, 80, 106, 255))
    d = ImageDraw.Draw(lay)
    o = 30
    ch = pill("정산 현황", 32, INK, YELLOW, 24, 11)
    lay.alpha_composite(ch, (o + 44, o + 36))
    d.text((o + 44 + ch.size[0] + 20, o + 36 + ch.size[1] // 2), "회식 3일 뒤", font=F(36, 700), fill=GREY, anchor="lm")
    rows = [("✓", "서연 · 완납", False),
            ("✓", "도윤 · 완납", False),
            ("✓", "하은 · 완납", False),
            ("!", "정훈 · 미납", True)]
    box_lays = []
    for i, (num, txt, hot) in enumerate(rows):
        rl = Image.new("RGBA", (CW - 88, 92), (0, 0, 0, 0))
        rd = ImageDraw.Draw(rl)
        rd.rounded_rectangle([0, 0, CW - 89, 91], 26,
                             fill=(50, 44, 14, 255) if hot else (28, 28, 40, 255),
                             outline=YELLOW if hot else (62, 62, 84, 255), width=4 if hot else 2)
        rd.text((36, 46), num, font=F(44, 900), fill=YELLOW if hot else (124, 178, 112), anchor="lm")
        rd.text((110, 46), txt, font=F(46, 800), fill=WHITE if hot else (150, 156, 176), anchor="lm")
        if hot:
            rd.text((CW - 130, 46), "3일째", font=F(36, 800), fill=YELLOW, anchor="rm")
        box_lays.append(rl)
    lay = shadow_add(lay, 18, 150, 14)
    top = cy - CH / 2

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, lay, W / 2, cy + int(30 * (1 - e)), alpha=e)
        for i, rl in enumerate(box_lays):
            at = 0.14 + i * 0.12
            if lt < at:
                continue
            p = ease_out(clamp01((lt - at) / 0.16))
            cyr = top + 150 + i * 104 + 46
            paste_c(fr, rl, W / 2 + int(50 * (1 - p)), cyr, alpha=p)
    return with_cap(f, cap)


def sc_mid2(cap):
    items = [("sys", None, "회식 3일 뒤 · 금요일 회식방"),
             ("in", "서연", "정훈아, 정산 아직이지?ㅎㅎ"),
             ("in", "서연", "바쁘면 천천히 보내도 돼~"),
             ("sys", None, "정훈 · 읽음")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.06, 0.26, 0.70, 1.08], hl={3: CORAL})
    return with_cap(base, cap)


def sc_mid3(cap):
    items = [("sys", None, "회식 3일 뒤 · 금요일 회식방"),
             ("in", "정훈", "어? 계좌가 뭐였지?"),
             ("in", "서연", "아 여기! 3333-01-0000-0000"),
             ("in", "정훈", "아 ㅇㅋㅋ 확인!")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.05, 0.32, 0.88, 1.34], hl={1: YELLOW})
    return with_cap(base, cap)


def sc_mid4(cap):
    items = [("in", "정훈", "맞다, 그날 영상 봤어?ㅋㅋ"),
             ("in", "정훈", "ㄹㅇ 개웃기더라"),
             ("in", "도윤", "ㅋㅋㅋ나도 봤지"),
             ("in", "하은", "완전 웃겨ㅋㅋ"),
             ("sys", None, "정산 이야기 · 묻힘")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.05, 0.28, 0.60, 0.84, 1.14],
                       hl={0: YELLOW, 4: CORAL})
    return with_cap(base, cap)


def sc_mid5(cap):
    items = [("in", "서연", "정산 계좌 다시 보내줄게!"),
             ("in", "서연", "3333-01-0000-0000"),
             ("sys", None, "정훈 · 읽음, 답장 없음")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.06, 0.32, 0.84], hl={2: CORAL})
    return with_cap(base, cap)


def sc_endt1(cap):
    items = [("sys", None, "2주 뒤 · 금요일 회식방"),
             ("in", "서연", "정훈아, 지난번 정산 혹시 까먹었을까봐ㅎㅎ"),
             ("in", "서연", "바쁘면 말해줘!"),
             ("typing", None, "")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.05, 0.24, 0.70, 1.06])
    return with_cap(base, cap)


def sc_quote(cap):
    qm = Image.new("RGBA", (260, 220), (0, 0, 0, 0))
    ImageDraw.Draw(qm).text((10, 0), "“", font=F(260, 900, serif=True), fill=YELLOW, anchor="la")
    lines = [("아 맞다,", 118, WHITE), ("월급날 보낼게ㅎㅎ", 98, CORAL)]
    lays = []
    for txt, sz, col in lines:
        w = int(tw(txt, sz, 900)) + 80
        l = Image.new("RGBA", (w, int(sz * 1.36)), (0, 0, 0, 0))
        btext(ImageDraw.Draw(l), (w / 2, sz * 0.66), txt, sz, col, anchor="mm")
        lays.append(shadow_add(l, 14, 170, 9))
    att = Image.new("RGBA", (900, 60), (0, 0, 0, 0))
    ImageDraw.Draw(att).text((450, 30), "— 정산 미루기 빌런, 본인 말로는", font=F(38, 600), fill=GREY, anchor="mm")
    ys = [610, 790]

    def f(fr, lt, dur):
        paste_c(fr, qm, 220, 490, alpha=clamp01(lt / 0.2))
        for i, (l, y) in enumerate(zip(lays, ys)):
            at = 0.06 + i * 0.20
            p = ease_out(clamp01((lt - at) / 0.24))
            if p <= 0:
                continue
            paste_c(fr, l, W / 2 + 20, y + int(26 * (1 - p)), alpha=p)
        p3 = ease_out(clamp01((lt - 0.62) / 0.30))
        if p3 > 0:
            d = ImageDraw.Draw(fr)
            wbar = int(430 * p3)
            d.rounded_rectangle([W / 2 + 20 - wbar, 905, W / 2 + 20 + wbar, 921], 8, fill=CORAL)
        paste_c(fr, att, W / 2, 1010, alpha=clamp01((lt - 0.80) / 0.25))
    return with_cap(f, cap)


def sc_endt3(cap):
    items = [("sys", None, "2주 뒤 · 금요일 회식방"),
             ("in", "정훈", "아 맞다 월급날 보낼게ㅎㅎ"),
             ("in", "서연", "아 급한 건 아니에요!"),
             ("in", "서연", "천천히 하셔도 돼요ㅎㅎ"),
             ("in", "서연", "죄송해요ㅠㅠ")]
    base = chat_drawer("금요일 회식방", "6명", items, at=[0.05, 0.22, 0.54, 0.86, 1.30],
                       hl={2: CORAL, 3: CORAL, 4: CORAL})
    return with_cap(base, cap)


def sc_reversal(cap):
    cy = 760
    CW, CH = 900, 640
    card = Image.new("RGBA", (CW + 60, CH + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 38, 30 + CW, 38 + CH], 44, fill=(0, 0, 0, 180))
    card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([30, 30, 30 + CW - 1, 30 + CH - 1], 44, fill=(20, 20, 31, 248),
                        outline=(80, 80, 106, 255), width=4)
    o = 30
    ch = pill("상황 역전", 34, INK, YELLOW, 28, 12)
    card.alpha_composite(ch, (o + 44, o + 34))
    # row A — 받을 돈 있는 총대 (hot)
    d.rounded_rectangle([o + 36, o + 118, o + CW - 36, o + 340], 32, fill=(58, 22, 26, 255),
                        outline=(255, 88, 70, 255), width=4)
    d.text((o + 78, o + 162), "받을 돈 있는 총대", font=F(38, 800), fill=(255, 150, 136), anchor="lm")
    d.text((o + 78, o + 238), "“죄송해요…", font=F(60, 900), fill=(255, 240, 236), anchor="lm")
    d.text((o + 78, o + 302), "급한 건 아니에요”", font=F(60, 900), fill=(255, 240, 236), anchor="lm")
    # row B — 갚아야 할 정훈 (muted)
    d.rounded_rectangle([o + 36, o + 368, o + CW - 36, o + 578], 32, fill=(28, 28, 40, 255),
                        outline=(64, 64, 86, 255), width=3)
    d.text((o + 78, o + 412), "갚아야 할 정훈", font=F(38, 700), fill=(150, 156, 174), anchor="lm")
    d.text((o + 78, o + 498), "“월급날 보낼게ㅎㅎ”", font=F(60, 900), fill=(198, 204, 222), anchor="lm")

    def f(fr, lt, dur):
        e = ease_out(clamp01(lt / 0.26))
        paste_c(fr, card, W / 2, cy + int(30 * (1 - e)), alpha=e)
        if lt > 0.60:
            p = ease_out(clamp01((lt - 0.60) / 0.2))
            pulse = 0.5 + 0.5 * math.sin((lt - 0.60) * 9)
            ov = Image.new("RGBA", (CW - 60, 230), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            od.rounded_rectangle([2, 2, CW - 63, 227], 34, outline=(255, 126, 100, int(100 + 125 * pulse)), width=5)
            paste_c(fr, ov, W / 2, cy - CH / 2 + 118 + 111, alpha=p)
    return with_cap(f, cap)


def sc_identity(cap):
    chip = pill("톡까의 해부 결과", 34, INK, YELLOW, 26, 12)
    chip = shadow_add(chip, 10, 120, 6)
    l1 = Image.new("RGBA", (1000, 220), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (500, 110), "정산 미루기", 152, WHITE, anchor="mm")
    l1 = shadow_add(l1, 14, 170, 9)
    eq = Image.new("RGBA", (200, 160), (0, 0, 0, 0))
    btext(ImageDraw.Draw(eq), (100, 80), "=", 116, YELLOW, anchor="mm")
    q = Image.new("RGBA", (420, 300), (0, 0, 0, 0))
    btext(ImageDraw.Draw(q), (210, 150), "?", 240, YELLOW, anchor="mm")
    q2 = shadow_add(q, 18, 180, 12)

    def f(fr, lt, dur):
        paste_c(fr, chip, W / 2, 420, alpha=clamp01(lt / 0.2), dy=int(14 * (1 - clamp01(lt / 0.2))))
        p1 = ease_out(clamp01((lt - 0.10) / 0.24))
        paste_c(fr, l1, W / 2, 610 + int(26 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.40) / 0.2))
        paste_c(fr, eq, W / 2, 790 + int(18 * (1 - p2)), alpha=p2)
        p3 = ease_out(clamp01((lt - 0.68) / 0.24))
        pulse = 1.0 + 0.04 * math.sin(max(0, lt - 0.9) * 8)
        paste_c(fr, q2, W / 2, 990 + int(20 * (1 - p3)), alpha=p3, scale=(1.25 - 0.25 * p3) * pulse)
    return with_cap(f, cap)


def sc_def(cap):
    top = Image.new("RGBA", (800, 100), (0, 0, 0, 0))
    ImageDraw.Draw(top).text((400, 50), "‘안 갚는 게 아니라’", font=F(62, 700), fill=GREY, anchor="mm")
    l2 = Image.new("RGBA", (1000, 240), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (500, 120), "기억을 위탁", 160, WHITE, anchor="mm")
    l2 = shadow_add(l2, 14, 170, 9)
    l3 = Image.new("RGBA", (700, 300), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l3), (350, 150), "하는 놈", 188, YELLOW, anchor="mm")
    l3 = shadow_add(l3, 16, 180, 10)
    sub = Image.new("RGBA", (900, 70), (0, 0, 0, 0))
    ImageDraw.Draw(sub).text((450, 35), "돈은 그대로, 기억만 위탁된다", font=F(44, 600), fill=GREY, anchor="mm")

    def f(fr, lt, dur):
        p0 = ease_out(clamp01(lt / 0.20))
        paste_c(fr, top, W / 2, 440 + int(16 * (1 - p0)), alpha=p0)
        p2 = ease_out(clamp01((lt - 0.14) / 0.22))
        paste_c(fr, l2, W / 2, 640 + int(28 * (1 - p2)), alpha=p2)
        p3 = ease_out(clamp01((lt - 0.52) / 0.24))
        paste_c(fr, l3, W / 2, 880 + int(30 * (1 - p3)), alpha=p3, scale=1.22 - 0.22 * p3)
        paste_c(fr, sub, W / 2, 1060, alpha=clamp01((lt - 0.95) / 0.25))
    return with_cap(f, cap)


def sc_blame(cap):
    specs = [("기억은 위탁", WHITE, 126, 570), ("지갑은 내 것", WHITE, 126, 742), ("책임은 총대", CORAL, 132, 926)]
    lays = []
    for txt, col, sz, y in specs:
        w = int(tw(txt, sz, 900)) + 120
        l = Image.new("RGBA", (w, int(sz * 1.42)), (0, 0, 0, 0))
        btext(ImageDraw.Draw(l), (w / 2, sz * 0.70), txt, sz, col, anchor="mm")
        lays.append(shadow_add(l, 14, 170, 9))

    def f(fr, lt, dur):
        for i, (l, (_, _, _, y)) in enumerate(zip(lays, specs)):
            at = 0.06 + i * 0.24
            p = ease_out(clamp01((lt - at) / 0.24))
            if p <= 0:
                continue
            paste_c(fr, l, W / 2, y + int(34 * (1 - p)), alpha=p)
    return with_cap(f, cap)


def sc_who(cap):
    l1 = Image.new("RGBA", (1000, 200), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l1), (500, 100), "총대가 미안해지면", 112, WHITE, anchor="mm")
    l1 = shadow_add(l1, 14, 170, 9)
    l2 = Image.new("RGBA", (400, 140), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l2), (200, 70), "그 순간", 88, YELLOW, anchor="mm")
    l3 = Image.new("RGBA", (900, 300), (0, 0, 0, 0))
    btext(ImageDraw.Draw(l3), (450, 150), "지는 거다", 200, CORAL, anchor="mm")
    l3 = shadow_add(l3, 16, 180, 10)

    def f(fr, lt, dur):
        p1 = ease_out(clamp01(lt / 0.24))
        paste_c(fr, l1, W / 2, 590 + int(26 * (1 - p1)), alpha=p1)
        p2 = ease_out(clamp01((lt - 0.30) / 0.2))
        paste_c(fr, l2, W / 2, 760 + int(18 * (1 - p2)), alpha=p2)
        p3 = ease_out(clamp01((lt - 0.56) / 0.24))
        paste_c(fr, l3, W / 2, 960 + int(24 * (1 - p3)), alpha=p3, scale=1.18 - 0.18 * p3)
    return with_cap(f, cap)


def stamp_layer(word, size=200, col=CORAL, rot=-7):
    sw = max(4, int(size * 0.07))
    lines = word.split("\n")
    pad = int(min(80, max(46, size * 0.34)))
    lh = int(size * 1.30)
    wmax = max(tw(l, size, 900) for l in lines) + sw * 2 + int(size * 0.18)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10, 10, lay.size[0] - 10, lay.size[1] - 10], 34,
                        outline=col + (255,), width=max(8, int(size * 0.05)))
    for i, l in enumerate(lines):
        btext(d, (lay.size[0] / 2, pad + lh * i + lh / 2 - int(size * 0.05)), l, size, col,
              max(1, int(size * 0.010)), max(4, int(size * 0.04)), anchor="mm")
    return lay.rotate(rot, resample=Image.BICUBIC, expand=True)


def sc_stamp(cap):
    top = pill("톡까의 최종 판결", 40, INK, YELLOW, 34, 16)
    top = shadow_add(top, 10, 130, 6)
    st = stamp_layer("정산 미루기\n빌런", 148, CORAL, -6)
    st = shadow_add(st, 22, 205, 16)
    impact = 0.56

    def f(fr, lt, dur):
        pa = ease_out(clamp01(lt / 0.2))
        paste_c(fr, top, W / 2, 400 + int(14 * (1 - pa)), alpha=pa)
        if lt < impact:
            return
        t = lt - impact
        sc = 1.0 + 0.75 * (1 - ease_out(clamp01(t / 0.13)))
        paste_c(fr, st, W / 2, 885, alpha=min(1.0, 0.4 + t * 6), scale=sc)
        if t < 0.30:
            a = (1 - t / 0.30) ** 2
            ov = Image.new("RGBA", (W, H), (255, 236, 90, int(70 * a)))
            fr.alpha_composite(ov)
    return with_cap(f, cap)


def sc_end():
    t1 = Image.new("RGBA", (900, 330), (0, 0, 0, 0))
    btext(ImageDraw.Draw(t1), (450, 150), "톡해부", 238, WHITE, anchor="mm")
    t1 = shadow_add(t1, 18, 180, 12)
    t2 = Image.new("RGBA", (900, 120), (0, 0, 0, 0))
    ImageDraw.Draw(t2).text((450, 60), "talkhaebu.pages.dev", font=F(68, 900), fill=YELLOW, anchor="mm",
                            stroke_width=4, stroke_fill=BLACK)
    t3 = Image.new("RGBA", (900, 60), (0, 0, 0, 0))
    ImageDraw.Draw(t3).text((450, 30), "※ 등장인물·대화는 가상 재구성", font=F(30, 600), fill=DIM, anchor="mm")

    def f(fr, lt, dur):
        fr.alpha_composite(RINGS)
        p1 = ease_out(clamp01(lt / 0.26))
        paste_c(fr, t1, W / 2, 630 + int(26 * (1 - p1)), alpha=p1, scale=1.10 - 0.10 * p1)
        p2 = ease_out(clamp01((lt - 0.22) / 0.26))
        if p2 > 0:
            d = ImageDraw.Draw(fr)
            wbar = int(150 * p2)
            d.rounded_rectangle([W / 2 - wbar, 812, W / 2 + wbar, 830], 9, fill=YELLOW)
        p3 = ease_out(clamp01((lt - 0.36) / 0.26))
        paste_c(fr, t2, W / 2, 920 + int(16 * (1 - p3)), alpha=p3)
        paste_c(fr, t3, W / 2, 1150, alpha=clamp01((lt - 0.7) / 0.3))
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
    "first": ("한 입 ①", "영수증", YELLOW),
    "mid": ("한 입 ②", "3일 뒤", CORAL),
    "endtaste": ("한 입 ③", "2주 뒤", PURPLE),
    "verdict": ("마지막 한 입", "판결", LIME),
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
    w = int(tw(txt, 36, 800)) + 92
    h = 66
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=(8, 7, 14, 205), outline=(120, 120, 150, 90), width=2)
    d.ellipse([26, h / 2 - 9, 44, h / 2 + 9], fill=col)
    d.text((60, h / 2 - 1), txt, font=F(36, 800), fill=(238, 240, 250), anchor="lm")
    CHIP_CACHE[sec] = lay
    return lay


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
        ("first4", sc_first4, "gold", "first", [("pop", 0.45), ("whoosh", 0.45)], "rise"),
        ("mid1", sc_mid1, "ink", "mid", [("whoosh", 0.6), ("pop", 0.4)], "slide_l"),
        ("mid2", sc_mid2, "ink", "mid", [("pop", 0.5), ("typing", 0.3)], "rise"),
        ("mid3", sc_mid3, "ink", "mid", [("pop", 0.45), ("shush", 0.35)], "rise"),
        ("mid4", sc_mid4, "ink", "mid", [("pop", 0.45), ("zap", 0.4)], "rise"),
        ("mid5", sc_mid5, "ink", "mid", [("pop", 0.45), ("shush", 0.4)], "rise"),
        ("endt1", sc_endt1, "plum", "endtaste", [("whoosh", 0.55), ("typing", 0.32)], "slide_r"),
        ("endt2", sc_quote, "red", "endtaste", [("boom", 0.6), ("shush", 0.3)], "zoom"),
        ("endt3", sc_endt3, "plum", "endtaste", [("pop", 0.45), ("shush", 0.35)], "rise"),
        ("endt4", sc_reversal, "ink", "endtaste", [("pop", 0.45), ("whoosh", 0.45)], "rise"),
        ("verdict1", sc_identity, "ink", "verdict", [("whoosh", 0.5), ("pop", 0.45)], "slide_l"),
        ("verdict2", sc_def, "red", "verdict", [("pop", 0.45), ("zap", 0.45)], "zoom"),
        ("verdict3", sc_blame, "red", "verdict", [("pop", 0.4), ("boom", 0.5)], "rise"),
        ("verdict4", sc_who, "ink", "verdict", [("boom", 0.55), ("zap", 0.4)], "rise"),
        ("verdict5", sc_stamp, "red", "verdict", [("stamp_hit", 0.95, 0.56), ("crash", 0.3, 0.56)], "zoom"),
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
            paste_c(fr, chip, 66 + chip.size[0] / 2, 168 + int(10 * (1 - p)), alpha=p)
    if shot.sec != "end":
        br = Image.new("RGBA", (200, 50), (0, 0, 0, 0))
        ImageDraw.Draw(br).text((190, 25), "톡해부", font=F(34, 800), fill=(255, 255, 255, 120), anchor="rm")
        fr.alpha_composite(br, (W - 200 - 46, 146))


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
        # RGBA 합성 위해 layer alpha 그대로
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
        A = fr_old.convert("RGB")
        B = fr_new.convert("RGB")
        if shot.trans == "slide_l":
            dx = int(W * 0.16 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A, (-dx, 0))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B, (W - dx if dx else 0, 0))
            out = Image.blend(old, new, min(1.0, 0.25 + e * 0.75))
            out = Image.blend(A, out, 1.0) if False else out
        elif shot.trans == "slide_r":
            dx = int(W * 0.16 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A, (dx, 0))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B, (-W + dx, 0))
            out = Image.blend(old, new, min(1.0, 0.25 + e * 0.75))
        elif shot.trans == "zoom":
            z = 1.05 - 0.05 * e
            nw, nh = int(W * z), int(H * z)
            Bz = B.resize((nw, nh), Image.BILINEAR).crop(((nw - W) // 2, (nh - H) // 2, (nw - W) // 2 + W, (nh - H) // 2 + H))
            out = Image.blend(A, Bz, e)
        elif shot.trans == "fade":
            out = Image.blend(A, B, e)
        else:  # rise
            dy_o = int(-46 * e)
            dy_n = int(64 * (1 - e))
            old = Image.new("RGB", (W, H), (5, 4, 10))
            old.paste(A, (0, dy_o))
            new = Image.new("RGB", (W, H), (5, 4, 10))
            new.paste(B, (0, dy_n))
            out = Image.blend(old, new, e)
        return out
    return fr_new.convert("RGB")


def main():
    init_bg()
    tl = json.load(open(os.path.join(BASE, "timeline_v11.json")))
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
