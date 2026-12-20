#!/usr/bin/env python3
"""Pinterest pin #15 (1000x1500, 2:3) — Parents Appreciation Card · Seollal 2027.

Art: `images` CLI output (`seollal-persimmon-2027-art.png`, no text): ink-wash
persimmon branch on warm hanji, blank cream folded card, kraft envelope, red
wax seal and red silk bojagi. Every letter is typeset here with Noto Serif/Sans
CJK KR. The bilingual Seollal appreciation sample on the blank card is warped
onto the card face with a perspective transform so it reads as printed.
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

ART = "promo/etsy/source/seollal-persimmon-2027-art.png"
OUT = "promo/etsy/pin-15-seollal-parents-appreciation-2027.png"

# gold inner border of the card face in the 1000x1500 frame (read off a 25px grid)
QUAD = [(193, 873), (579, 812), (625, 1105), (233, 1174)]  # TL, TR, BR, BL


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


def top_wash(img, plateau=330, bottom=480, alpha=200):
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
    """Bilingual Seollal appreciation sample, drawn on a canvas then warped."""
    cw, ch = 780, 600
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    cx = cw / 2

    f_to = font(SERIF, 30)
    f_big = font(SERIF, 52)
    f_kr = font(SERIF, 27)
    f_en = font(SERIF, 25)
    f_sig = font(SERIF, 23)
    f_sig2 = font(SERIF, 20)

    print("[pin15] card face width checks")
    lines = [
        ("어머니 · 아버지께", f_to, MUTED, 1.0, 58),
        ("새해 복 많이 받으세요", f_big, CARD_INK, 1.2, 132),
        ("2027년 설날, 부모님의 건강과 평안을 빕니다", f_kr, CARD_INK, 0.8, 232),
        ("Wishing you health and peace", f_en, (90, 78, 64), 0.4, 306),
        ("in the new year", f_en, (90, 78, 64), 0.4, 344),
        ("— 감사하는 마음을 담아, 자식 일동", f_sig, MUTED, 0.5, 430),
        ("with love and thanks, from both of us", f_sig2, MUTED, 0.4, 468),
    ]
    for txt, fnt, col, tr, y in lines:
        check(txt, fnt, tr, 700, "card  ")
        draw_tracked(d, (cx, y), txt, fnt, col, tracking=tr)
    d.line([(cx - 56, 102), (cx + 56, 102)], fill=GOLD + (210,), width=2)
    d.line([(cx - 56, 398), (cx + 56, 398)], fill=GOLD + (210,), width=2)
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
    fade_layer(img, 1150, 1215)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 70)
    f_kr = font(SERIF, 31)
    f_cap = font(SANS, 13)

    print("[pin15] width checks")
    check("Parents Appreciation", f_h, 0.5)
    check("Card · Seollal 2027", f_h, 0.5)
    check("2027 설날 · 양가 부모님 한영 감사장 · 덕담 카드", f_kr, 1.8)
    check("SEOLLAL · FEB 7, 2027 · KOREAN + ENGLISH · NO CANVA", f_cap, 2.0, 880)

    draw_tracked(d, (W / 2, 90), "Parents Appreciation", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 170), "Card · Seollal 2027", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 266), "2027 설날 · 양가 부모님 한영 감사장 · 덕담 카드", f_kr, INK, tracking=1.8)
    draw_tracked(d, (W / 2, 316), "SEOLLAL · FEB 7, 2027 · KOREAN + ENGLISH · NO CANVA",
                 f_cap, MUTED, tracking=2.0)

    pill(img, [70, 1210, W - 70, 1274], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 27)
    check("$12 → $9.00 · 25% OFF", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1228), "$12 → $9.00 · 25% OFF", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Bilingual Parents Appreciation Card — Korean + English", f_l1, 0.5, 860, "foot  ")
    check("TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.6, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1290), "Bilingual Parents Appreciation Card — Korean + English", f_l1, INK, tracking=0.5)
    draw_tracked(d, (W / 2, 1326), "TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF", f_l2, MUTED, tracking=1.6)
    draw_tracked(d, (W / 2, 1356), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb15.png")
    img.convert("RGB").crop((400, 770, 950, 1210)).save("promo/etsy/source/_cardcrop15.png")


if __name__ == "__main__":
    main()
