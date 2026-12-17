#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v7 — 1080x1920 / 30fps 렌더러.

- 대본 타임라인(timeline_v3.json)은 build_timeline.py가 TTS 실측으로 자동 계산
- 컷은 0.5~1.2초 단위, 자막은 예능형 마커박스 + 두꺼운 외곽선(검정 셸 + 컬러 코어)
- 리포트 화면은 실제 PNG를 1:1 크롭·줌인(배경은 같은 화면 블러), 카톡 장면은 합성
사용:
  python3 render.py stills 3,8,15,22,30
  python3 render.py video ../talkhaebu-dopamine-shorts-v3-crush.mp4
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

W, H, FPS = 1080, 1920, 30
CAP_CY = 1372
TYPE_CY = 900

WHITE = (255, 255, 255)
BLACK = (6, 5, 9)
YELLOW = (255, 229, 0)
RED = (255, 55, 40)
LIME = (206, 255, 40)
PURPLE = (138, 100, 255)
INK = (14, 12, 18)
GREY = (150, 156, 172)

_fc = {}
_VAR = os.path.exists(FONT)


def F(size, weight=900):
    key = (int(size), int(weight))
    f = _fc.get(key)
    if f is None:
        f = ImageFont.truetype(FONT if _VAR else FONT_ALT, int(size))
        if _VAR:
            try:
                f.set_variation_by_axes([int(weight)])
            except Exception:
                pass
        _fc[key] = f
    return f


def tw(s, size, weight=900):
    return F(size, weight).getlength(s)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def clamp01(t):
    return max(0.0, min(1.0, t))


# ------------------------------------------------------------------ bold type
def btext(d, xy, s, size, fill, bw=None, ow=None, anchor="la"):
    """블랙 웨이트 + 검정 외곽선."""
    if ow is None:
        ow = min(max(3, int(size * 0.058)), 15)
    if bw is None:
        bw = max(1, int(size * 0.012))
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


def cap_layer(lines, size, maxw=885, gap=1.34, pad_y=None, align="c"):
    size = int(size)
    if pad_y is None:
        pad_y = int(size * 0.16)

    def lay_w(sz, py):
        return max(line_w(l, sz, py) for l in lines) + py * 2 + int(sz * 0.20) * 2

    while size > 24 and lay_w(size, pad_y) > maxw:
        size -= 2
        pad_y = int(size * 0.16)
    m = int(size * 0.20)
    lh = int(size * gap)
    tw_max = max(line_w(l, size, pad_y) for l in lines)
    lay = Image.new("RGBA", (int(tw_max + pad_y * 2 + m * 2), lh * len(lines) + m * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ow = min(max(3, int(size * 0.058)), 15)
    bw = max(1, int(size * 0.012))
    for li, s in enumerate(lines):
        y = m + li * lh
        wsum = line_w(s, size, pad_y)
        x0 = m + pad_y + ((tw_max - wsum) / 2 if align == "c" else 0)
        x = x0
        for seg, kind in parse(s):
            w = tw(seg, size)
            if kind == "y":
                bb = d.textbbox((x + pad_y, y), seg, font=F(size), anchor="la")
                d.rounded_rectangle([bb[0] - int(size * 0.16), bb[1] - int(size * 0.12),
                                     bb[2] + int(size * 0.16), bb[3] + int(size * 0.12)],
                                    radius=int(size * 0.14), fill=YELLOW)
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
REPORTS = {}
REPORT_BG = {}
CARDSRC = {}
CARD_MASK = {}
CARD_SHADOW = {}
CHATBASE = None
CARD_RECT = (56, 58, 1024, 1248)
VIEW_RECT = (44, 240, 1036, 1158)
CARD_R = 34


def init_bg():
    BG["dark"] = _bg(1, (6, 5, 12), (16, 11, 30), (120, 90, 255), (0.5, 0.22))
    BG["red"] = _bg(2, (18, 5, 8), (36, 7, 14), (255, 48, 40), (0.5, 0.32))
    BG["purple"] = _bg(3, (10, 6, 24), (28, 12, 54), (150, 90, 255), (0.5, 0.28))
    BG["night"] = _bg(4, (4, 6, 18), (8, 14, 40), (60, 120, 255), (0.5, 0.26))
    BG["yellow"] = _bg(5, (16, 12, 4), (34, 24, 6), (255, 200, 0), (0.5, 0.28))
    rng = np.random.default_rng(42)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1.0 - 0.60 * np.clip(((xx - W / 2) ** 2 / (W * 0.76) ** 2 +
                              (yy - H / 2) ** 2 / (H * 0.84) ** 2) - 0.22, 0, 1) ** 1.1
    for i in range(4):
        n = rng.normal(0, 10, (H, W)).astype(np.float32)
        ov = np.zeros((H, W, 4), dtype=np.uint8)
        ov[:, :, 3] = np.clip(250 * (1.0 - v) + n, 0, 255).astype(np.uint8)
        BG[f"ov{i}"] = Image.fromarray(ov, "RGBA")


def load_reports():
    for k, f in (("r1", "report-preview-1-share.png"), ("r2", "report-preview-2-roast.png"),
                 ("r3", "report-preview-3-character.png"), ("r4", "report-preview-4-some-temp.png"),
                 ("card", "kr-groupchat-roast-card.png")):
        p = os.path.join(AS, f)
        if not os.path.exists(p):
            continue
        img = Image.open(p).convert("RGB")
        REPORTS[k] = img
        CARDSRC[k] = img.crop(CARD_RECT)
        # 배경(블러)
        sc = max(W / img.width, H / img.height) * 1.15
        big = img.resize((int(img.width * sc), int(img.height * sc)), Image.LANCZOS)
        x = (big.width - W) // 2
        y = (big.height - H) // 2
        crop = big.crop((x, y, x + W, y + H)).convert("RGBA")
        crop = crop.filter(ImageFilter.GaussianBlur(32))
        crop.alpha_composite(Image.new("RGBA", (W, H), (8, 6, 14, 205)))
        REPORT_BG[k] = crop
        # 카드 마스크 + 그림자
        cw, ch = VIEW_RECT[2] - VIEW_RECT[0], VIEW_RECT[3] - VIEW_RECT[1]
        mask = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], CARD_R, fill=255)
        CARD_MASK[k] = mask
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([VIEW_RECT[0], VIEW_RECT[1] + 26,
                                              VIEW_RECT[2], VIEW_RECT[3] + 26], CARD_R,
                                             fill=(0, 0, 0, 195))
        CARD_SHADOW[k] = sh.filter(ImageFilter.GaussianBlur(28))


def build_chat_base():
    """가상 친구 단톡방 목업 (가명 인원만)."""
    lay = Image.new("RGBA", (W, H), (12, 12, 17, 255))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, W, 330], fill=(22, 22, 30, 255))
    d.rectangle([0, 328, W, 331], fill=(46, 46, 60, 255))
    d.text((50, 240), "‹", font=F(74), fill=(220, 224, 236), anchor="lm")
    d.ellipse([116, 202, 194, 280], fill=(58, 58, 76))
    d.text((155, 241), "모", font=F(44), fill=(214, 218, 232), anchor="mm")
    d.text((214, 228), "주말 모임방", font=F(46), fill=(238, 240, 248), anchor="lm")
    d.text((214, 282), "6명", font=F(30), fill=(140, 146, 162), anchor="lm")
    d.text((W - 96, 240), "오늘", font=F(30), fill=(130, 136, 152), anchor="rm")
    for k in range(3):
        d.ellipse([W - 46, 224 + k * 16, W - 36, 234 + k * 16], fill=(190, 194, 208))
    return lay


def bg_for(shot):
    if shot.bg.startswith("rpt:"):
        return REPORT_BG[shot.bg[4:]]
    if shot.bg == "chat":
        return CHATBASE
    return BG[shot.bg]


# ------------------------------------------------------------------ report shot
def draw_report(fr, key, cx, cy, zoom, rect=VIEW_RECT, radius=34):
    x0, y0, x1, y1 = rect
    aw, ah = x1 - x0, y1 - y0
    src = CARDSRC[key]
    s = max(aw / src.width, ah / src.height) * zoom
    sw, sh = aw / s, ah / s
    lx = max(0, min(src.width - sw, cx - sw / 2))
    ly = max(0, min(src.height - sh, cy - sh / 2))
    crop = src.crop((int(lx), int(ly), int(lx + sw), int(ly + sh))).resize((aw, ah), Image.LANCZOS)
    out = Image.new("RGBA", (aw, ah), (0, 0, 0, 0))
    out.paste(crop.convert("RGBA"), (0, 0), CARD_MASK[key])
    fr.alpha_composite(CARD_SHADOW[key], (0, 0))
    fr.alpha_composite(out, (x0, y0))


# ------------------------------------------------------------------ chat
def wrap(s, size, maxw):
    out = []
    for raw in s.split("\n"):
        cur = ""
        for ch in raw:
            if tw(cur + ch, size) > maxw and cur:
                out.append(cur)
                cur = ch
            else:
                cur += ch
        out.append(cur)
    return out


def bubble_layer(text, side, fs=46, maxw=700, name=None):
    lines = wrap(text, fs, maxw)
    lh = int(fs * 1.34)
    tw_max = max(tw(l, fs) for l in lines)
    px, py = 32, 24
    bw = int(tw_max + px * 2)
    bh = int(lh * len(lines) + py * 2)
    name_h = int(fs * 1.02) if name else 0
    lay = Image.new("RGBA", (bw + 26, bh + name_h + 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ox, oy = 13, 13 + name_h
    if side == "out":
        fill, tcol = (254, 229, 0), (26, 20, 4)
    else:
        fill, tcol = (46, 46, 60), (240, 240, 248)
    d.rounded_rectangle([ox - 5, oy - 2, ox + bw + 5, oy + bh + 6], int(fs * 0.46),
                        fill=(0, 0, 0, 110))
    d.rounded_rectangle([ox, oy, ox + bw, oy + bh], int(fs * 0.46), fill=fill)
    if name:
        d.text((ox + 4, 0), name, font=F(int(fs * 0.58), 700), fill=(164, 172, 190), anchor="la")
    for i, l in enumerate(lines):
        d.text((ox + px, oy + py + i * lh + lh / 2), l, font=F(fs, 480), fill=tcol, anchor="lm")
    return lay


def chat_stages(items, fs=46, maxw=700, gap=30, panel_w=780, x_left=60):
    bubbles = []
    offs = []
    prev_name = None
    for side, name, text in items:
        if side == "read":
            w_ = int(tw(text, 34)) + 44
            l = Image.new("RGBA", (w_ + 14, 62), (0, 0, 0, 0))
            ld = ImageDraw.Draw(l)
            ld.rounded_rectangle([7, 7, 7 + w_, 55], 24, fill=(62, 62, 78))
            ld.text((7 + w_ / 2, 31), text, font=F(34), fill=(206, 210, 224), anchor="mm")
            bubbles.append((side, l))
            offs.append(0)
        elif side == "sys":
            l = Image.new("RGBA", (int(tw(text, 36)) + 24, 56), (0, 0, 0, 0))
            ImageDraw.Draw(l).text((12, 8), text, font=F(36), fill=(122, 128, 144), anchor="la")
            bubbles.append((side, l))
            offs.append(0)
        else:
            nm = name if (side == "in" and name != prev_name) else None
            if name:
                prev_name = name
            if side == "out":
                prev_name = None
            bubbles.append((side, bubble_layer(text, side, fs, maxw, nm)))
            offs.append(int(fs * 1.02) if nm else 0)

    def compose(n, pop_last=False):
        tot = sum(bubbles[i][1].size[1] for i in range(n)) + gap * (n - 1)
        lay = Image.new("RGBA", (W, tot + 12), (0, 0, 0, 0))
        y = 0
        for i in range(n):
            side, b = bubbles[i]
            if side in ("out", "read"):
                x = W - x_left - b.size[0] + 13
            elif side == "sys":
                x = (W - b.size[0]) // 2
            else:
                x = x_left - 13
            lay.alpha_composite(b, (int(x), int(y)))
            y += b.size[1] + gap
        if pop_last and n:
            side, b = bubbles[n - 1]
            k = 1.20
            pb = b.resize((int(b.size[0] * k), int(b.size[1] * k)), Image.LANCZOS)
            if side in ("out", "read"):
                px = W - x_left - pb.size[0] + 13
            elif side == "sys":
                px = (W - pb.size[0]) // 2
            else:
                px = x_left - 13
            py = tot - b.size[1]
            lay.alpha_composite(pb, (int(px), int(py)))
        return lay

    stages = [compose(n) for n in range(1, len(bubbles) + 1)]
    pops = [compose(n, offs[n - 1] == 0) if n > 1 else compose(1) for n in range(1, len(bubbles) + 1)]
    # 최종 레이아웃 기준 각 버블의 위치
    rects, y = [], 0
    for bi, (side, b) in enumerate(bubbles):
        if side in ("out", "read"):
            x = W - x_left - b.size[0] + 13
        elif side == "sys":
            x = (W - b.size[0]) // 2
        else:
            x = x_left - 13
        rects.append((x + 6, y + 6 + offs[bi], b.size[0] - 12, b.size[1] - 12 - offs[bi]))
        y += b.size[1] + gap
    return stages, pops, rects


def stamp_layer(word, size=150, col=RED, rot=-9, pad=None):
    sw = max(4, int(size * 0.085))
    lines = word.split("\n")
    if pad is None:
        pad = int(max(54, size * 0.44))
    lh = int(size * 1.42)
    wmax = max(tw(l, size) for l in lines) + sw * 2 + int(size * 0.18)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([8, 8, lay.size[0] - 8, lay.size[1] - 8], 30,
                        outline=col + (255,), width=max(7, int(size * 0.055)))
    for i, l in enumerate(lines):
        btext(d, (lay.size[0] / 2 - tw(l, size) / 2, pad + lh * i + (lh - size) / 2 - int(size * 0.10)),
              l, size, col, max(1, int(size * 0.010)), max(3, int(size * 0.045)))
    return lay.rotate(rot, resample=Image.BICUBIC, expand=True)


# ------------------------------------------------------------------ shots
class Shot:
    def __init__(self, t0, t1, draw, bg="dark", flash=None, shake=None, cue=None):
        self.t0, self.t1, self._draw = t0, t1, draw
        self.bg, self.flash, self.shake, self.cue = bg, flash, shake, cue

    def draw(self, fr, lt):
        self._draw(fr, lt, self.t1 - self.t0)


def sc_cap(lines, size, cy=TYPE_CY, maxw=870, tilt=0.0, deco=None):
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


def sc_report(key, cx, cy, z0=1.0, z1=1.22, cap=None, cap_size=88):
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        p = ease_out(clamp01(lt / 0.8))
        draw_report(fr, key, cx, cy, z0 + (z1 - z0) * p)
        scrim(fr, 1130, H, 238, 1.5)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_chat(items, cap=None, cap_size=84, cy=780, fs=56, step_times=None, pop=0.13, circle=None, maxw=700):
    stages, pops, rects = chat_stages(items, fs=fs, maxw=maxw)
    if step_times is None:
        step_times = [i * 0.28 for i in range(len(stages))]
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        n = sum(1 for t in step_times if lt >= t)
        i = max(0, min(len(stages) - 1, n - 1))
        lay = pops[i] if (n and lt - step_times[i] < pop) else stages[i]
        top = max(360, cy - stages[-1].size[1] / 2)
        fr.alpha_composite(lay, (0, int(top)))
        if circle is not None:
            ci, at = circle
            if n > ci and ci < len(rects):
                a = clamp01((lt - step_times[ci] - 0.02) / 0.12)
                if a > 0:
                    x, y, bw, bh = rects[ci]
                    col = (255, 60, 50, int(235 * a))
                    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    od = ImageDraw.Draw(ov)
                    od.ellipse([max(10, x - 16), int(top) + y + 2,
                                min(W - 10, x + bw + 16), int(top) + y + bh - 2],
                               outline=col, width=9)
                    fr.alpha_composite(ov)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_stamp(word, color=RED, size=150, cy=800, cap=None):
    st_s = pop_steps(shadow_add(stamp_layer(word, size, color), 26, 215, 18), (1.85, 1.32, 1.06, 1.0))
    extra = pop_steps(shadow_add(cap_layer(cap, 86))) if cap else None
    base_h = stamp_layer(word, size, color)

    def f(fr, lt, dur):
        k = min(len(st_s) - 1, int(lt / 0.035))
        lay = st_s[k] if lt < 0.16 else st_s[-1]
        paste_c(fr, lay, W / 2, cy, dy=int(18 * (1 - ease_out(lt / 0.22))))
        if extra and lt > 0.08:
            e = extra[min(len(extra) - 1, int((lt - 0.08) / 0.045))] if (lt - 0.08) < 0.16 else extra[-1]
            paste_c(fr, e, W / 2, cy + base_h.size[1] / 2 + 92)
    return f


def sc_clock(cap, cy=760, cap_size=80, time="02:11", ampm="AM", badge="읽음", badge_col=None):
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size)))
    badge_col = badge_col or LIME

    def f(fr, lt, dur):
        pulse = 1.0 + 0.015 * math.sin(lt * 11)
        lay = Image.new("RGBA", (W, 470), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.text((W / 2, 175), time, font=F(int(300 * pulse)), fill=WHITE, anchor="mm",
               stroke_width=14, stroke_fill=BLACK)
        d.text((W / 2, 392), ampm, font=F(54), fill=(140, 152, 190), anchor="mm")
        paste_c(fr, lay, W / 2, cy)
        if badge and lt > 0.22:
            a = clamp01((lt - 0.22) / 0.16)
            bw_ = int(tw(badge, 54)) + 110
            pil = Image.new("RGBA", (bw_, 100), (0, 0, 0, 0))
            pd = ImageDraw.Draw(pil)
            pd.rounded_rectangle([0, 0, bw_ - 1, 99], 50, fill=badge_col)
            pd.text((bw_ / 2, 50), badge, font=F(54), fill=INK, anchor="mm")
            paste_c(fr, pil, W / 2, cy + 290, a)
        k = min(len(cap_s) - 1, int(lt / 0.045))
        paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_typing(cap, cy=760, cap_size=80, hours="3:00"):
    """상대 '입력 중' 점멸 + 흘러간 시간 — 답장 없는 카톡 대기 화면."""
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size)))

    def f(fr, lt, dur):
        lay = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        bx, by = 70, 40
        d.rounded_rectangle([bx + 6, by + 8, bx + 366, by + 168], 56, fill=(0, 0, 0, 120))
        d.rounded_rectangle([bx, by, bx + 360, by + 160], 56, fill=(46, 46, 60))
        for i in range(3):
            a = 0.30 + 0.70 * (0.5 + 0.5 * math.sin(lt * 7.5 - i * 0.85))
            c = int(210 * a + 40)
            d.ellipse([bx + 86 + i * 74, by + 58, bx + 132 + i * 74, by + 104],
                      fill=(c, c, c + 10))
        pulse = 1.0 + 0.012 * math.sin(lt * 9)
        d.text((W / 2, 400), hours, font=F(int(250 * pulse)), fill=WHITE, anchor="mm",
               stroke_width=13, stroke_fill=BLACK)
        d.text((W / 2, 606), "답장 없음 · 읽음 표시만", font=F(48), fill=(150, 156, 172), anchor="mm",
               stroke_width=3, stroke_fill=BLACK)
        paste_c(fr, lay, W / 2, cy)
        k = min(len(cap_s) - 1, int(lt / 0.045))
        paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_days(cap, cy=800, cap_size=92):
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size)))

    def f(fr, lt, dur):
        days = ["수", "목", "금", "토"]
        bw, gap = 200, 24
        total = bw * 4 + gap * 3
        x0 = (W - total) / 2
        for i, dd in enumerate(days):
            on = lt >= 0.14 + i * 0.10
            lay = Image.new("RGBA", (bw, 260), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            fill = (34, 34, 46, 255) if on else (22, 22, 30, 255)
            edge = (255, 60, 50, 255) if (on and i == 3) else ((206, 255, 40, 255) if (on and i == 0) else (56, 56, 72, 255))
            d.rounded_rectangle([0, 0, bw, 260], 28, fill=fill, outline=edge, width=5)
            d.text((bw / 2, 60), dd, font=F(48), fill=(206, 210, 224), anchor="mm")
            lab = "읽음" if i == 0 else ("답장" if i == 3 else "·")
            col = LIME if i == 0 else (RED if i == 3 else (92, 98, 112))
            d.text((bw / 2, 150), lab, font=F(44), fill=col if on else (86, 92, 106), anchor="mm")
            d.text((bw / 2, 218), "사흘" if i == 3 else "", font=F(26), fill=(120, 126, 142), anchor="mm")
            paste_c(fr, lay, x0 + i * (bw + gap) + bw / 2, cy)
        k = min(len(cap_s) - 1, int(lt / 0.045))
        paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_collage(cap, stamps=None):
    cap_s = pop_steps(shadow_add(cap_layer(cap, 104)))
    specs = stamps or [("이기주의형", RED, -8, 0.30), ("시간차 빌런", PURPLE, 6, 0.46),
                       ("투명인간형", LIME, -5, 0.62)]
    lays = [(shadow_add(stamp_layer(w, 92, c, r), 20, 205, 12), at) for w, c, r, at in specs]

    def f(fr, lt, dur):
        ys = [470, 800, 1120]
        for i, (lay, at) in enumerate(lays):
            if lt >= at - 0.20:
                a = clamp01((lt - (at - 0.20)) / 0.12)
                sc = 1.0 + 0.45 * (1 - ease_out((lt - (at - 0.20)) / 0.16))
                l2 = lay.resize((int(lay.size[0] * sc), int(lay.size[1] * sc)), Image.LANCZOS) if sc > 1.01 else lay
                paste_c(fr, l2, W / 2 + (i - 1) * 62, ys[i], a)
        k = min(len(cap_s) - 1, int(lt / 0.045))
        paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_end(final=False, cap=None, tagline=None, cy=760, cta="지금 니네 단톡방도"):
    cap_s = pop_steps(shadow_add(cap_layer(cap, 130))) if cap else None
    rings = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rings)
    for r in range(8, 0, -1):
        rr = 150 + r * 72
        rd.ellipse([W / 2 - rr, cy - rr, W / 2 - rr + 2 * rr, cy - rr + 2 * rr],
                   fill=(255, 229, 0, 7))
    rings = rings.filter(ImageFilter.GaussianBlur(2))

    def f(fr, lt, dur):
        fr.alpha_composite(rings)
        lay = Image.new("RGBA", (W, 660), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        pop = 1.0 + 0.05 * (1 - ease_out(lt / 0.22))
        lg = "톡해부"
        wl = tw(lg, int(196 * pop))
        ld.text((W / 2 - wl / 2, 96), lg, font=F(int(196 * pop)),
                fill=WHITE, stroke_width=14, stroke_fill=BLACK)
        ld.rounded_rectangle([W / 2 - 118, 374, W / 2 + 118, 390], 8, fill=YELLOW)
        ld.text((W / 2, 448), "talkhaebu.pages.dev", font=F(62), fill=YELLOW, anchor="mm",
                stroke_width=3, stroke_fill=(0, 0, 0))
        if tagline:
            ld.text((W / 2, 542), tagline, font=F(38), fill=(196, 202, 220), anchor="mm")
        paste_c(fr, lay, W / 2, cy)
        if final:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            pulse = 0.5 + 0.5 * math.sin(lt * 8)
            od.rounded_rectangle([W / 2 - 400, 1086, W / 2 + 400, 1236], 74,
                                 outline=(255, 229, 0, int(150 + 105 * pulse)), width=6)
            od.text((W / 2, 1161), cta, font=F(58), fill=WHITE, anchor="mm")
            fr.alpha_composite(ov)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


# ------------------------------------------------------------------ timeline
def load_timeline():
    return json.load(open(os.path.join(BASE, "timeline_v7.json")))


def sc_days4(cap, cy=780, cap_size=92):
    """수 → 목 → 금, 읽음/무응답/사흘 뒤 답장 — 단톡방 방치 타임라인."""
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size)))

    def f(fr, lt, dur):
        days = [("수", "읽음", LIME), ("목", "·", (92, 98, 112)), ("금", "답장", RED)]
        bw, gap = 280, 26
        total = bw * 3 + gap * 2
        x0 = (W - total) / 2
        for i, (dd, lab, col) in enumerate(days):
            on = lt >= 0.10 + i * 0.13
            lay = Image.new("RGBA", (bw, 300), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            fill = (34, 34, 46, 255) if on else (22, 22, 30, 255)
            edge = (col + (255,)) if on else (56, 56, 72, 255)
            d.rounded_rectangle([0, 0, bw, 300], 30, fill=fill, outline=edge, width=6)
            d.text((bw / 2, 74), dd, font=F(56), fill=(206, 210, 224), anchor="mm")
            d.text((bw / 2, 178), lab, font=F(60) if on else F(46), fill=col if on else (86, 92, 106), anchor="mm")
            tag = {0: "수요일", 1: "무응답", 2: "금요일 밤"}[i]
            d.text((bw / 2, 254), tag, font=F(28), fill=(120, 126, 142), anchor="mm")
            paste_c(fr, lay, x0 + i * (bw + gap) + bw / 2, cy)
        k = min(len(cap_s) - 1, int(lt / 0.045))
        paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_quote(quote, cap=None, cap_size=92, cy=740, size=96):
    """말풍선에서 뽑아온 대사 한 줄을 큰 인용 카드로."""
    ql = quote if isinstance(quote, (list, tuple)) else [quote]
    q = pop_steps(shadow_add(cap_layer(ql, size, maxw=940)))
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        k = min(len(q) - 1, int(lt / 0.045))
        paste_c(fr, q[k] if lt < 0.18 else q[-1], W / 2, cy)
        if cap_s:
            k2 = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k2] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_vote(stage=1, cap=None, cy=735, cap_size=84):
    """카톡 단톡방 투표 목업 — 5명 투표, 한 명만 안 누름(stage=2에서 마감 임박·미참여 강조)."""
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None

    def f(fr, lt, dur):
        lay = Image.new("RGBA", (900, 640), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([0, 0, 899, 639], 40, fill=(26, 26, 36, 252), outline=(62, 62, 82, 255), width=4)
        d.rounded_rectangle([36, 44, 176, 108], 32, fill=LIME)
        d.text((106, 76), "투표", font=F(40), fill=INK, anchor="mm")
        d.text((200, 58), "언제 모일까?", font=F(48), fill=WHITE, anchor="la")
        if stage >= 2:
            pulse = 0.5 + 0.5 * math.sin(lt * 9)
            d.rounded_rectangle([608, 48, 864, 104], 28,
                                fill=(int(150 + 60 * pulse), 26, 22, 255))
            d.text((736, 76), "마감 3시간 전", font=F(34), fill=WHITE, anchor="mm")
        opts = [("토요일 저녁", "토"), ("일요일 점심", "일"), ("다음 주 주말", "다")]
        voters = [[2, 1], [1], [1, 1]]
        names_v = ["지", "민", "혜", "태", "연"]
        vi = 0
        for i, (label, _) in enumerate(opts):
            y = 150 + i * 106
            d.rounded_rectangle([36, y, 864, y + 90], 28, fill=(38, 38, 52, 255), outline=(58, 58, 76, 255), width=3)
            d.text((66, y + 45), label, font=F(42), fill=(226, 230, 242), anchor="lm")
            for j, n in enumerate(voters[i]):
                cx = 740 + j * 54
                col = (88, 120, 255) if (i + j) % 2 else LIME
                d.ellipse([cx - 21, y + 24, cx + 21, y + 66], fill=col)
                d.text((cx, y + 45), names_v[vi % len(names_v)], font=F(26), fill=INK, anchor="mm")
                vi += 1
        # 미참여자
        y = 456
        d.rounded_rectangle([36, y, 864, y + 150], 30,
                            fill=(30, 30, 42, 255) if stage < 2 else (52, 20, 22, 255),
                            outline=(58, 58, 76, 255) if stage < 2 else (255, 70, 55, 255), width=4)
        d.ellipse([64, y + 34, 144, y + 114], fill=(70, 70, 90) if stage < 2 else (120, 46, 44))
        d.text((104, y + 74), "상", font=F(46), fill=(208, 212, 228), anchor="mm")
        d.text((170, y + 40), "상철", font=F(40), fill=(226, 230, 242), anchor="la")
        d.text((170, y + 92), "아직 안 누름", font=F(31),
               fill=(140, 146, 166) if stage < 2 else (255, 120, 105), anchor="la")
        paste_c(fr, lay, W / 2, cy)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_members(names=("지훈", "민수", "지혜", "태호", "서연", "상철"), cap=None, cy=760, cap_size=88):
    """6명 전원 확정 — 한 명씩 초록 체크로 채워지는 명단 그리드."""
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None
    cells = []
    for i, nm in enumerate(names):
        lay = Image.new("RGBA", (268, 210), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([0, 0, 267, 209], 32, fill=(26, 26, 36, 255), outline=(60, 60, 80, 255), width=3)
        d.ellipse([84, 24, 184, 124], fill=(58, 58, 80))
        d.text((134, 74), nm[0], font=F(50), fill=(216, 220, 236), anchor="mm")
        d.text((134, 154), nm, font=F(38), fill=(226, 230, 242), anchor="mm")
        cells.append(lay)

    def f(fr, lt, dur):
        CW, CH, GX, GY = 268, 210, 34, 30
        tot_w = CW * 3 + GX * 2
        x0 = (W - tot_w) / 2
        y0 = cy - (CH * 2 + GY) / 2
        for i in range(len(names)):
            on = lt >= 0.05 + i * 0.085
            if not on:
                continue
            r_, c_ = divmod(i, 3)
            x = x0 + c_ * (CW + GX)
            y = y0 + r_ * (CH + GY)
            sc = 1.0 + 0.18 * (1 - ease_out((lt - (0.05 + i * 0.085)) / 0.14))
            lay = cells[i]
            if sc > 1.01:
                lay = lay.resize((int(CW * sc), int(CH * sc)), Image.LANCZOS)
            fr.alpha_composite(lay, (int(x + CW / 2 - lay.size[0] / 2), int(y + CH / 2 - lay.size[1] / 2)))
            a = clamp01((lt - (0.05 + i * 0.085) - 0.08) / 0.10)
            if a > 0:
                d = ImageDraw.Draw(fr)
                cx, cyy = x + 216, y + 46
                d.ellipse([cx - 30, cyy - 30, cx + 30, cyy + 30], fill=(206, 255, 40, int(255 * a)))
                d.text((cx, cyy), "✓", font=F(34), fill=INK, anchor="mm")
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def sc_days3(cap=None, cy=780, cap_size=92):
    """수 읽음 → 목 무응답 → 금 사흘째 — 정산 톡 이후 잠수 타임라인."""
    cap_s = pop_steps(shadow_add(cap_layer(cap, cap_size))) if cap else None
    days = [("수", "읽음", LIME, "정산 톡"), ("목", "무응답", (120, 126, 146), "조용"), ("금", "사흘째", RED, "안 읽음")]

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
            d.text((bw / 2, 74), dd, font=F(56), fill=(206, 210, 224), anchor="mm")
            d.text((bw / 2, 176), lab, font=F(54) if on else F(44),
                   fill=col if on else (86, 92, 106), anchor="mm")
            d.text((bw / 2, 252), tag, font=F(28), fill=(120, 126, 142), anchor="mm")
            paste_c(fr, lay, x0 + i * (bw + gap) + bw / 2, cy)
        if cap_s:
            k = min(len(cap_s) - 1, int(lt / 0.045))
            paste_c(fr, cap_s[k] if lt < 0.16 else cap_s[-1], W / 2, CAP_CY)
    return f


def build_shots(tl):
    m = tl["marks"]
    seg = {s["id"]: s for s in tl["segments"]}
    end = tl["duration"]

    def mid(i, f=0.52):
        return seg[i]["start"] + seg[i]["dur"] * f

    S_ = "상철"
    M = "민수"
    JY = "지혜"
    TH = "태호"

    S = []
    # ---------------------------------------------------------------- HOOK
    S.append(Shot(m["hook1"], m["hook1"] + 0.74, sc_cap(["약속 잡을 때"], 380, tilt=-2), bg="red",
                  flash=(255, 55, 40), shake=(0.30, 24), cue=[("boom", 1.0), ("crash", 0.45)]))
    S.append(Shot(m["hook1"] + 0.74, m["hook2"], sc_cap(["[단톡방 빌런]"], 300), bg="red",
                  shake=(0.15, 16), cue=[("whoosh", 0.90)]))
    S.append(Shot(m["hook2"], m["hook2"] + 0.58, sc_cap(["이 셋만 없으면"], 300), bg="dark",
                  flash=(255, 255, 255), shake=(0.22, 26), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["hook2"] + 0.58, m["a1"],
                  sc_cap(["{모임 성사됨}ㅋㅋ"], 320, cy=860),
                  bg="dark", flash=(255, 229, 0), shake=(0.18, 14), cue=[("zap", 0.85)]))

    # ---------------------------------------------------------------- TYPE 1 · 영혼 없는 다 좋음형
    S.append(Shot(m["a1"], m["a1"] + 0.55,
                  sc_chat([("out", None, "이번 주말에\n모임 한 번 하자")],
                          cap=["첫째,"], cap_size=110, cy=800), bg="chat",
                  shake=(0.12, 10), cue=[("pop", 0.8), ("typing", 0.3)]))
    S.append(Shot(m["a1"] + 0.55, m["a2"], sc_cap(["첫째,", "[다 좋음형]"], 260), bg="chat",
                  flash=(255, 255, 255), cue=[("zap", 0.8)]))
    S.append(Shot(m["a2"], m["a2"] + 0.80,
                  sc_chat([("out", None, "이번 주말에\n모임 한 번 하자"),
                           ("in", S_, "난 언제든 상관없어~\n다 맞춰!")],
                          cap=["{‘난 언제든", "상관없어~’}"], cap_size=104, cy=770,
                          step_times=[0.0, 0.20], circle=(1, 0)), bg="chat",
                  flash=(255, 255, 255), shake=(0.16, 16),
                  cue=[("pop", 0.7), ("typing", 0.35)]))
    S.append(Shot(m["a2"] + 0.80, m["a3"],
                  sc_quote(["‘난 언제든 상관없어~", "다 맞춰!’"], cap=["제일 편한 사람"], cap_size=90,
                           cy=890, size=104), bg="dark", shake=(0.10, 10), cue=[("pop", 0.6)]))
    S.append(Shot(m["a3"], m["a4"], sc_vote(stage=1, cap=["그래서 [투표] 올렸더니"], cap_size=100, cy=785),
                  bg="chat", flash=(255, 255, 255), cue=[("pop", 0.7), ("whoosh", 0.7)]))
    S.append(Shot(m["a4"], m["a4"] + 0.66, sc_vote(stage=2, cap=["마감 세 시간 전"], cap_size=96, cy=785),
                  bg="chat", shake=(0.14, 12), cue=[("zap", 0.8)]))
    S.append(Shot(m["a4"] + 0.66, m["a5"], sc_cap(["마감 세 시간 전까지", "[잠수]"], 250, cy=860),
                  bg="red", flash=(255, 55, 40), shake=(0.20, 18), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["a5"], m["b1"], sc_stamp("영혼 없는\n다 좋음형", RED, 150, cap=["첫 번째 유형"]),
                  bg="dark", flash=(255, 55, 40), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- TYPE 2 · 다 정한 뒤 뒤통수형
    S.append(Shot(m["b1"], m["b1"] + 0.46,
                  sc_chat([("out", None, "토요일 저녁 6시,\n역 앞 고기집!")],
                          cap=["둘째,"], cap_size=110, cy=800), bg="chat",
                  shake=(0.12, 10), cue=[("pop", 0.8), ("typing", 0.3)]))
    S.append(Shot(m["b1"] + 0.46, m["b2"], sc_cap(["둘째,", "[뒤통수형]"], 260), bg="chat",
                  flash=(255, 255, 255), cue=[("zap", 0.8)]))
    S.append(Shot(m["b2"], m["b2"] + 1.06,
                  sc_chat([("out", None, "토요일 저녁 6시,\n역 앞 고기집!"),
                           ("in", M, "좋아ㅋㅋ"),
                           ("in", JY, "난 가능!")],
                          cap=["겨우 날짜·장소", "[다 잡음]"], cap_size=104, cy=760,
                          step_times=[0.0, 0.20, 0.40], circle=(1, 0)), bg="chat",
                  flash=(255, 255, 255), shake=(0.14, 12),
                  cue=[("pop", 0.7), ("typing", 0.3), ("pop", 0.5)]))
    S.append(Shot(m["b2"] + 1.06, m["b3"], sc_members(cap=["6명 [확정]"], cy=740, cap_size=104),
                  bg="dark", flash=(255, 229, 0), shake=(0.16, 14),
                  cue=[("pop", 0.6), ("pop", 0.5), ("pop", 0.5), ("zap", 0.6)]))
    S.append(Shot(m["b3"], m["b3"] + 1.10,
                  sc_chat([("out", None, "토요일 6시, 예약까지\n완료했어ㅋㅋ"),
                           ("in", M, "아 나 그날\n가족모임 있는데…")],
                          cap=["{‘아 나 그날", "가족모임 있는데…’}"], cap_size=100, cy=770,
                          step_times=[0.0, 0.22], circle=(1, 0)), bg="chat",
                  flash=(255, 255, 255), shake=(0.18, 18),
                  cue=[("pop", 0.7), ("typing", 0.35), ("crash", 0.3)]))
    S.append(Shot(m["b3"] + 1.10, m["b4"],
                  sc_quote(["‘아 나 그날", "가족모임 있는데…’"], cap=["예약까지 했는데"], cap_size=88,
                           cy=880, size=104), bg="dark", shake=(0.10, 10), cue=[("shush", 0.8)]))
    S.append(Shot(m["b4"], m["b5"], sc_cap(["그 얘기는", "[왜 이제]"], 300, cy=860), bg="red",
                  flash=(255, 55, 40), shake=(0.22, 20), cue=[("boom", 0.9), ("crash", 0.3)]))
    S.append(Shot(m["b5"], m["c1"], sc_stamp("다 정하고\n뒤통수형", RED, 168, cap=["두 번째 유형"]),
                  bg="dark", flash=(255, 55, 40), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- TYPE 3 · 정산·회비 시차형
    S.append(Shot(m["c1"], m["c1"] + 0.62,
                  sc_chat([("in", TH, "여기 고기 맛있다ㅋㅋ\n2차 가자!")],
                          cap=["셋째,"], cap_size=110, cy=800,
                          step_times=[0.0], circle=(0, 0)), bg="chat",
                  shake=(0.12, 10), cue=[("pop", 0.8), ("typing", 0.3)]))
    S.append(Shot(m["c1"] + 0.62, m["c2"], sc_cap(["셋째,", "[정산 시차형]"], 260), bg="chat",
                  flash=(255, 255, 255), cue=[("zap", 0.8)]))
    S.append(Shot(m["c2"], m["c2"] + 0.66,
                  sc_chat([("in", TH, "여기 고기 맛있다ㅋㅋ\n2차 가자!"),
                           ("in", JY, "콜! 2차는 내가\n찾아볼게ㅋㅋ")],
                          cap=["1차 2차", "제일 [신나게 먹고]"], cap_size=104, cy=770,
                          step_times=[0.0, 0.22], circle=(0, 0)), bg="chat",
                  flash=(255, 255, 255), shake=(0.14, 12),
                  cue=[("pop", 0.7), ("typing", 0.3)]))
    S.append(Shot(m["c2"] + 0.66, m["c3"], sc_cap(["제일 [신나게] 먹고"], 300, cy=860), bg="purple",
                  flash=(140, 90, 255), shake=(0.18, 16), cue=[("pop", 0.7), ("zap", 0.6)]))
    S.append(Shot(m["c3"], m["c3"] + 0.62,
                  sc_chat([("out", None, "어제 1차 2차 값,\n각자 계산했지?ㅎㅎ")],
                          cap=["정산 톡 올리면"], cap_size=104, cy=790,
                          step_times=[0.0]), bg="chat",
                  shake=(0.10, 8), cue=[("pop", 0.7), ("typing", 0.3)]))
    S.append(Shot(m["c3"] + 0.62, m["c4"], sc_cap(["정산 톡에", "[갑자기]"], 300, cy=860), bg="red",
                  flash=(255, 55, 40), shake=(0.20, 18), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["c4"], m["c5"], sc_days3(cap=["사흘째", "[안 읽음]"], cap_size=100, cy=760),
                  bg="chat", flash=(255, 255, 255), shake=(0.14, 12),
                  cue=[("pop", 0.6), ("shush", 0.8)]))
    S.append(Shot(m["c5"], m["d1"], sc_stamp("정산·회비\n시차형", PURPLE, 150, cap=["세 번째 유형"]),
                  bg="dark", flash=(140, 90, 255), shake=(0.34, 30),
                  cue=[("stamp_hit", 1.0), ("crash", 0.35)]))

    # ---------------------------------------------------------------- OUTRO
    S.append(Shot(m["d1"], m["d1"] + 0.78,
                  sc_collage(cap=["우리 방에도 {한 명} 있음"],
                             stamps=[("다 좋음형", RED, -8, 0.02),
                                     ("뒤통수형", PURPLE, 6, 0.10),
                                     ("정산 시차형", LIME, -5, 0.18)]), bg="purple",
                  flash=(255, 255, 255), shake=(0.20, 20),
                  cue=[("pop", 0.65), ("pop", 0.6), ("stamp_hit", 0.8)]))
    S.append(Shot(m["d1"] + 0.78, m["d2"], sc_cap(["아마 니네도"], 320, cy=820), bg="dark",
                  flash=(255, 255, 255), shake=(0.16, 16), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["d2"], m["d2"] + 0.88, sc_cap(["누가 약속 제일", "많이 [깼는지]"], 240), bg="dark",
                  shake=(0.10, 10), cue=[("pop", 0.6)]))
    S.append(Shot(m["d2"] + 0.88, m["d3"], sc_cap(["[궁금하면]"], 320, cy=860), bg="red",
                  flash=(255, 55, 40), shake=(0.18, 16), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["d3"], m["d3"] + 0.68, sc_cap(["카톡 [내보내기]"], 300), bg="red",
                  flash=(255, 55, 40), shake=(0.18, 18), cue=[("boom", 0.95), ("crash", 0.3)]))
    S.append(Shot(m["d3"] + 0.68, m["d4"], sc_cap(["[내보내기]", "한 번 해봐"], 250, cy=830), bg="dark",
                  flash=(255, 229, 0), cue=[("zap", 0.8)]))
    S.append(Shot(m["d4"], m["d4"] + 0.74, sc_cap(["{약속 파투}", "1등 다 나옴ㅋㅋ"], 240, cy=840),
                  bg="red", flash=(255, 55, 40), shake=(0.22, 20), cue=[("zap", 0.85), ("crash", 0.3)]))
    S.append(Shot(m["d4"] + 0.74, m["d5"],
                  sc_end(cap=["{한 번만} 해보면"], tagline="카톡 대화방 3분 분석"),
                  bg="dark", flash=(255, 229, 0), shake=(0.16, 16), cue=[("whoosh", 0.9)]))
    S.append(Shot(m["d5"], end, sc_end(final=True, tagline="카톡 대화방 3분 분석", cta="지금 우리 모임방도"),
                  bg="dark", cue=[("boom", 1.0), ("riser", 0.35)]))
    return S, end

# ------------------------------------------------------------------ render
def render_frame(shots, t, idx):
    shot = next((s for s in shots if s.t0 <= t < s.t1), shots[-1])
    lt = t - shot.t0
    fr = bg_for(shot).copy()
    shot.draw(fr, lt)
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
    load_reports()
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
