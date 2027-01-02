#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v27 — 대표 카드 1장 (1080x1080).

THE “THUMBS-UP” MACHINE — 4-course summary card
사용: python3 make_cards.py   → ../global-v27-thumbsup-card.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import (W as _W, BLACK, INK, PINK, CYAN, RED, WHITE, YELLOW, CORAL, GREY, DIM, LIME, AMBER,
                    A, F, atw, tw, cap_layer, shadow_add, emoji_img)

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
    gd.ellipse([gx - 620, gy - 620, gx + 620, gy + 620], fill=glow + (52,))
    gd.ellipse([gx - 260, gy - 260, gx + 260, gy + 260], fill=glow + (42,))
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
    img = bg_card((6, 12, 14), (14, 26, 22), (255, 168, 48), (0.20, 0.16))
    d = ImageDraw.Draw(img)

    # 상단 라벨
    chip = "GROUP CHAT ROAST · 27"
    cw_ = int(tw(chip, 30, 800)) + 56
    d.rounded_rectangle([60, 56, 60 + cw_, 112], 28, fill=YELLOW)
    txt(d, (60 + cw_ / 2, 84), chip, 30, INK, 800, "mm")
    txt(d, (S - 60, 84), "TALKHAEBU", 32, WHITE, 900, "rm")

    # 헤드라인
    fit_txt(d, (60, 138), "13 THUMBS-UPS → 0 WORDS → 4 HOURS 38 MINUTES → 1 REMOVAL", 31,
            (255, 214, 140), 800, S - 120)
    head1 = cap_layer(["THE {“THUMBS-UP”}"], 66, maxw=700)
    head1 = shadow_add(head1, 14, 200, 9)
    img.alpha_composite(head1, (60 - 44, 176 - 20))
    head2 = cap_layer(["MACHINE"], 108, maxw=700)
    head2 = shadow_add(head2, 16, 210, 10)
    img.alpha_composite(head2, (60 - 44, 256 - 20))
    th = emoji_img("👍", 190)
    th = th.rotate(10, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(th, (812, 208))
    d = ImageDraw.Draw(img)

    # 4코스 요약
    rows = [
        ("01", "THE ASK",
         "Fri 7:14 PM: “saturday. my birthday dinner. 7 pm. rosie's. who's in?” → Ivy · Soren · You: in → Tate: thumbs-up #1",
         YELLOW, False),
        ("02", "THE THUMB LOOP",
         "7:15 → 10:41 PM: “tate? in?” · “can you bring the cake?” · “do not thumbs-up this.” · “type 'coming'.” → #2–#11",
         CORAL, False),
        ("03", "THE THUMB LEDGER",
         "13 thumbs-ups · 0 words typed · 4h 38m → 11:52 PM: “Mara removed Tate from the group.” → #13",
         CYAN, False),
        ("04", "THE VERDICT",
         "13 thumbs-ups. 0 words. The last thumb landed on his own removal.",
         CYAN, True),
    ]
    y0 = 452
    row_h = 113
    for i, (num, name, sub, col, hot) in enumerate(rows):
        y = y0 + i * row_h
        if hot:
            d.rounded_rectangle([44, y - 6, S - 44, y + 104], 24, fill=(44, 28, 12, 255),
                                outline=AMBER, width=3)
        elif i:
            d.line([(60, y - 12), (S - 60, y - 12)], fill=(62, 84, 70), width=2)
        d.rounded_rectangle([60, y + 4, 60 + 56, y + 60], 14, fill=col)
        atxt(d, (60 + 28, y + 31), num, 27, INK, "mm")
        txt(d, (134, y - 2), name, 35, WHITE if hot else (238, 244, 236), 900)
        sub_size = 28
        while sub_size > 14 and tw(sub, sub_size, 600) > S - 134 - 60:
            sub_size -= 1
        print("row", num, "sub size", sub_size)
        txt(d, (134, y + 42), sub, sub_size, (214, 228, 210) if hot else (180, 204, 186), 600)

    # 하단
    d.line([(60, 928), (S - 60, 928)], fill=(72, 98, 82), width=2)
    txt(d, (60, 944), "talkhaebu-global.pages.dev", 32, YELLOW, 800)
    txt(d, (S - 60, 952), "$9.90 once per report", 25, (156, 176, 162), 600, "ra")
    bb = d.textbbox((60, 944), "talkhaebu-global.pages.dev", font=F(32, 800), anchor="la")
    txt(d, (60, bb[3] + 10), "all characters and chats are fictional", 19, (118, 136, 126), 500)

    out_path = os.path.join(OUT, "global-v27-thumbsup-card.png")
    img.convert("RGB").save(out_path, optimize=True)
    print("card done ->", out_path, os.path.getsize(out_path))


if __name__ == "__main__":
    main()
