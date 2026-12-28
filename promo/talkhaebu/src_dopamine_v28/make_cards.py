#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 v28 — ‘삭제 후 재전송’ 빌런 단일 결 대표 카드 (1080x1080).

Pillow + Noto Sans CJK KR / Noto Serif CJK KR 직접 조판.
출력: promo/talkhaebu/kr-v28-sakje-card.png
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)
OUT = os.path.join(AS, "kr-v28-sakje-card.png")

SANS = os.path.join(BASE, "fonts/NotoSansKR.ttf")
if not os.path.exists(SANS):
    SANS = os.path.join(AS, "src_dopamine/fonts/NotoSansKR.ttf")
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
SANS_ALT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

W = H = 1080
WHITE = (255, 255, 255)
YELLOW = (255, 229, 0)
CORAL = (255, 92, 72)
LIME = (206, 255, 40)
PURPLE = (170, 136, 255)
GREY = (182, 188, 206)
DIM = (128, 134, 152)
INK = (14, 12, 18)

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


def bg(glow=(255, 150, 90), gpos=(0.14, 0.04), c1=(14, 8, 10), c2=(34, 16, 20)):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t_ = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t_) for i in range(3)))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gx, gy = gpos[0] * W, gpos[1] * H
    gd.ellipse([gx - 640, gy - 640, gx + 640, gy + 640], fill=glow + (54,))
    gd.ellipse([gx - 270, gy - 270, gx + 270, gy + 270], fill=glow + (44,))
    g = g.filter(ImageFilter.GaussianBlur(150))
    img = Image.alpha_composite(img.convert("RGBA"), g)
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i in range(-H, W + H, 130):
        sd.line([(i, 0), (i + H, H)], fill=(255, 255, 255, 4), width=30)
    img = Image.alpha_composite(img, st)
    n = np.random.default_rng(21).normal(0, 5, (H, W, 1)).repeat(3, axis=2)
    arr = np.clip(np.array(img.convert("RGB"), dtype=np.float32) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def t(d, xy, s, size, fill, weight=900, serif=False, anchor="la", ow=0, oc=None):
    if ow:
        d.text(xy, s, font=F(size, weight, serif), fill=oc or (0, 0, 0), anchor=anchor,
               stroke_width=ow, stroke_fill=oc or (0, 0, 0))
    d.text(xy, s, font=F(size, weight, serif), fill=fill, anchor=anchor)


def chip(d, x, y, s, size=28, col=YELLOW, fg=INK, padx=26, pady=12, weight=800):
    w = tw(s, size, weight)
    d.rounded_rectangle([x, y, x + w + padx * 2, y + size + pady * 2], (size + pady * 2) // 2, fill=col)
    d.text((x + padx, y + pady - 2), s, font=F(size, weight), fill=fg, anchor="la")
    return w + padx * 2


def main():
    img = bg(glow=(120, 150, 255), gpos=(0.14, 0.04), c1=(9, 8, 18), c2=(22, 18, 48))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([36, 36, W - 36, H - 36], 44, outline=(255, 255, 255, 30), width=3)

    chip(d, 72, 56, "톡해부 · 단일 결 팩폭 카드", 25, (24, 30, 58), YELLOW)
    t(d, (72, 118), "고등학교 친구 5인방 · 목요일 밤", 34, GREY, 800)

    # 헤드라인
    s1 = 118
    while s1 > 60 and tw("‘삭제 후 재전송’", s1, 900, True) + 20 + tw("빌런", s1, 900, True) > 930:
        s1 -= 2
    x = 70
    t(d, (x, 158), "‘삭제 후 재전송’", s1, WHITE, 900, serif=True, ow=7, oc=INK)
    x += tw("‘삭제 후 재전송’", s1, 900, serif=True) + 20
    t(d, (x, 158), "빌런", s1, YELLOW, 900, serif=True, ow=7, oc=INK)
    sub = "보내자마자 지우고 또 보내는 — 메시지 16개를 전부 지운 ‘삭제 후 재전송’ 빌런"
    t(d, (76, 322), sub, fit_size(sub, 30, 936, 700), (226, 230, 244), 700)
    d.rounded_rectangle([76, 376, 76 + 170, 385], 4, fill=YELLOW)

    rows = [
        ("①", "삭제 시작", LIME,
         "“가요!” 삭제 → “갈게요!” 삭제 → “좋아요!” 삭제 → “못 가요” 삭제",
         "5개 전송 · 4번 삭제 · 남은 말 1개 · 지워진 말 ‘못 가요’ → 가요? 못 가요? 아무도 모른다"),
        ("②", "재전송 지옥", CORAL,
         "“아뇨” → “아니에요” → “갈 수 있어요” → “진짜 가요!!” → “좋습니다”까지 전부 삭제",
         "11개 전송 · 11번 삭제 · 남은 메시지 0개 · ‘못 가요’ 2번 → 일단 오는 걸로 기다린다"),
        ("③", "당일 실종", PURPLE,
         "금요일 6시 50분 넷은 도착 · 윤호는 “가는 중”도 “못 가요”도 삭제",
         "16개 전송 · 16번 삭제 · ‘못 가요’ 3번 · 도착 없음 → 증거는 없는데 확신은 있다"),
    ]
    y = 404
    for num, lab, col, line1, line2 in rows:
        d.rounded_rectangle([72, y, W - 72, y + 132], 26, fill=(20, 18, 34, 240), outline=col + (140,), width=3)
        d.rounded_rectangle([72, y, 86, y + 132], 7, fill=col)
        d.text((124, y + 66), num, font=F(50, 900), fill=col, anchor="mm")
        t(d, (178, y + 12), lab, 27, col, 800)
        f1 = fit_size(line1, 38, 820, 800)
        t(d, (178, y + 46), line1, f1, WHITE, 800)
        f2 = fit_size(line2, 27, 820, 600)
        t(d, (178, y + 92), line2, f2, (196, 202, 220), 600)
        y += 142

    # 판결 배너 (2줄)
    by = 838
    d.rounded_rectangle([72, by, W - 72, by + 152], 24, fill=(52, 42, 12, 245), outline=YELLOW, width=4)
    chip(d, 92, by + 20, "톡까 판결", 27, YELLOW, INK, 20, 8)
    vt1 = "전송 16번 · 삭제 16번 — ‘못 가요’ 3번 · ‘가요’ 계열 6번"
    vt2 = "증상: 남은 메시지 0개 · 윤호 도착 없음 · ‘삭제 후 재전송’ 빌런"
    fv1 = fit_size(vt1, 30, 690, 800)
    fv2 = fit_size(vt2, 30, 690, 800)
    t(d, (92 + 152 + 18, by + 22), vt1, fv1, (255, 248, 214), 800, anchor="la")
    t(d, (92 + 152 + 18, by + 68), vt2, fv2, (255, 248, 214), 800, anchor="la")

    t(d, (76, 1002), "talkhaebu.pages.dev", 30, YELLOW, 900)
    t(d, (W - 76, 1006), "※ 등장인물·대화는 가상 재구성", 21, DIM, 600, anchor="ra")
    img.convert("RGB").save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
