#!/usr/bin/env python3
"""Pinterest pin #21 (1000x1500, 2:3) — Hwangap & Chilsoon Birthday Table & Toast.

Art: `images` CLI output (`hwangap-birthday-table-art.png`, no text) — pastel
editorial still life on warm hanji: a low dark walnut Korean birthday table with
a bowl of seaweed soup, rice cakes, jeon pancakes, fruit, a teapot, peonies, an
ochre silk bojagi and a blank ivory tent card. Upper half is blank hanji for the
title + guide panel.

Every letter is typeset here with Noto Serif/Sans CJK KR. The guide-panel icons
are drawn with Pillow at 4x and downsampled.
Never writes `dol` alone, never mentions a price or a sale.
"""
import math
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
PANEL = (250, 244, 232)

ART = "promo/etsy/source/hwangap-birthday-table-art.png"
OUT = "promo/etsy/pin-21-hwangap-chilsoon-table-toast.png"

ART_W = 864
SCALE = W / ART_W          # 1.1574
ART_H = 1152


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


def fit_art(art_path):
    """Scale art to pin width; the 167px strip above is filled with mirrored blank hanji."""
    art = Image.open(art_path).convert("RGB")
    aw, ah = art.size
    print("art size", aw, ah)
    sw = W
    sh = round(ah * sw / aw)          # 1333
    scaled = art.resize((sw, sh), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), CREAM)
    canvas.paste(scaled, (0, H - sh))
    strip = scaled.crop((0, 0, W, H - sh)).transpose(Image.FLIP_TOP_BOTTOM)
    canvas.paste(strip, (0, 0))
    return canvas


def veil_top(img, plateau=300, bottom=470, alpha=212):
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


# ---------------------------------------------------------------- vector icons
def icon_tile(kind, r):
    """RGBA tile with a cream disc and a hand-drawn style icon (drawn at 4x)."""
    ss = 4
    size = 2 * r + 12
    S = size * ss
    c = S / 2
    R = r * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([c - R + 2 * ss, c - R + 5 * ss, c + R + 2 * ss, c + R + 5 * ss],
              fill=(120, 96, 60, 26))
    d.ellipse([c - R, c - R, c + R, c + R], fill=(253, 249, 241, 255),
              outline=(198, 168, 116, 255), width=int(2.0 * ss))

    lw = max(2, int(2.2 * ss))
    line = (92, 74, 54, 255)

    if kind == "soup":
        # white bowl of seaweed soup with steam
        # steam
        for sx in (-0.20, 0.06):
            pts = []
            for k in range(15):
                t = k / 14
                yy = c - 0.16 * R - t * 0.46 * R
                xx = c + sx * R + math.sin(t * math.pi * 2.2) * 0.05 * R
                pts.append((xx, yy))
            d.line(pts, fill=(168, 142, 104, 220), width=max(1, int(1.6 * ss)))
        # bowl body (lower half ellipse)
        d.pieslice([c - 0.50 * R, c - 0.22 * R, c + 0.50 * R, c + 0.56 * R],
                   0, 180, fill=(252, 249, 242, 255), outline=line, width=lw)
        # rim
        d.ellipse([c - 0.50 * R, c - 0.33 * R, c + 0.50 * R, c - 0.11 * R],
                  fill=(255, 253, 247, 255), outline=line, width=lw)
        # soup surface
        d.ellipse([c - 0.41 * R, c - 0.28 * R, c + 0.41 * R, c - 0.16 * R],
                  fill=(124, 142, 78, 255))
        for dx, dy in ((-0.20, -0.225), (0.02, -0.20), (0.20, -0.235)):
            d.ellipse([c + dx * R - 0.06 * R, c + dy * R - 0.035 * R,
                       c + dx * R + 0.06 * R, c + dy * R + 0.035 * R],
                      fill=(74, 96, 46, 255))

    elif kind == "ricecake":
        # stacked white and pink rice cakes
        tiles = [
            (-0.30, 0.16, (252, 246, 236, 255)),
            (0.00, 0.16, (247, 222, 216, 255)),
            (0.30, 0.16, (252, 246, 236, 255)),
            (-0.15, -0.10, (247, 222, 216, 255)),
            (0.15, -0.10, (252, 246, 236, 255)),
            (0.00, -0.36, (252, 246, 236, 255)),
        ]
        tw, th = 0.30 * R, 0.24 * R
        for tx, ty, fill in tiles:
            d.rounded_rectangle([c + tx * R - tw / 2, c + ty * R - th / 2,
                                 c + tx * R + tw / 2, c + ty * R + th / 2],
                                radius=0.07 * R, fill=fill,
                                outline=(152, 122, 88, 255), width=int(1.5 * ss))

    elif kind == "fruit":
        # apple, pear and tangerine
        d.ellipse([c - 0.52 * R, c - 0.10 * R, c - 0.04 * R, c + 0.42 * R],
                  fill=(212, 96, 76, 255), outline=(140, 56, 44, 255), width=int(1.5 * ss))
        d.ellipse([c + 0.02 * R, c - 0.20 * R, c + 0.50 * R, c + 0.34 * R],
                  fill=(242, 206, 104, 255), outline=(160, 122, 52, 255), width=int(1.5 * ss))
        d.ellipse([c - 0.16 * R, c + 0.06 * R, c + 0.30 * R, c + 0.48 * R],
                  fill=(240, 150, 66, 255), outline=(158, 88, 36, 255), width=int(1.5 * ss))
        # stems and leaf
        d.line([(c - 0.28 * R, c - 0.08 * R), (c - 0.27 * R, c - 0.30 * R)],
               fill=(92, 74, 54, 255), width=int(1.8 * ss))
        d.ellipse([c - 0.24 * R, c - 0.38 * R, c - 0.02 * R, c - 0.24 * R],
                  fill=(112, 140, 78, 255))
        d.line([(c + 0.26 * R, c - 0.18 * R), (c + 0.27 * R, c - 0.36 * R)],
               fill=(92, 74, 54, 255), width=int(1.8 * ss))

    elif kind == "jeon":
        # plate of golden jeon pancakes
        d.ellipse([c - 0.56 * R, c + 0.02 * R, c + 0.56 * R, c + 0.46 * R],
                  fill=(252, 249, 242, 255), outline=line, width=lw)
        d.ellipse([c - 0.48 * R, c + 0.08 * R, c + 0.48 * R, c + 0.40 * R],
                  outline=(200, 182, 150, 255), width=int(1.2 * ss))
        for dx, dy in ((-0.20, 0.02), (0.18, 0.06), (0.0, -0.14)):
            d.ellipse([c + dx * R - 0.22 * R, c + dy * R - 0.15 * R,
                       c + dx * R + 0.22 * R, c + dy * R + 0.15 * R],
                      fill=(230, 176, 84, 255), outline=(158, 116, 46, 255),
                      width=int(1.4 * ss))
            # scallion / chili flecks
            d.ellipse([c + dx * R - 0.09 * R, c + dy * R - 0.05 * R,
                       c + dx * R - 0.02 * R, c + dy * R + 0.01 * R],
                      fill=(102, 132, 66, 255))
            d.ellipse([c + dx * R + 0.03 * R, c + dy * R + 0.00 * R,
                       c + dx * R + 0.10 * R, c + dy * R + 0.05 * R],
                      fill=(188, 62, 44, 255))

    return im.resize((size, size), Image.LANCZOS)


def paste_icon(dst, kind, cx, cy, r):
    tile = icon_tile(kind, r)
    dst.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel (semi-opaque cream card)
    px0, py0, px1, py1 = 62, 338, W - 62, 738
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([px0, py0, px1, py1], radius=26, fill=PANEL + (240,),
                         outline=GOLD + (200,), width=2)
    ld.rounded_rectangle([px0 + 9, py0 + 9, px1 - 9, py1 - 9], radius=19,
                         outline=HAIR + (150,), width=1)
    img.alpha_composite(layer)

    d = ImageDraw.Draw(img)

    # header band
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 64)
    f_kr = font(SERIF, 29)
    f_cap = font(SANS, 13)

    print("[pin21] header width checks")
    check("Hwangap & Chilsoon", f_h, 0.5)
    check("Birthday Table & Toast", f_h, 0.5)
    check("환갑 · 칠순 생신상 · 가족 토스트 한영 안내 카드", f_kr, 1.3)
    check("60TH & 70TH BIRTHDAY · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 84), "Hwangap & Chilsoon", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Birthday Table & Toast", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 250), "환갑 · 칠순 생신상 · 가족 토스트 한영 안내 카드", f_kr, INK, tracking=1.3)
    draw_tracked(d, (W / 2, 296), "60TH & 70TH BIRTHDAY · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.8)

    # ---- panel section A: the birthday table
    f_sec = font(SERIF, 21)
    check("생신상 차림 · THE BIRTHDAY TABLE", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 350), "생신상 차림 · THE BIRTHDAY TABLE", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 13)
    f_en = font(SERIF, 21)
    f_kr2 = font(SERIF, 15)
    f_desc = font(SANS, 11.5)

    items = [
        ("soup", "Seaweed Soup", "미역국 · birthday soup", "A bowl of soup for a long, healthy life."),
        ("ricecake", "Rice Cakes", "떡 · white and pink rice cakes", "Stacked high — a wish for many good days."),
        ("fruit", "Fruit", "과일 · apples, pears, tangerines", "A sweet table for a sweet year."),
        ("jeon", "Jeon", "전 · golden savory pancakes", "One more plate — the table is never short."),
    ]
    cols_x = [92, 500]
    rows_y = [380, 450]
    for i, (kind, en, kr, desc) in enumerate(items):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        paste_icon(img, kind, x + 40, y + 34, 32)
        d = ImageDraw.Draw(img)
        check(en, f_en, 0.2, 350, "item  ")
        check(kr, f_kr2, 0.2, 360, "itemkr")
        check(desc, f_desc, 0.2, 360, "itemds")
        draw_tracked(d, (x + 82, y + 2), f"0{i + 1}", f_idx, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x + 108, y - 2), en, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (x + 82, y + 28), kr, f_kr2, MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x + 82, y + 50), desc, f_desc, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 40, 522), (px1 - 40, 522)], fill=HAIR + (200,), width=1)

    # ---- panel section B: family toasts
    check("가족 토스트 · THREE FAMILY TOASTS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 530), "가족 토스트 · THREE FAMILY TOASTS", f_sec, GOLD, tracking=2.0)

    f_num = font(SERIF, 17)
    f_lab = font(SANS, 11.5)
    f_tk = font(SERIF, 18.5)
    f_te = font(SANS, 11.5)

    toasts = [
        ("자녀 대표 · THE HOST", "어머니, 아버지, 키워 주셔서 감사합니다.",
         "Thank you for everything, Mom and Dad."),
        ("손주 · 가족 · FAMILY", "예순 · 일흔, 오래오래 건강하세요.",
         "Stay healthy, and stay with us for many years."),
        ("모두 함께 · EVERYONE", "어머니, 아버지, 위하여!",
         "To Mom and Dad — geonbae!"),
    ]
    row_y = [562, 617, 672]
    for i, (label, kr, en) in enumerate(toasts):
        y = row_y[i]
        check(label, f_lab, 1.2, 700, "toastlab ")
        check(kr, f_tk, 0.2, 700, "toastkr  ")
        check(en, f_te, 0.2, 700, "toastene ")
        draw_tracked(d, (96, y + 1), f"0{i + 1}", f_num, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (126, y + 4), label, f_lab, GOLD, tracking=1.2, center=False)
        draw_tracked(d, (126, y + 20), kr, f_tk, INK, tracking=0.2, center=False)
        draw_tracked(d, (126, y + 43), en, f_te, MUTED, tracking=0.2, center=False)

    # bottom fade + badge + footer
    fade_layer(img, 1150, 1215)
    d = ImageDraw.Draw(img)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA · WE TYPESET IT FOR YOU", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA · WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Hwangap & Chilsoon Birthday Table & Toast Card Set", f_l1, 0.4, 860, "foot  ")
    check("5×7 CARD · TABLE CARDS · TOAST SCRIPT · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Hwangap & Chilsoon Birthday Table & Toast Card Set", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "5×7 CARD · TABLE CARDS · TOAST SCRIPT · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb21.png")
    img.convert("RGB").crop((40, 326, 960, 750)).save("promo/etsy/source/_panelcrop21.png")


if __name__ == "__main__":
    main()
