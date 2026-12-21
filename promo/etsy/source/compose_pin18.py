#!/usr/bin/env python3
"""Pinterest pin #18 (1000x1500, 2:3) — Hwangap & Chilsoon Tribute Card.

Art: `images` CLI output (`hwangap-chilsoon-card-art.png`, no text) — pastel
editorial still life on warm hanji: folded cream card on a dark wood tray, pink
camellias, pine sprigs, tea cup, round rice cakes, gold-ochre silk bojagi with a
deep red ribbon. The blank card face is typeset with a bilingual tribute sample
warped onto the gold border (perspective), like pin #16.

Every letter is typeset here with Noto Serif/Sans CJK KR.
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

ART = "promo/etsy/source/hwangap-chilsoon-card-art.png"
OUT = "promo/etsy/pin-18-hwangap-chilsoon-card.png"

ART_W = 864
CROP_TOP = 300            # blank hanji cut away so the still life sits higher
SCALE = W / ART_W         # 1.1574
ART_BOTTOM = 1215         # art bottom ends where the cream fade completes
ART_H = 1152

# gold inner border of the blank card in ART pixel coords (measured from a 2x grid)
QUAD_ART = [(203, 624), (478, 588), (493, 795), (233, 851)]  # TL, TR, BR, BL


def art_to_pin(p):
    x, y = p
    return (x * SCALE, (y - CROP_TOP) * SCALE + (ART_BOTTOM - round((ART_H - CROP_TOP) * SCALE)))


QUAD = [art_to_pin(p) for p in QUAD_ART]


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


def build_bg():
    art = Image.open(ART).convert("RGB")
    crop = art.crop((0, CROP_TOP, ART_W, ART_H))
    ch = round(crop.height * SCALE)
    scaled = crop.resize((W, ch), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), CREAM)
    canvas.paste(scaled, (0, ART_BOTTOM - ch))
    # fill the top strip with stretched blank hanji from the art's own top edge
    patch = art.crop((0, 20, ART_W, 110)).resize((W, ART_BOTTOM - ch), Image.LANCZOS)
    canvas.paste(patch, (0, 0))
    return canvas


def veil_top(img, plateau=330, bottom=480, alpha=205):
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
    """Bilingual hwangap / chilsoon family tribute sample on the blank card."""
    cw, ch = 600, 480
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    cx = cw / 2

    f_top = font(SANS, 19)
    f_h = font(SERIF, 46)
    f_to = font(SERIF, 31)
    f_kr = font(SERIF, 25)
    f_en = font(SERIF, 21)
    f_fam = font(SERIF, 23)
    f_fam_en = font(SANS, 16)

    print("[pin18] card face width checks")
    check("HWANGAP · CHILSOON", f_top, 2.6, 540, "card  ")
    check("감사장 · Tribute", f_h, 1.0, 540, "card  ")
    check("어머니 · 아버지께", f_to, 0.8, 540, "card  ")
    check("예순 · 일흔을 축하드립니다", f_kr, 0.4, 540, "card  ")
    check("Thank you for a lifetime of love", f_en, 0.2, 540, "card  ")
    check("자녀 · 손주 일동", f_fam, 0.6, 540, "card  ")
    check("with love, from your children", f_fam_en, 0.3, 540, "card  ")

    draw_tracked(d, (cx, 30), "HWANGAP · CHILSOON", f_top, GOLD, tracking=2.6)
    draw_tracked(d, (cx, 76), "감사장 · Tribute", f_h, CARD_INK, tracking=1.0, stroke=1)
    d.line([(cx - 50, 152), (cx + 50, 152)], fill=GOLD + (210,), width=2)

    draw_tracked(d, (cx, 172), "어머니 · 아버지께", f_to, CARD_INK, tracking=0.8)
    draw_tracked(d, (cx, 232), "예순 · 일흔을 축하드립니다", f_kr, CARD_INK, tracking=0.4)
    draw_tracked(d, (cx, 286), "Thank you for a lifetime of love", f_en, MUTED, tracking=0.2)

    d.line([(cx - 50, 336), (cx + 50, 336)], fill=GOLD + (210,), width=2)
    draw_tracked(d, (cx, 354), "자녀 · 손주 일동", f_fam, CARD_INK, tracking=0.6)
    draw_tracked(d, (cx, 396), "with love, from your children", f_fam_en, MUTED, tracking=0.3)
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
    layer = Image.fromarray(warped).filter(ImageFilter.GaussianBlur(0.3))
    img.alpha_composite(layer)


def main():
    print("QUAD (pin px):", [(round(x, 1), round(y, 1)) for x, y in QUAD])
    img = build_bg().convert("RGBA")

    warp_card_text(img)
    veil_top(img, plateau=330, bottom=480, alpha=205)
    fade_layer(img, 1120, 1215)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 64)
    f_kr = font(SERIF, 31)
    f_cap = font(SANS, 13)

    print("[pin18] width checks")
    check("Hwangap & Chilsoon", f_h, 0.5)
    check("Tribute Card", f_h, 0.5)
    check("환갑 · 칠순 한영 감사장", f_kr, 1.8)
    check("KOREAN + ENGLISH ON ONE CARD", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 90), "Hwangap & Chilsoon", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 164), "Tribute Card", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 262), "환갑 · 칠순 한영 감사장", f_kr, INK, tracking=1.8)
    draw_tracked(d, (W / 2, 310), "KOREAN + ENGLISH ON ONE CARD", f_cap, MUTED, tracking=1.8)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("WE SET THE NAMES — NO EDITING", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "WE SET THE NAMES — NO EDITING", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Hwangap & Chilsoon Family Tribute Card", f_l1, 0.4, 860, "foot  ")
    check("KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Hwangap & Chilsoon Family Tribute Card", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb18.png")
    img.convert("RGB").crop((180, 520, 640, 920)).save("promo/etsy/source/_cardcrop18.png")


if __name__ == "__main__":
    main()
