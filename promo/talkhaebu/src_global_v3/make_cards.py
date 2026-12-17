#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v3 — 영문 카드뉴스 2장 (1080x1080).

card 1: 후킹 표지 — WORK CHAT HAS 3 TYPES + 3종 한 줄 정의
card 2: 5:58 PM Friday Novelist 슬랙 목업 + 판정 도장
사용: python3 make_cards.py   → ../global-work-roast-card-1.png / -2.png
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from render import (W, BLACK, INK, LIME, PURPLE, RED, WHITE, YELLOW, F, FI, cap_layer,
                    shadow_add, stamp_layer, tw, twi, _bg, ease_out)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(BASE)
S = 1080
AS = os.path.dirname(BASE)


# ------------------------------------------------------------------ helpers
def bg_card(c1, c2, glow, gpos):
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / (S - 1)
        d.line([(0, y), (S, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gx, gy = gpos[0] * S, gpos[1] * S
    gd.ellipse([gx - 620, gy - 620, gx + 620, gy + 620], fill=glow + (58,))
    gd.ellipse([gx - 260, gy - 260, gx + 260, gy + 260], fill=glow + (46,))
    g = g.filter(ImageFilter.GaussianBlur(150))
    img = Image.alpha_composite(img.convert("RGBA"), g)
    # 대각선 텍스처
    st = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i in range(-S, S * 2, 130):
        sd.line([(i, 0), (i + S, S)], fill=(255, 255, 255, 4), width=30)
    return Image.alpha_composite(img, st)


def fit_cap(lines, size, maxw):
    lay = cap_layer(lines, size, maxw)
    return lay


def txt(d, xy, s, size, fill, weight=500, anchor="la"):
    d.text(xy, s, font=FI(size, weight), fill=fill, anchor=anchor)


# ------------------------------------------------------------------ card 1
def card1():
    img = bg_card((30, 7, 10), (10, 7, 18), (255, 62, 46), (0.18, 0.16))
    d = ImageDraw.Draw(img)

    # 상단 라벨
    chip = "GROUP CHAT ROAST · 01"
    cw_ = int(twi(chip, 30, 700)) + 56
    d.rounded_rectangle([72, 74, 72 + cw_, 130], 28, fill=(255, 229, 0, 255))
    txt(d, (72 + cw_ / 2, 102), chip, 30, INK, 700, "mm")
    txt(d, (S - 72, 102), "TALKHAEBU", 32, (255, 255, 255), 800, "rm")

    # 헤드라인
    head = cap_layer(["YOUR WORK CHAT", "HAS {3 TYPES}"], 118, maxw=930)
    head = shadow_add(head, 16, 210, 10)
    img.alpha_composite(head, (int(72 - 26), 190))

    # 3종 리스트
    types = [
        ("01", "THE “SOUNDS GOOD” GHOST", "replies in 0.4 seconds · delivers never", RED),
        ("02", "THE 5:58 PM FRIDAY NOVELIST", "silent all week · novel at 5:58 pm friday", PURPLE),
        ("03", "THE “JUST SAW THIS” TRAVELER", "seen tuesday · replied thursday", LIME),
    ]
    y0 = 560
    row_h = 132
    for i, (num, name, sub, col) in enumerate(types):
        y = y0 + i * row_h
        if i:
            d.line([(72, y - 18), (S - 72, y - 18)], fill=(48, 46, 58), width=2)
        d.rounded_rectangle([72, y, 72 + 62, y + 62], 16, fill=col)
        txt(d, (72 + 31, y + 32), num, 28, INK, 800, "mm")
        # 이름은 폭에 맞춰 축소
        nm_size = 42
        while nm_size > 26 and twi(name, nm_size, 800) > 810:
            nm_size -= 1
        txt(d, (158, y + 2), name, nm_size, (245, 246, 250), 800)
        txt(d, (158, y + 56), sub, 27, (160, 166, 182), 500)

    # 하단
    d.line([(72, 958), (S - 72, 958)], fill=(60, 58, 72), width=2)
    txt(d, (72, 968), "talkhaebu-global.pages.dev", 32, YELLOW, 700)
    txt(d, (S - 72, 976), "$9.90 once per report", 25, (150, 156, 180), 600, "ra")
    bb = d.textbbox((72, 968), "talkhaebu-global.pages.dev", font=FI(32, 700), anchor="la")
    txt(d, (72, bb[3] + 14), "all characters fictional", 19, (110, 116, 132), 500)
    img.convert("RGB").save(os.path.join(OUT, "global-work-roast-card-1.png"), optimize=True)
    print("card1 done")


# ------------------------------------------------------------------ card 2
def card2():
    img = bg_card((8, 8, 16), (22, 14, 40), (150, 90, 255), (0.5, 0.2))
    d = ImageDraw.Draw(img)

    txt(d, (72, 74), "EXHIBIT A · 5:58 PM", 30, (170, 176, 196), 700)

    # 슬랙 카드
    cx0, cy0, cx1, cy1 = 72, 172, S - 72, 772
    d.rounded_rectangle([cx0, cy0 + 14, cx1, cy1 + 14], 40, fill=(0, 0, 0, 120))
    d.rounded_rectangle([cx0, cy0, cx1, cy1], 40, fill=(25, 25, 32, 255), outline=(58, 58, 72, 255), width=3)
    # 채널 헤더
    d.rounded_rectangle([cx0 + 40, cy0 + 38, cx0 + 100, cy0 + 98], 18, fill=(45, 45, 58, 255))
    txt(d, (cx0 + 70, cy0 + 68), "#", 42, (200, 206, 220), 700, "mm")
    txt(d, (cx0 + 120, cy0 + 42), "product-team", 38, (240, 242, 248), 700)
    txt(d, (cx0 + 120, cy0 + 96), "12 members · 3 online", 24, (140, 146, 162), 500)
    d.line([(cx0, cy0 + 140), (cx1, cy0 + 140)], fill=(48, 48, 60), width=2)

    # 메시지
    ax, ay = cx0 + 44, cy0 + 190
    d.ellipse([ax, ay, ax + 64, ay + 64], fill=PURPLE)
    txt(d, (ax + 32, ay + 33), "P", 30, INK, 800, "mm")
    txt(d, (ax + 84, ay - 4), "Priya", 34, (245, 246, 250), 800)
    txt(d, (ax + 84 + twi("Priya", 34, 800) + 14, ay + 4), "FRI 5:58 PM", 24, (148, 154, 170), 500)
    body = ("ok sorry for the delay!! quick context: the deck needs a rewrite, "
            "the numbers moved, and legal has thoughts. can we push it to Monday? "
            "happy to walk through it then!")
    bx, by = ax + 84, ay + 62
    lines = R.wrap(body, 36, 660)
    for i, l in enumerate(lines):
        txt(d, (bx, by + i * 50), l, 36, (214, 218, 228), 450)

    # 카드 하단 상태줄
    pill = "sent 5:58 pm · weekend starts in 2 minutes"
    pw_ = int(twi(pill, 25, 600)) + 76
    py_ = cy1 - 96
    d.rounded_rectangle([cx0 + 44, py_, cx0 + 44 + pw_, py_ + 58], 29, fill=(38, 30, 46, 255),
                        outline=(90, 70, 120, 255), width=2)
    d.ellipse([cx0 + 68, py_ + 24, cx0 + 78, py_ + 34], fill=YELLOW)
    txt(d, (cx0 + 92, py_ + 29), pill, 25, (206, 196, 226), 600, "lm")

    # 도장 — 카드 우상단 모서리에 걸치게(본문 가리지 않음)
    st = stamp_layer("THE 5:58 PM\nFRIDAY NOVELIST", 56, YELLOW, -8)
    st = shadow_add(st, 20, 190, 10)
    img.alpha_composite(st, (int(cx1 - st.size[0] + 66), int(cy0 - 46)))

    # 하단
    d.line([(72, 872), (S - 72, 872)], fill=(60, 58, 72), width=2)
    txt(d, (72, 892), "silent all week. a novel at 5:58.", 38, WHITE, 800)
    txt(d, (72, 958), "talkhaebu-global.pages.dev", 32, YELLOW, 700)
    txt(d, (S - 72, 966), "$9.90 once per report", 25, (150, 156, 180), 600, "ra")
    bb = d.textbbox((72, 958), "talkhaebu-global.pages.dev", font=FI(32, 700), anchor="la")
    txt(d, (72, bb[3] + 14), "fictional characters · fictional channel", 19, (110, 116, 132), 500)

    img.convert("RGB").save(os.path.join(OUT, "global-work-roast-card-2.png"), optimize=True)
    print("card2 done")


if __name__ == "__main__":
    card1()
    card2()
