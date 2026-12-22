#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v7 — 대표 카드 1장 (1080x1080).

The “OMG I Just Saw This” Ghost — 4-course summary card
사용: python3 make_cards.py   → ../global-v7-justsawthis-card.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import (W as _W, BLACK, INK, LIME, PURPLE, RED, WHITE, YELLOW, CORAL, GREY, DIM,
                    A, F, atw, tw, cap_layer, shadow_add)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(BASE)
S = 1080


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
    st = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    for i in range(-S, S * 2, 130):
        sd.line([(i, 0), (i + S, S)], fill=(255, 255, 255, 4), width=30)
    return Image.alpha_composite(img, st)


def txt(d, xy, s, size, fill, weight=500, anchor="la"):
    d.text(xy, s, font=F(size, weight), fill=fill, anchor=anchor)


def atxt(d, xy, s, size, fill, anchor="la"):
    d.text(xy, s, font=A(size), fill=fill, anchor=anchor)


def fit_txt(d, xy, s, size, fill, weight=800, maxw=960, anchor="la"):
    size = int(size)
    while size > 18 and tw(s, size, weight) > maxw:
        size -= 1
    txt(d, xy, s, size, fill, weight, anchor)
    return size


def main():
    img = bg_card((26, 12, 9), (12, 8, 22), (255, 190, 40), (0.82, 0.16))
    d = ImageDraw.Draw(img)

    # 상단 라벨
    chip = "GROUP CHAT ROAST · 07"
    cw_ = int(tw(chip, 30, 800)) + 56
    d.rounded_rectangle([60, 56, 60 + cw_, 112], 28, fill=YELLOW)
    txt(d, (60 + cw_ / 2, 84), chip, 30, INK, 800, "mm")
    txt(d, (S - 60, 84), "TALKHAEBU", 32, WHITE, 900, "rm")

    # 헤드라인
    fit_txt(d, (60, 142), "READ THU 9:15 PM → “OMG I just saw this!!” → SUN 11:47 AM + ZERO DINNERS.", 31,
            (255, 196, 140), 800, S - 120)
    head = cap_layer(["THE {“OMG I JUST SAW THIS”} GHOST"], 116, maxw=960)
    head = shadow_add(head, 16, 210, 10)
    img.alpha_composite(head, (60 - 46, 196 - 22))
    d = ImageDraw.Draw(img)

    # 4코스 요약
    rows = [
        ("01", "THE SILENT READ", "Thu 9:14 PM: left on read in 60 seconds — then 3 days of silence", YELLOW, False),
        ("02", "THE RESURRECTION", "Sun 11:47 AM: “OMG I just saw this!! my phone didn’t notify me!!”", CORAL, False),
        ("03", "THE EXCUSE", "“Wait, the dinner was Saturday??” — same excuse, word for word, other chat", PURPLE, False),
        ("04", "THE VERDICT", "ZERO urgency · 100% selective notifications", LIME, True),
    ]
    y0 = 452
    row_h = 128
    for i, (num, name, sub, col, hot) in enumerate(rows):
        y = y0 + i * row_h
        if hot:
            d.rounded_rectangle([44, y - 6, S - 44, y + 108], 24, fill=(56, 18, 20, 255),
                                outline=CORAL, width=3)
        elif i:
            d.line([(60, y - 14), (S - 60, y - 14)], fill=(52, 50, 66), width=2)
        d.rounded_rectangle([60, y + 4, 60 + 58, y + 62], 14, fill=col)
        atxt(d, (60 + 29, y + 32), num, 28, INK, "mm")
        txt(d, (136, y), name, 36, WHITE if hot else (240, 242, 250), 900)
        sub_size = 29
        while sub_size > 20 and tw(sub, sub_size, 600) > S - 136 - 60:
            sub_size -= 1
        txt(d, (136, y + 46), sub, sub_size, (206, 210, 226) if hot else (160, 166, 184), 600)

    # 하단
    d.line([(60, 964), (S - 60, 964)], fill=(66, 64, 80), width=2)
    txt(d, (60, 978), "talkhaebu-global.pages.dev", 32, YELLOW, 800)
    txt(d, (S - 60, 986), "$9.90 once per report", 25, (150, 156, 180), 600, "ra")
    bb = d.textbbox((60, 978), "talkhaebu-global.pages.dev", font=F(32, 800), anchor="la")
    txt(d, (60, bb[3] + 10), "all characters and chats are fictional", 19, (110, 116, 132), 500)

    out_path = os.path.join(OUT, "global-v7-justsawthis-card.png")
    img.convert("RGB").save(out_path, optimize=True)
    print("card done ->", out_path)


if __name__ == "__main__":
    main()
