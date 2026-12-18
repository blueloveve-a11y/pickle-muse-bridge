#!/usr/bin/env python3
"""Pinterest pin #13 (1000x1500, 2:3) — Korean New Year / Seollal Blessings.

Art: `images` CLI output (`seollal-sedae-art.png`, no text). Every letter is
typeset here with Noto Serif/Sans CJK KR. The bilingual Seollal 덕담 sample on
the blank card is warped onto the card face with a perspective transform so it
reads as printed — same trick as pin #11, but the theme is the Seollal bow
(세배) and blessing words (덕담) for both families' elders.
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

ART = "promo/etsy/source/seollal-sedae-art.png"
OUT = "promo/etsy/pinterest-seollal-blessings-pin-13.png"

# The art is 832x1248; we drop the top 158px of bare wall, so the card sits
# 190px higher in the 1000x1500 frame and clears the footer band.
TOP_TRIM_832 = 158
SHIFT = 190

# front card face quad (1000x1500 frame, before the -190 shift) — read off a
# 25px grid overlay of the art; corners are the gold inner border.
QUAD_1500 = [(470, 916), (843, 986), (797, 1325), (420, 1218)]  # TL, TR, BR, BL
QUAD = [(x, y - SHIFT) for x, y in QUAD_1500]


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


def top_wash(img, plateau=300, bottom=480, alpha=205):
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


def pill(img, box, fill, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    img.alpha_composite(layer)


def card_face_text():
    """Bilingual Seollal 덕담 sample, drawn on a canvas then warped onto the card."""
    cw, ch = 760, 640
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    cx = cw / 2

    f_big = font(SERIF, 54)
    f_kr = font(SERIF, 33)
    f_en = font(SERIF, 27)
    f_sig = font(SERIF, 25)

    lines = [
        ("새해 복 많이 받으세요", f_big, CARD_INK, 1.2, 84),
        ("올 한 해 건강과 기쁨이", f_kr, CARD_INK, 0.8, 190),
        ("가득하시길 바랍니다", f_kr, CARD_INK, 0.8, 238),
        ("Wishing you health and joy", f_en, (90, 78, 64), 0.4, 352),
        ("in the new year", f_en, (90, 78, 64), 0.4, 392),
        ("— 새해 첫 세배 올리며", f_sig, MUTED, 0.5, 482),
        ("with a bow, from both of us", font(SERIF, 21), MUTED, 0.4, 522),
    ]
    for txt, fnt, col, tr, y in lines:
        draw_tracked(d, (cx, y), txt, fnt, col, tracking=tr)
    # gold rule between the Korean and English blocks
    d.line([(cx - 54, 314), (cx + 54, 314)], fill=GOLD + (210,), width=2)
    return canvas


def warp_card_text(img, debug=False):
    src = card_face_text()
    sw, sh = src.size
    src_pts = np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]])

    cx = sum(p[0] for p in QUAD) / 4
    cy = sum(p[1] for p in QUAD) / 4
    dst_pts = np.float32([[cx + (x - cx) * 0.88, cy + (y - cy) * 0.88] for x, y in QUAD])
    dst_pts[0][1] += 12
    dst_pts[1][1] += 12
    dst_pts[2][1] -= 12
    dst_pts[3][1] -= 12

    if debug:
        dbg = img.convert("RGB")
        dd = ImageDraw.Draw(dbg)
        pts = [tuple(p) for p in dst_pts] + [tuple(dst_pts[0])]
        dd.line(pts, fill=(255, 0, 0), width=3)
        dbg.save("promo/etsy/source/_pin13_quad_debug.png")

    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped = cv2.warpPerspective(np.array(src), M, (W, H), flags=cv2.INTER_LANCZOS4,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    layer = Image.fromarray(warped)
    # soften the glyph edge a touch so it reads as ink on paper, not a sticker
    layer = layer.filter(ImageFilter.GaussianBlur(0.35))
    img.alpha_composite(layer)


def main():
    art = Image.open(ART).convert("RGB")
    aw, ah = art.size
    art = art.crop((0, TOP_TRIM_832, aw, ah))            # drop top wall
    new_h = round((ah - TOP_TRIM_832) * W / aw)          # keep aspect: 1310
    art = art.resize((W, new_h), Image.LANCZOS)

    base = Image.new("RGB", (W, H), CREAM)
    base.paste(art, (0, 0))
    img = base.convert("RGBA")

    warp_card_text(img, debug=False)
    top_wash(img, plateau=304, bottom=495, alpha=205)
    fade_layer(img, 1100, 1150, CREAM, 0, 255)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 74)
    f_kr = font(SERIF, 36)
    f_cap = font(SANS, 14)

    print("[pin13] width checks")
    check("Korean New Year", f_h, 0.5)
    check("Seollal Blessings", f_h, 0.5)
    check("설날 세배 · 양가 어른 한영 덕담 카드", f_kr, 2.0)
    check("SEBAE BOW · BOTH FAMILIES · KOREAN + ENGLISH", f_cap, 2.2, 880)

    draw_tracked(d, (W / 2, 96), "Korean New Year", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 174), "Seollal Blessings", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 274), "설날 세배 · 양가 어른 한영 덕담 카드", f_kr, INK, tracking=2.0)
    draw_tracked(d, (W / 2, 330), "SEBAE BOW · BOTH FAMILIES · KOREAN + ENGLISH",
                 f_cap, MUTED, tracking=2.2)

    pill(img, [70, 1180, W - 70, 1250], DEEP_RED + (255,), radius=38)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("KOREAN + ENGLISH · NO CANVA · WE TYPESET IT", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1199), "KOREAN + ENGLISH · NO CANVA · WE TYPESET IT",
                 f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 26)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("A Seollal bow card for both families' elders", f_l1, 0.6, 860, "foot  ")
    check("SEBAE BOW · BLESSING WORDS · 5×7 & A4", f_l2, 1.6, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1262), "A Seollal bow card for both families' elders", f_l1, INK, tracking=0.6)
    draw_tracked(d, (W / 2, 1304), "SEBAE BOW · BLESSING WORDS · 5×7 & A4", f_l2, MUTED, tracking=1.6)
    draw_tracked(d, (W / 2, 1344), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    d.line([(22, 1150), (W - 22, 1150)], fill=HAIR + (150,), width=1)
    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb13.png")
    img.convert("RGB").crop((360, 690, 900, 1170)).save("promo/etsy/source/_cardcrop13.png")


if __name__ == "__main__":
    main()
