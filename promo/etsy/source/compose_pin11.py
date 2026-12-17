#!/usr/bin/env python3
"""Pinterest pin #11 (1000x1500, 2:3) — new-year thank-you card for both families.

Art: `images` CLI output with no text. Every letter is typeset here with
Noto Serif/Sans CJK KR. The bilingual sample on the card face is warped onto
the photo's card quad with a perspective transform so it reads as printed.
"""
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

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

ART = "promo/etsy/source/newyear-parents-art.png"
OUT = "promo/etsy/pinterest-parents-thankyou-2027-pin.png"

# front card face quad in the 1000x1500 frame (measured with cv2 minAreaRect)
QUAD = [(208, 738), (507, 685), (592, 1164), (292, 1216)]  # TL, TR, BR, BL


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


def check(txt, fnt, tracking, limit=900):
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    w = text_width(tmp, txt, fnt, tracking)
    print(f"  {w:6.1f}px (limit {limit})  {txt}")
    assert w <= limit, f"overflow: {txt} ({w:.1f}px)"
    return w


def top_wash(img, bottom=440, alpha=122):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(0, bottom):
        a = int(alpha * (1 - y / bottom) ** 1.1)
        d.line([(0, y), (W, y)], fill=CREAM + (a,))
    img.alpha_composite(layer)


def fade_layer(img, y0, y1, color, a0, a1):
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


def pill(img, box, fill, radius, border=None, border_w=2):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    if border:
        d.rounded_rectangle(box, radius=radius, outline=border, width=border_w)
    img.alpha_composite(layer)


def text_halo(img, xy, txt, fnt, tracking, color=CREAM, alpha=235, blur=9):
    """Soft cream halo behind light-on-photo text so a branch cannot cut it."""
    from PIL import ImageFilter
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    draw_tracked(d, xy, txt, fnt, color + (alpha,), tracking=tracking)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(layer)


def card_face_text():
    """Bilingual sample letter, drawn on a canvas that is warped onto the card."""
    cw, ch = 640, 1000
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)

    f_head = font(SERIF, 40)
    f_big = font(SERIF, 46)
    f_kr = font(SERIF, 30)
    f_en = font(SERIF, 25)
    f_sig = font(SERIF, 21)

    cx = cw / 2
    lines = [
        ("어머니 · 아버지께", f_head, MUTED, 2.6, 120),
        ("새해 복 많이 받으세요", f_big, CARD_INK, 1.2, 205),
        ("저희를 키워 주시고", f_kr, CARD_INK, 0.8, 330),
        ("서로의 가족이 되어 주셔서", f_kr, CARD_INK, 0.8, 380),
        ("감사합니다.", f_kr, CARD_INK, 0.8, 430),
        ("Thank you for raising us,", f_en, (90, 78, 64), 0.4, 545),
        ("and for welcoming us in.", f_en, (90, 78, 64), 0.4, 590),
        ("— from both of us, with love", f_sig, MUTED, 0.4, 700),
    ]
    for txt, fnt, col, tr, y in lines:
        draw_tracked(d, (cx, y), txt, fnt, col, tracking=tr)
    # small gold rule between Korean and English blocks
    d.line([(cx - 46, 512), (cx + 46, 512)], fill=GOLD + (210,), width=2)
    return canvas


def warp_card_text(img):
    src = card_face_text()
    sw, sh = src.size
    src_pts = np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]])

    # inset the measured quad so the letter stays inside the gold border
    cx = sum(p[0] for p in QUAD) / 4
    cy = sum(p[1] for p in QUAD) / 4
    dst_pts = np.float32([[cx + (x - cx) * 0.86, cy + (y - cy) * 0.86] for x, y in QUAD])
    # pinch a little more from the top/bottom so the first and last lines clear the border
    dst_pts[0][1] += 16
    dst_pts[1][1] += 16
    dst_pts[2][1] -= 16
    dst_pts[3][1] -= 16

    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped = cv2.warpPerspective(np.array(src), M, (W, H), flags=cv2.INTER_LANCZOS4,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    layer = Image.fromarray(warped)
    # keep only the warped glyphs, slightly softened like print on paper
    img.alpha_composite(layer)


def main():
    img = Image.open(ART).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")

    warp_card_text(img)
    top_wash(img, bottom=440, alpha=122)
    # cream footer band: badge + copy + url, all above y=1400
    fade_layer(img, 1196, 1242, CREAM, 0, 255)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 74)
    f_kr = font(SERIF, 36)
    f_sub = font(SANS, 15)

    print("[pin11] width checks")
    check("A New Year Thank-You", f_h, 0.5)
    check("for Both Families", f_h, 0.5)
    check("양가 부모님 신년 감사장 · 축사 카드", f_kr, 2.0)
    check("NEW YEAR · WEDDING & RECEPTION · KOREAN + ENGLISH", f_sub, 2.6, 880)

    draw_tracked(d, (W / 2, 96), "A New Year Thank-You", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 174), "for Both Families", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 274), "양가 부모님 신년 감사장 · 축사 카드", f_kr, INK, tracking=2.0)


    pill(img, [70, 1236, W - 70, 1306], DEEP_RED + (255,), radius=38)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 26)
    check("NO CANVA — CUSTOM TYPESET FOR YOU", f_b, 1.8, 800)
    draw_tracked(d, (W / 2, 1254), "NO CANVA — CUSTOM TYPESET FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 26)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Korean & English on One Card", f_l1, 0.6, 860)
    check("WEDDING & RECEPTION · TWO DESIGNS · 5×7 & A4", f_l2, 1.6, 860)
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860)
    draw_tracked(d, (W / 2, 1322), "Korean & English on One Card", f_l1, INK, tracking=0.6)
    draw_tracked(d, (W / 2, 1358), "WEDDING & RECEPTION · TWO DESIGNS · 5×7 & A4", f_l2, MUTED, tracking=1.6)
    draw_tracked(d, (W / 2, 1382), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    d.line([(22, 1242), (W - 22, 1242)], fill=HAIR + (150,), width=1)
    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    # thumbnail legibility check
    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb11.png")
    img.convert("RGB").crop((160, 640, 640, 1240)).save("promo/etsy/source/_cardcrop.png")


if __name__ == "__main__":
    main()
