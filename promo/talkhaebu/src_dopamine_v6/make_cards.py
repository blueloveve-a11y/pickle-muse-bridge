#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 6탄 — 단톡방 입만 산 놈 3종 풍자 카드 (1080x1080).

Pillow + Noto Sans KR(가변) / Noto Serif CJK KR 로 직접 조판.
출력: promo/talkhaebu/kr-talkative-roast-card.png
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)
OUT = os.path.join(AS, "kr-talkative-roast-card.png")

SANS = os.path.join(AS, "src_dopamine/fonts/NotoSansKR.ttf")   # 가변 웨이트
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
SANS_ALT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

W = H = 1080
WHITE = (255, 255, 255)
YELLOW = (255, 229, 0)
RED = (255, 66, 48)
LIME = (206, 255, 40)
PURPLE = (150, 110, 255)
GREY = (168, 174, 190)
DIM = (120, 126, 142)
INK = (12, 10, 16)

_fc = {}
_has_var = os.path.exists(SANS)


def F(size, weight=900, serif=False):
    key = (int(size), int(weight), serif)
    f = _fc.get(key)
    if f is None:
        path = SERIF if serif else (SANS if _has_var else SANS_ALT)
        f = ImageFont.truetype(path, int(size))
        if _has_var and not serif:
            try:
                f.set_variation_by_axes([int(weight)])
            except Exception:
                pass
        _fc[key] = f
    return f


def tw(s, size, weight=900, serif=False):
    return F(size, weight, serif).getlength(s)


def fit_size(text, size, maxw, weight=900, serif=False, floor=18):
    s = size
    while s > floor and tw(text, s, weight, serif) > maxw:
        s -= 2
    return s


def bg(glow=(255, 200, 0), gpos=(0.14, 0.05), c1=(14, 11, 6), c2=(26, 19, 10)):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t_ = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t_) for i in range(3)))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gx, gy = gpos[0] * W, gpos[1] * H
    gd.ellipse([gx - 620, gy - 620, gx + 620, gy + 620], fill=glow + (52,))
    gd.ellipse([gx - 260, gy - 260, gx + 260, gy + 260], fill=glow + (40,))
    g = g.filter(ImageFilter.GaussianBlur(150))
    img = Image.alpha_composite(img.convert("RGBA"), g)
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i in range(-H, W + H, 120):
        sd.line([(i, 0), (i + H, H)], fill=(255, 255, 255, 4), width=28)
    img = Image.alpha_composite(img, st)
    n = np.random.default_rng(11).normal(0, 5, (H, W, 1)).repeat(3, axis=2)
    arr = np.clip(np.array(img.convert("RGB"), dtype=np.float32) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def t(d, xy, s, size, fill, weight=900, serif=False, anchor="la", ow=0, oc=None):
    if ow:
        d.text(xy, s, font=F(size, weight, serif), fill=oc or (0, 0, 0), anchor=anchor,
               stroke_width=ow, stroke_fill=oc or (0, 0, 0))
    d.text(xy, s, font=F(size, weight, serif), fill=fill, anchor=anchor)


def chip(d, x, y, s, size=30, col=YELLOW, fg=INK, padx=26, pady=12):
    w = tw(s, size, 800)
    d.rounded_rectangle([x, y, x + w + padx * 2, y + size + pady * 2], (size + pady * 2) // 2, fill=col)
    d.text((x + padx, y + pady - 2), s, font=F(size, 800), fill=fg, anchor="la")
    return w + padx * 2


# ---------------------------------------------------------------- CARD
def card():
    img = bg()
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 40, W - 40, H - 40], 44, outline=(255, 255, 255, 34), width=3)

    chip(d, 84, 78, "톡해부 · 팩폭 카드", 28, (40, 34, 14), YELLOW)
    t(d, (84, 158), "단톡방 입만 산 놈", 42, GREY, 800)

    s1 = 132
    t(d, (80, 210), "입만 산", s1, WHITE, 900, serif=True, ow=6, oc=INK)
    x = 80 + tw("입만 산", s1, 900, serif=True) + 26
    t(d, (x, 210), "3종", s1, YELLOW, 900, serif=True, ow=6, oc=INK)

    t(d, (84, 388), "말은 많은데 실속은 없다", 38, (214, 220, 236), 700)
    d.rounded_rectangle([84, 444, 84 + 150, 452], 4, fill=YELLOW)

    rows = [
        ("①", "내가 할게형", "“이번 주까지 다 정리해 올릴게!”", "사흘 뒤 “아 바빠서…” → “누가 대신 올려줄 수 있음?”", RED),
        ("②", "의견 제조기형", "“이건 이래서 아닌데, 저건 저래서 별론데”", "그래서 결론은? “아 아직 모르겠음ㅋㅋ”", PURPLE),
        ("③", "빈 깡통형", "“그거 내가 제일 잘 알아”", "막상 물어보면 “아 그건 잘 모르겠음ㅋㅋ”", LIME),
    ]
    y = 482
    for num, name, line1, line2, col in rows:
        d.rounded_rectangle([80, y, W - 80, y + 150], 26, fill=(22, 20, 32), outline=col + (120,), width=3)
        d.rounded_rectangle([80, y, 92, y + 150], 6, fill=col)
        d.text((132, y + 75), num, font=F(56, 900), fill=col, anchor="mm")
        t(d, (200, y + 14), name, 46, WHITE, 900)
        f1 = fit_size(line1, 29, 780, 600)
        f2 = fit_size(line2, 28, 780, 500)
        t(d, (200, y + 70), line1, f1, (208, 214, 232), 600)
        t(d, (200, y + 104), line2, f2, (150, 156, 172), 500)
        y += 164

    t(d, (84, 990), "talkhaebu.pages.dev", 36, YELLOW, 900)
    t(d, (W - 84, 998), "※ 등장인물·대화는 전부 가상", 22, DIM, 500, anchor="ra")
    img.convert("RGB").save(OUT)
    print(OUT)


if __name__ == "__main__":
    card()
