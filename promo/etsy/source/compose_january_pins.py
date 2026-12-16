#!/usr/bin/env python3
"""Pinterest 2:3 pins (1000x1500) for SeoulWeddingPaper — January 2027 season.

Art was generated with the `images` command with NO text in it.
Every letter is typeset here with Noto Serif/Sans CJK KR so Korean cannot break.
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np

W, H = 1000, 1500
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

INK = (43, 40, 37)
GOLD = (156, 120, 55)
HAIR = (188, 158, 104)
MUTED = (112, 90, 60)
DEEP_RED = (158, 27, 27)
CREAM_TXT = (250, 243, 228)
CREAM = (247, 240, 227)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_width(draw, txt, fnt, tracking=0):
    if not txt:
        return 0
    return sum(draw.textlength(ch, font=fnt) for ch in txt) + tracking * (len(txt) - 1)


def draw_tracked(draw, xy, txt, fnt, fill, tracking=0, center=True, stroke=0):
    total = text_width(draw, txt, fnt, tracking)
    x, y = xy
    if center:
        x = x - total / 2
    for ch in txt:
        draw.text((x, y), ch, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return total


def fade_layer(img, y0, y1, color, a0, a1):
    """Alpha gradient from y0 (a0) to y1 (a1), then solid a1 to bottom."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(y0, H):
        if y < y1:
            t = (y - y0) / max(1, y1 - y0)
            a = int(a0 + (a1 - a0) * t)
        else:
            a = a1
        d.line([(0, y), (W, y)], fill=color + (a,))
    img.alpha_composite(layer)


def top_wash(img, bottom=420, alpha=70):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(0, bottom):
        a = int(alpha * (1 - y / bottom) ** 1.2)
        d.line([(0, y), (W, y)], fill=CREAM + (a,))
    img.alpha_composite(layer)


def corner_ornament(d, x, y, sx, sy, color, size=30):
    for off in (0, 6):
        d.line([(x + sx * off, y + sy * (size - off)), (x + sx * off, y + sy * off),
                (x + sx * (size - off), y + sy * off)], fill=color, width=2)


def frame(img):
    d = ImageDraw.Draw(img)
    d.rectangle([22, 22, W - 22, H - 22], outline=GOLD + (170,), width=2)
    d.rectangle([34, 34, W - 34, H - 34], outline=HAIR + (130,), width=1)
    corner_ornament(d, 22, 22, 1, 1, GOLD + (200,))
    corner_ornament(d, W - 22, 22, -1, 1, GOLD + (200,))
    corner_ornament(d, 22, H - 22, 1, -1, GOLD + (200,))
    corner_ornament(d, W - 22, H - 22, -1, -1, GOLD + (200,))


def pill(img, box, fill, radius, border=None, border_w=2):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    if border:
        d.rounded_rectangle(box, radius=radius, outline=border, width=border_w)
    img.alpha_composite(layer)


def load_art(path):
    art = Image.open(path).convert("RGB")
    # 1024x1536 is already 2:3 — resize to 1000x1500
    return art.resize((W, H), Image.LANCZOS).convert("RGBA")


def base(art_path):
    img = load_art(art_path)
    top_wash(img, bottom=430, alpha=85)
    # cream footer for badge + URL; keeps all core copy above Pinterest's bottom 100px overlay
    fade_layer(img, 1190, 1300, CREAM, 0, 242)
    return img


def brand_and_divider(img, y_brand=44):
    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, y_brand), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, y_brand + 30), (W / 2 + 60, y_brand + 30)], fill=HAIR + (220,), width=1)


def check(txt, fnt, tracking, limit=900):
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    w = text_width(tmp, txt, fnt, tracking)
    print(f"  {w:6.1f}px  {txt}")
    assert w <= limit, f"overflow: {txt} ({w:.1f}px)"


def build_hwangap():
    img = base("hub-clone/promo/etsy/source/hwangap-card-art.png")
    brand_and_divider(img)
    d = ImageDraw.Draw(img)

    f_h = font(SERIF, 78)
    f_kr = font(SERIF, 40)
    f_sub = font(SANS, 17)

    print("[hwangap] width checks")
    check("Korean 60th &", f_h, 0.5)
    check("70th Birthday", f_h, 0.5)
    check("환갑 · 칠순 한영 감사장", f_kr, 2.0)
    check("HWANGAP · CHILSUN · PRINTABLE", f_sub, 3.2, 880)

    draw_tracked(d, (W / 2, 78), "Korean 60th &", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 162), "70th Birthday", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 268), "환갑 · 칠순 한영 감사장", f_kr, INK, tracking=2.0)
    draw_tracked(d, (W / 2, 328), "HWANGAP · CHILSUN · PRINTABLE", f_sub, MUTED, tracking=3.2)

    # Footer badge + lines (above y=1400)
    pill(img, [80, 1228, W - 80, 1312], DEEP_RED + (255,), radius=42)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 27)
    check("NO CANVA — WE TYPESET YOUR NAMES", f_b, 1.8, 800)
    draw_tracked(d, (W / 2, 1252), "NO CANVA — WE TYPESET YOUR NAMES", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 24)
    f_l2 = font(SANS, 14)
    check("Bilingual Tribute Letter · Table Card · Banner", f_l1, 0.4, 860)
    check("seoulweddingpaper.etsy.com", f_l2, 1.8, 860)
    draw_tracked(d, (W / 2, 1326), "Bilingual Tribute Letter · Table Card · Banner", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1370), "seoulweddingpaper.etsy.com", f_l2, GOLD, tracking=1.8)

    frame(img)
    out = "hub-clone/promo/etsy/pinterest-hwangap-60th-pin.png"
    img.convert("RGB").save(out, optimize=True)
    print("saved", out)


def build_paebaek():
    img = base("hub-clone/promo/etsy/source/paebaek-guide-art.png")
    brand_and_divider(img)
    d = ImageDraw.Draw(img)

    f_h = font(SERIF, 76)
    f_kr = font(SERIF, 40)
    f_sub = font(SANS, 16)

    print("[paebaek] width checks")
    check("Paebaek / Pyebaek", f_h, 0.5)
    check("Ceremony Guide", f_h, 0.5)
    check("전통 폐백 한영 안내 카드", f_kr, 2.0)
    check("KOREAN + ENGLISH · NO CANVA · READY TO PRINT", f_sub, 2.4, 880)

    draw_tracked(d, (W / 2, 76), "Paebaek / Pyebaek", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 160), "Ceremony Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 268), "전통 폐백 한영 안내 카드", f_kr, INK, tracking=2.0)
    draw_tracked(d, (W / 2, 328), "KOREAN + ENGLISH · NO CANVA · READY TO PRINT", f_sub, MUTED, tracking=2.4)

    pill(img, [80, 1228, W - 80, 1312], DEEP_RED + (255,), radius=42)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 27)
    check("NO CANVA — WE TYPESET IT FOR YOU", f_b, 1.8, 800)
    draw_tracked(d, (W / 2, 1252), "NO CANVA — WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 22)
    f_l2 = font(SANS, 14)
    f_l3 = font(SANS, 14)
    check("01 Bow · 02 Dates & Chestnuts · 03 Blessing · 04 Hug", f_l1, 0.4, 860)
    check("전통 폐백 한영 안내 카드 · 3-GENERATION CEREMONY KIT", f_l2, 1.2, 860)
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860)
    draw_tracked(d, (W / 2, 1324), "01 Bow · 02 Dates & Chestnuts · 03 Blessing · 04 Hug", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1358), "전통 폐백 한영 안내 카드 · 3-GENERATION CEREMONY KIT", f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1384), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    out = "hub-clone/promo/etsy/pinterest-paebaek-pyebaek-guide-pin.png"
    img.convert("RGB").save(out, optimize=True)
    print("saved", out)


if __name__ == "__main__":
    build_hwangap()
    build_paebaek()
