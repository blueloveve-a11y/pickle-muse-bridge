#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 4탄 — 직장 단톡방 빌런 풍자 카드뉴스 2장 (1080x1080).

Pillow + Noto Sans KR(가변) / Noto Serif CJK KR 로 직접 조판.
출력: promo/talkhaebu/kr-workplace-roast-card-1.png, -2.png
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)
OUT1 = os.path.join(AS, "kr-workplace-roast-card-1.png")
OUT2 = os.path.join(AS, "kr-workplace-roast-card-2.png")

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


def fit_size(text, size, maxw, weight=900, serif=False, floor=20):
    s = size
    while s > floor and tw(text, s, weight, serif) > maxw:
        s -= 2
    return s


def bg(glow=(255, 60, 40), gpos=(0.16, 0.06), c1=(10, 9, 16), c2=(20, 15, 32)):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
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
    # 미세 그레인
    n = np.random.default_rng(11).normal(0, 5, (H, W, 1)).repeat(3, axis=2)
    arr = np.clip(np.array(img.convert("RGB"), dtype=np.float32) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def t(d, xy, s, size, fill, weight=900, serif=False, anchor="la", ow=0, oc=None):
    if ow:
        d.text(xy, s, font=F(size, weight, serif), fill=oc or (0, 0, 0), anchor=anchor,
               stroke_width=ow, stroke_fill=oc or (0, 0, 0))
    d.text(xy, s, font=F(size, weight, serif), fill=fill, anchor=anchor)


def marker(d, xy, s, size, weight=900):
    """노란 마커박스 + 검정 글자."""
    w = tw(s, size, weight)
    bb = d.textbbox(xy, s, font=F(size, weight), anchor="la")
    d.rounded_rectangle([bb[0] - int(size * 0.14), bb[1] - int(size * 0.10),
                         bb[0] + w + int(size * 0.14), bb[3] + int(size * 0.10)],
                        radius=int(size * 0.12), fill=YELLOW)
    d.text(xy, s, font=F(size, weight), fill=INK, anchor="la")
    return w + int(size * 0.28)


def stamp(d, cx, cy, word, col, size=64, rot=-6):
    lines = word.split("\n")
    lh = int(size * 1.30)
    wmax = max(tw(l, size) for l in lines)
    pad = int(size * 0.55)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([6, 6, lay.size[0] - 6, lay.size[1] - 6], 22,
                         outline=col + (255,), width=max(4, int(size * 0.07)))
    for i, l in enumerate(lines):
        t(ld, (lay.size[0] / 2 - tw(l, size) / 2, pad / 2 + i * lh), l, size, col,
          ow=max(2, int(size * 0.035)), oc=INK)
    lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    return lay, (int(cx - lay.size[0] / 2), int(cy - lay.size[1] / 2))


def chip(d, x, y, s, size=30, col=YELLOW, fg=INK, padx=26, pady=12):
    w = tw(s, size, 800)
    d.rounded_rectangle([x, y, x + w + padx * 2, y + size + pady * 2], (size + pady * 2) // 2, fill=col)
    d.text((x + padx, y + pady - 2), s, font=F(size, 800), fill=fg, anchor="la")
    return w + padx * 2



# ---------------------------------------------------------------- CARD 1
def card1():
    img = bg(glow=(255, 60, 40), gpos=(0.12, 0.04))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 40, W - 40, H - 40], 44, outline=(255, 255, 255, 34), width=3)

    chip(d, 84, 78, "톡해부 · 팩폭 카드", 28, (34, 30, 46), YELLOW)
    t(d, (84, 158), "직장 단톡방", 44, GREY, 800)

    s1 = 132
    t(d, (80, 212), "빌런", s1, WHITE, 900, serif=True, ow=6, oc=INK)
    x = 80 + tw("빌런", s1, 900, serif=True) + 26
    t(d, (x, 212), "3종", s1, YELLOW, 900, serif=True, ow=6, oc=INK)

    t(d, (84, 392), "한 명은 반드시 있다", 38, (214, 220, 236), 700)
    d.rounded_rectangle([84, 448, 84 + 150, 456], 4, fill=YELLOW)

    rows = [
        ("①", "영혼 가출형", "답장은 0.1초, 내용은 ‘네~’ 한 글자", "시키는 건 다 받아놓고 그 일은 안 함", RED),
        ("②", "금요 폭탄형", "금요일 17:58, 퇴근 2분 전 장문 도착", "“월요일 아침까지 부탁드립니다^^”", PURPLE),
        ("③", "사흘 뒤 타임머신형", "수요일에 읽고 금요일 밤에 답장", "“아 이거 지금 봤네요^^”", LIME),
    ]
    y = 486
    for num, name, line1, line2, col in rows:
        d.rounded_rectangle([80, y, W - 80, y + 150], 26, fill=(22, 20, 32), outline=col + (120,), width=3)
        d.rounded_rectangle([80, y, 92, y + 150], 6, fill=col)
        d.text((132, y + 75), num, font=F(56, 900), fill=col, anchor="mm")
        t(d, (200, y + 14), name, 46, WHITE, 900)
        t(d, (200, y + 70), line1, 29, (208, 214, 232), 600)
        t(d, (200, y + 104), line2, 28, (150, 156, 172), 500)
        y += 164

    t(d, (84, 990), "talkhaebu.pages.dev", 36, YELLOW, 900)
    t(d, (W - 84, 998), "※ 등장인물·대화는 전부 가상", 22, DIM, 500, anchor="ra")
    img.convert("RGB").save(OUT1)
    print(OUT1)


# ---------------------------------------------------------------- CARD 2
def card2():
    img = bg(glow=(255, 200, 0), gpos=(0.5, 0.02), c1=(16, 13, 6), c2=(26, 20, 10))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 40, W - 40, H - 40], 44, outline=(255, 255, 255, 34), width=3)

    chip(d, 84, 78, "톡해부 · 팩폭 카드", 28, (40, 34, 14), YELLOW)
    t(d, (84, 158), "카톡 내보내기 한 번이면", 38, GREY, 800)

    s = 134
    t(d, (80, 212), "진짜 빌런", s, WHITE, 900, serif=True, ow=6, oc=INK)
    t(d, (80, 212 + int(s * 1.20)), "누구인지", s, WHITE, 900, serif=True, ow=6, oc=INK)

    y3 = 210 + int(s * 2.42)
    t(d, (80, y3), "다 나옴", 108, YELLOW, 900, serif=True, ow=6, oc=INK)
    d.rounded_rectangle([84, y3 + 142, 84 + 290, y3 + 150], 4, fill=YELLOW)

    st1, p1 = stamp(d, 232, 762, "영혼 가출형", RED, 48, -7)
    st2, p2 = stamp(d, 528, 790, "금요 폭탄형", PURPLE, 48, 5)
    st3, p3 = stamp(d, 850, 756, "사흘 뒤\n타임머신", LIME, 42, -4)
    for lay, pos in ((st1, p1), (st2, p2), (st3, p3)):
        img.alpha_composite(lay, pos)

    d.rounded_rectangle([84, 884, 84 + 452, 884 + 76], 38, fill=YELLOW)
    t(d, (84 + 226, 884 + 38), "지금 우리 팀도", 36, INK, 900, anchor="mm")
    t(d, (84, 976), "talkhaebu.pages.dev", 32, YELLOW, 900)
    t(d, (W - 84, 982), "※ 등장인물·대화는 전부 가상", 22, DIM, 500, anchor="ra")

    img.convert("RGB").save(OUT2)
    print(OUT2)


if __name__ == "__main__":
    card1()
    card2()
