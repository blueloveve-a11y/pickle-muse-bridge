#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v26 — 대표 카드 1장 (1080x1080).

The “TYPING…” MIRAGE — 4-course summary card
사용: python3 make_cards.py   → ../global-v26-typing-card.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import (W as _W, BLACK, INK, PINK, CYAN, RED, WHITE, YELLOW, CORAL, GREY, DIM, LIME,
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
    img = bg_card((5, 8, 22), (10, 14, 36), (86, 120, 255), (0.18, 0.16))
    d = ImageDraw.Draw(img)

    # 상단 라벨
    chip = "GROUP CHAT ROAST · 26"
    cw_ = int(tw(chip, 30, 800)) + 56
    d.rounded_rectangle([60, 56, 60 + cw_, 112], 28, fill=YELLOW)
    txt(d, (60 + cw_ / 2, 84), chip, 30, INK, 800, "mm")
    txt(d, (S - 60, 84), "TALKHAEBU", 32, WHITE, 900, "rm")

    # 헤드라인
    fit_txt(d, (60, 138), "11 “TYPING…”S → 13 MINUTES 8 SECONDS → 6 MESSAGES → 0 ANSWERS", 31,
            (150, 224, 255), 800, S - 120)
    head1 = cap_layer(["THE {“TYPING…”}"], 66, maxw=960)
    head1 = shadow_add(head1, 14, 200, 9)
    img.alpha_composite(head1, (60 - 44, 176 - 20))
    head2 = cap_layer(["MIRAGE"], 108, maxw=960)
    head2 = shadow_add(head2, 16, 210, 10)
    img.alpha_composite(head2, (60 - 44, 256 - 20))
    d = ImageDraw.Draw(img)

    # 4코스 요약
    rows = [
        ("01", "THE ASK",
         "Fri 7:02 PM: “saturday brunch. 10 am. our usual spot. who's in?” → Quinn · Faye · You: in → Jules: typing… 0:47",
         YELLOW, False),
        ("02", "THE LOOP",
         "7:09 · 7:26 · 7:44 · 11:47 PM: 1:12 · 2:04→“lol” · 0:58→“wait” · 1:31→“ok” · 1:44 · 0:38 · 0:52→nothing",
         CORAL, False),
        ("03", "THE TYPING LEDGER",
         "11 sessions · 13 minutes 8 seconds · 6 messages · 0 answers → Sat 9:56 AM: “what time is brunch??”",
         CYAN, False),
        ("04", "THE VERDICT",
         "Sat 10:06 AM: “can we do 11?” → “we’re already here.” → 15 hours 4 minutes, still 0 answers",
         CYAN, True),
    ]
    y0 = 442
    row_h = 113
    for i, (num, name, sub, col, hot) in enumerate(rows):
        y = y0 + i * row_h
        if hot:
            d.rounded_rectangle([44, y - 6, S - 44, y + 104], 24, fill=(8, 34, 46, 255),
                                outline=CYAN, width=3)
        elif i:
            d.line([(60, y - 12), (S - 60, y - 12)], fill=(46, 62, 86), width=2)
        d.rounded_rectangle([60, y + 4, 60 + 56, y + 60], 14, fill=col)
        atxt(d, (60 + 28, y + 31), num, 27, INK, "mm")
        txt(d, (134, y - 2), name, 35, WHITE if hot else (236, 242, 252), 900)
        sub_size = 28
        while sub_size > 14 and tw(sub, sub_size, 600) > S - 134 - 60:
            sub_size -= 1
        print("row", num, "sub size", sub_size)
        txt(d, (134, y + 42), sub, sub_size, (200, 236, 250) if hot else (168, 186, 208), 600)

    # 하단
    d.line([(60, 928), (S - 60, 928)], fill=(58, 86, 110), width=2)
    txt(d, (60, 944), "talkhaebu-global.pages.dev", 32, YELLOW, 800)
    txt(d, (S - 60, 952), "$9.90 once per report", 25, (152, 170, 190), 600, "ra")
    bb = d.textbbox((60, 944), "talkhaebu-global.pages.dev", font=F(32, 800), anchor="la")
    txt(d, (60, bb[3] + 10), "all characters and chats are fictional", 19, (116, 132, 152), 500)

    out_path = os.path.join(OUT, "global-v26-typing-card.png")
    img.convert("RGB").save(out_path, optimize=True)
    print("card done ->", out_path, os.path.getsize(out_path))


if __name__ == "__main__":
    main()
