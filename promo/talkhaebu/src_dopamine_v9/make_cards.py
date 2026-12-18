#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 9탄 — 연말·새해 단톡방 빌런 3종 카드뉴스 2장 (1080x1080).

Pillow + Noto Sans KR(가변) / Noto Serif CJK KR 로 직접 조판.
출력:
  promo/talkhaebu/kr-yearend-roast-card-1.png  (후킹 표지 + 빌런 3종 팩폭 요약)
  promo/talkhaebu/kr-yearend-roast-card-2.png  (송년회 N빵 카톡 대화 패러디 + 한 줄 훅)
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)
OUT1 = os.path.join(AS, "kr-yearend-roast-card-1.png")
OUT2 = os.path.join(AS, "kr-yearend-roast-card-2.png")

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


def stamp(img, word, size, col, rot, cx, cy):
    """비스듬히 찍힌 판정 도장."""
    lines = word.split("\n")
    sw = max(4, int(size * 0.085))
    pad = int(min(64, max(46, size * 0.38)))
    lh = int(size * 1.42)
    wmax = max(tw(l, size) for l in lines) + sw * 2 + int(size * 0.18)
    lay = Image.new("RGBA", (int(wmax + pad * 2), lh * len(lines) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([8, 8, lay.size[0] - 8, lay.size[1] - 8], 30,
                        outline=col + (255,), width=max(6, int(size * 0.055)))
    for i, l in enumerate(lines):
        d.text((lay.size[0] / 2, pad + lh * i + lh / 2 - int(size * 0.10)), l, font=F(size),
               fill=col, anchor="mm", stroke_width=max(3, int(size * 0.045)), stroke_fill=(0, 0, 0, 255))
    lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(cx - lay.size[0] / 2), int(cy - lay.size[1] / 2)))


# ---------------------------------------------------------------- CARD 1
def card1():
    img = bg(glow=(255, 90, 60), gpos=(0.16, 0.04), c1=(16, 8, 10), c2=(28, 14, 14))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 40, W - 40, H - 40], 44, outline=(255, 255, 255, 34), width=3)

    chip(d, 84, 74, "톡해부 · 연말 팩폭 카드", 26, (40, 34, 14), YELLOW)
    t(d, (84, 148), "12월만 되면 나타나는", 42, GREY, 800)

    s1 = 118
    t(d, (80, 200), "단톡방", s1, WHITE, 900, serif=True, ow=6, oc=INK)
    x = 80 + tw("단톡방", s1, 900, serif=True) + 24
    t(d, (x, 200), "빌런 3종", s1, YELLOW, 900, serif=True, ow=6, oc=INK)

    t(d, (84, 362), "이 셋만 없으면 새해 시작 성공ㅋㅋ", 38, (216, 222, 238), 700)
    d.rounded_rectangle([84, 424, 84 + 150, 432], 4, fill=YELLOW)

    rows = [
        ("①", "영구 미룬이형", "12월 30일 “1월엔 진짜 밥 먹자!!”",
         "2월에 또 “새해엔 꼭 보자ㅎㅎ”", RED),
        ("②", "N빵 눈치형", "한우·샴페인 다 시켜놓고",
         "정산엔 “나 아까 먼저 나갔잖아”", PURPLE),
        ("③", "복붙 대량살포형", "2027 새해 복 장문 복사해서 방마다 살포",
         "답장하면 읽씹 · 복은 본인이 혼자", LIME),
    ]
    y = 446
    for num, name, line1, line2, col in rows:
        d.rounded_rectangle([80, y, W - 80, y + 152], 26, fill=(22, 18, 28), outline=col + (120,), width=3)
        d.rounded_rectangle([80, y, 92, y + 152], 6, fill=col)
        d.text((132, y + 76), num, font=F(56, 900), fill=col, anchor="mm")
        nm = fit_size(name, 45, 760, 900)
        t(d, (200, y + 12), name, nm, WHITE, 900)
        f1 = fit_size(line1, 30, 790, 600)
        f2 = fit_size(line2, 29, 800, 500)
        t(d, (200, y + 68), line1, f1, (208, 214, 232), 600)
        t(d, (200, y + 108), line2, f2, (152, 158, 176), 500)
        y += 166

    t(d, (84, 962), "talkhaebu.pages.dev", 34, YELLOW, 900)
    t(d, (W - 84, 970), "※ 등장인물·대화는 전부 가상", 21, DIM, 500, anchor="ra")
    img.convert("RGB").save(OUT1)
    print(OUT1)


# ---------------------------------------------------------------- CARD 2
def bubble(img, x, y, text, side="in", name=None, fs=40, maxw=620):
    px, py = 30, 22
    lines = []
    for raw in text.split("\n"):
        cur = ""
        for ch in raw:
            if tw(cur + ch, fs, 480) > maxw and cur:
                lines.append(cur)
                cur = ch
            else:
                cur += ch
        lines.append(cur)
    lh = int(fs * 1.36)
    tw_max = max(tw(l, fs, 480) for l in lines)
    bw = int(tw_max + px * 2)
    bh = int(lh * len(lines) + py * 2)
    lay = Image.new("RGBA", (bw + 30, bh + 30 + (46 if name else 0)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    oy = 15 + (46 if name else 0)
    ox = 15
    fill, tcol = ((254, 229, 0), (26, 20, 4)) if side == "out" else ((52, 52, 68), (240, 240, 248))
    d.rounded_rectangle([ox - 4, oy - 2, ox + bw + 4, oy + bh + 6], int(fs * 0.46), fill=(0, 0, 0, 110))
    d.rounded_rectangle([ox, oy, ox + bw, oy + bh], int(fs * 0.46), fill=fill)
    if name:
        d.text((ox + 6, 4), name, font=F(int(fs * 0.60), 700), fill=(176, 182, 198), anchor="la")
    for i, l in enumerate(lines):
        d.text((ox + px, oy + py + i * lh + lh / 2), l, font=F(fs, 480), fill=tcol, anchor="lm")
    px_ = x if side == "in" else W - x - lay.size[0]
    img.alpha_composite(lay, (int(px_), int(y)))
    return bh + 30 + (46 if name else 0)


def card2():
    img = bg(glow=(120, 90, 255), gpos=(0.86, 0.08), c1=(9, 8, 16), c2=(20, 16, 30))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 40, W - 40, H - 40], 44, outline=(255, 255, 255, 34), width=3)

    chip(d, 84, 70, "송년회 다음 날", 26, (40, 34, 14), YELLOW)

    # --- 카톡 목업 패널
    PX0, PY0, PX1, PY1 = 84, 152, W - 84, 792
    d.rounded_rectangle([PX0, PY0, PX1, PY1], 34, fill=(12, 12, 17))
    d.rectangle([PX0, PY0, PX1, PY0 + 118], fill=(22, 22, 30))
    d.rectangle([PX0, PY0 + 116, PX1, PY0 + 119], fill=(46, 46, 60))
    d.text((PX0 + 28, PY0 + 57), "‹", font=F(58), fill=(220, 224, 236), anchor="lm")
    d.ellipse([PX0 + 72, PY0 + 30, PX0 + 126, PY0 + 84], fill=(58, 58, 76))
    d.text((PX0 + 99, PY0 + 58), "연", font=F(30), fill=(214, 218, 232), anchor="mm")
    d.text((PX0 + 140, PY0 + 42), "연말 모임방", font=F(36), fill=(238, 240, 248), anchor="lm")
    d.text((PX0 + 140, PY0 + 84), "6명", font=F(25), fill=(140, 146, 162), anchor="lm")
    d.text((PX1 - 30, PY0 + 58), "오후 10:41", font=F(25), fill=(130, 136, 152), anchor="rm")

    # --- 말풍선
    bubble(img, PX0 + 16, 292, "1인 106,000원씩 보내줘!", "out", fs=36, maxw=520)
    bubble(img, PX0 + 16, 452, "아 나 아까 먼저 나갔잖아ㅋㅋ", "in", name="상철", fs=36, maxw=470)

    # --- 판정 도장
    stamp(img, "말로만\nN빵형", 44, PURPLE, -7, W - 258, 610)

    # --- 하단 카피
    t(d, (84, 818), "한우도 샴페인도 다 시켰으면서", 46, (214, 220, 236), 800)
    t(d, (84, 876), "정산엔 “나 먼저 나갔잖아”", 46, (214, 220, 236), 800)
    t(d, (84, 942), "우리 방에도 한 명 있음 · 아마 니네도", 30, (150, 156, 172), 600)

    t(d, (84, 992), "talkhaebu.pages.dev", 32, YELLOW, 900)
    t(d, (W - 84, 1000), "※ 등장인물·대화는 전부 가상", 20, DIM, 500, anchor="ra")
    img.convert("RGB").save(OUT2)
    print(OUT2)


if __name__ == "__main__":
    card1()
    card2()
