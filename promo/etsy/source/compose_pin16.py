#!/usr/bin/env python3
"""Pinterest pin #16 (1000x1500, 2:3) — Korean English Paebaek / Pyebaek Guide.

Art: `images` CLI output (`spring-paebaek-guide-art.png`, no text): ink-wash
peach branch on warm hanji, blank cream folded guide card, red-and-blue wedding
ribbon, white porcelain dish of jujubes and chestnuts, spring blossoms. Every
letter is typeset here with Noto Serif/Sans CJK KR. The four-step bilingual
guide sample on the blank card is warped onto the card face so it reads as
printed. Both spellings `paebaek` and `pyebaek` appear throughout.
"""
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
CARD_INK = (62, 54, 46)

ART = "promo/etsy/source/spring-paebaek-guide-art.png"
OUT = "promo/etsy/pin-16-spring-wedding-paebaek-pyebaek-guide.png"

# gold inner border of the card face in the 1000x1500 frame (read off a 25px grid)
QUAD = [(169, 925), (530, 864), (585, 1123), (221, 1212)]  # TL, TR, BR, BL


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


def check(txt, fnt, tracking, limit=900, label=""):
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    w = text_width(tmp, txt, fnt, tracking)
    print(f"  {w:6.1f}px (limit {limit})  {label}{txt}")
    assert w <= limit, f"overflow: {txt} ({w:.1f}px)"
    return w


def top_wash(img, plateau=330, bottom=490, alpha=200):
    """Cream veil: flat through the text block, then fades out by `bottom`."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(0, bottom):
        if y < plateau:
            a = alpha
        else:
            t = (y - plateau) / max(1, bottom - plateau)
            a = int(alpha * (1 - t) ** 1.25)
        d.line([(0, y), (W, y)], fill=CREAM + (a,))
    img.alpha_composite(layer)


def fade_layer(img, y0, y1, color=CREAM, a0=0, a1=255):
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


def pill(img, box, fill, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    img.alpha_composite(layer)


def card_face_text():
    """Four-step bilingual paebaek (pyebaek) guide sample on the blank card."""
    cw, ch = 780, 600
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    cx = cw / 2

    f_top = font(SANS, 22)
    f_h = font(SERIF, 46)
    f_row = font(SERIF, 26)
    f_foot = font(SANS, 19)

    print("[pin16] card face width checks")
    check("PAEBAEK / PYEBAEK GUIDE", f_top, 3.0, 700, "card  ")
    check("폐백 안내 · Four Steps", f_h, 1.5, 700, "card  ")

    draw_tracked(d, (cx, 46), "PAEBAEK / PYEBAEK GUIDE", f_top, GOLD, tracking=3.0)
    draw_tracked(d, (cx, 100), "폐백 안내 · Four Steps", f_h, CARD_INK, tracking=1.5, stroke=1)
    d.line([(cx - 60, 178), (cx + 60, 178)], fill=GOLD + (210,), width=2)

    rows = [
        "01  절하기 — Bow to both sets of parents",
        "02  대추·밤 나누기 — Share dates & chestnuts",
        "03  덕담 받기 — Receive the elders' blessing",
        "04  첫 포옹 — First hug, both families",
    ]
    y = 214
    for row in rows:
        check(row, f_row, 0.3, 700, "card  ")
        draw_tracked(d, (cx, y), row, f_row, CARD_INK, tracking=0.3)
        y += 62

    d.line([(cx - 60, 486), (cx + 60, 486)], fill=GOLD + (210,), width=2)
    check("Korean + English on one card", f_foot, 0.8, 700, "card  ")
    draw_tracked(d, (cx, 508), "Korean + English on one card", f_foot, MUTED, tracking=0.8)
    return canvas


def warp_card_text(img):
    src = card_face_text()
    sw, sh = src.size
    src_pts = np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]])

    cx = sum(p[0] for p in QUAD) / 4
    cy = sum(p[1] for p in QUAD) / 4
    dst_pts = np.float32([[cx + (x - cx) * 0.84, cy + (y - cy) * 0.84] for x, y in QUAD])

    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped = cv2.warpPerspective(np.array(src), M, (W, H), flags=cv2.INTER_LANCZOS4,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    layer = Image.fromarray(warped).filter(ImageFilter.GaussianBlur(0.35))
    img.alpha_composite(layer)


def main():
    art = Image.open(ART).convert("RGB").resize((W, H), Image.LANCZOS)
    img = art.convert("RGBA")

    warp_card_text(img)
    top_wash(img, plateau=330, bottom=490, alpha=205)
    fade_layer(img, 1165, 1225)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 66)
    f_kr = font(SERIF, 31)
    f_cap = font(SANS, 13)

    print("[pin16] width checks")
    check("Korean English", f_h, 0.5)
    check("Paebaek / Pyebaek Guide", f_h, 0.5)
    check("2027 봄 웨딩 · 폐백 한영 안내 카드 · 3세대 번들", f_kr, 1.8)
    check("PAEBAEK / PYEBAEK · KOREAN + ENGLISH · 3-GENERATION BUNDLE", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 90), "Korean English", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 166), "Paebaek / Pyebaek Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 262), "2027 봄 웨딩 · 폐백 한영 안내 카드 · 3세대 번들", f_kr, INK, tracking=1.8)
    draw_tracked(d, (W / 2, 310), "PAEBAEK / PYEBAEK · KOREAN + ENGLISH · 3-GENERATION BUNDLE",
                 f_cap, MUTED, tracking=1.8)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA NEEDED · PRINTABLE & READY", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA NEEDED · PRINTABLE & READY", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Paebaek / Pyebaek Guide Card + 3-Generation Bundle", f_l1, 0.4, 860, "foot  ")
    check("SPRING WEDDING 2027 · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Paebaek / Pyebaek Guide Card + 3-Generation Bundle", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "SPRING WEDDING 2027 · 5×7 & A4 · PRINTABLE PDF", f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb16.png")
    img.convert("RGB").crop((350, 810, 950, 1260)).save("promo/etsy/source/_cardcrop16.png")


if __name__ == "__main__":
    main()
