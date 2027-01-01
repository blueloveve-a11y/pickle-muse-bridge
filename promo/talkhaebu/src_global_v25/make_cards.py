#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v25 — 대표 카드 1장 (1080x1080).

The “ONE DRINK” NEVER-LEAVER — 4-course summary card
사용: python3 make_cards.py   → ../global-v25-onedrink-card.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import (W as _W, BLACK, INK, PINK, CYAN, RED, WHITE, YELLOW, CORAL, GREY, DIM,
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
    img = bg_card((24, 8, 22), (12, 8, 24), (255, 72, 168), (0.18, 0.16))
    d = ImageDraw.Draw(img)

    # 상단 라벨
    chip = "GROUP CHAT ROAST · 25"
    cw_ = int(tw(chip, 30, 800)) + 56
    d.rounded_rectangle([60, 56, 60 + cw_, 112], 28, fill=YELLOW)
    txt(d, (60 + cw_ / 2, 84), chip, 30, INK, 800, "mm")
    txt(d, (S - 60, 84), "TALKHAEBU", 32, WHITE, 900, "rm")

    # 헤드라인
    fit_txt(d, (60, 138), "8 “ONE DRINK”S → 6 HOURS 4 MINUTES → 0 EXITS → STILL THERE AT 3:02 AM", 31,
            (255, 176, 216), 800, S - 120)
    head1 = cap_layer(["THE {“ONE DRINK”}"], 66, maxw=960)
    head1 = shadow_add(head1, 14, 200, 9)
    img.alpha_composite(head1, (60 - 44, 176 - 20))
    head2 = cap_layer(["NEVER-LEAVER"], 108, maxw=960)
    head2 = shadow_add(head2, 16, 210, 10)
    img.alpha_composite(head2, (60 - 44, 256 - 20))
    d = ImageDraw.Draw(img)

    # 4코스 요약
    rows = [
        ("01", "THE PROMISE",
         "Fri 4:15 PM: “firepit tonight, 8 pm” → Milo: “ok but ONE drink only. then i'm gone. 7 am shift”",
         YELLOW, False),
        ("02", "THE LOOP",
         "9:34 · 10:11 · 10:52 · 11:47 · 12:38 · 1:26: one more → last one → 10:30 was a lie → final one",
         CORAL, False),
        ("03", "THE NIGHT LEDGER",
         "8 “one drink”s · 6 hours 4 minutes · 0 exits → in 8:58 PM → due out 10:30 PM → still there 3:02 AM",
         CYAN, False),
        ("04", "THE VERDICT",
         "3:02 AM: “so next friday same time??” → 7 AM shift in 3h 58m → 0 times left on time",
         PINK, True),
    ]
    y0 = 442
    row_h = 113
    for i, (num, name, sub, col, hot) in enumerate(rows):
        y = y0 + i * row_h
        if hot:
            d.rounded_rectangle([44, y - 6, S - 44, y + 104], 24, fill=(60, 18, 44, 255),
                                outline=PINK, width=3)
        elif i:
            d.line([(60, y - 12), (S - 60, y - 12)], fill=(70, 50, 72), width=2)
        d.rounded_rectangle([60, y + 4, 60 + 56, y + 60], 14, fill=col)
        atxt(d, (60 + 28, y + 31), num, 27, INK, "mm")
        txt(d, (134, y - 2), name, 35, WHITE if hot else (240, 242, 250), 900)
        sub_size = 28
        while sub_size > 18 and tw(sub, sub_size, 600) > S - 134 - 60:
            sub_size -= 1
        print("row", num, "sub size", sub_size)
        txt(d, (134, y + 42), sub, sub_size, (236, 214, 236) if hot else (178, 162, 192), 600)

    # 하단
    d.line([(60, 928), (S - 60, 928)], fill=(96, 70, 96), width=2)
    txt(d, (60, 944), "talkhaebu-global.pages.dev", 32, YELLOW, 800)
    txt(d, (S - 60, 952), "$9.90 once per report", 25, (168, 152, 180), 600, "ra")
    bb = d.textbbox((60, 944), "talkhaebu-global.pages.dev", font=F(32, 800), anchor="la")
    txt(d, (60, bb[3] + 10), "all characters and chats are fictional", 19, (126, 112, 140), 500)

    out_path = os.path.join(OUT, "global-v25-onedrink-card.png")
    img.convert("RGB").save(out_path, optimize=True)
    print("card done ->", out_path, os.path.getsize(out_path))


if __name__ == "__main__":
    main()
