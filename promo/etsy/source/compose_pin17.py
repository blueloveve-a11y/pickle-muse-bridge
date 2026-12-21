#!/usr/bin/env python3
"""Pinterest pin #17 (1000x1500, 2:3) — Doljanchi & Doljabi Bilingual Table Guide.

Art: `images` CLI output (`doljanchi-table-art.png`, no text) — pastel editorial
still life of a Korean first-birthday table on warm hanji (baekseolgi, songpyeon,
jujubes & chestnuts, apples & pear, silk bojagi, saekdong cloth). Upper half of
the art is blank hanji for the title + guide panel.

Every letter is typeset here with Noto Serif/Sans CJK KR. The guide panel icons
are drawn with Pillow at 4x and downsampled (no text/logo in the art).
Never writes `dol` alone: only `Doljanchi` and `Doljabi`.
"""
from PIL import Image, ImageDraw, ImageFont
import math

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

ART = "promo/etsy/source/doljanchi-table-art.png"
OUT = "promo/etsy/pin-17-doljanchi-doljabi-table-guide.png"

ART_W = 864
SCALE = W / ART_W          # 1.1574
YOFF = H - round(1152 * SCALE)   # 167 -> art bottom sits at pin bottom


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
    """Scale art to pin width and fill the extra top strip by mirroring blank paper."""
    art = Image.open(art_path).convert("RGB")
    aw, ah = art.size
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


# ---------------------------------------------------------------- vector icons
def _rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def icon_tile(kind, r):
    """RGBA tile (2r+12)^2 with a cream circle and a hand-drawn style icon."""
    ss = 4
    size = 2 * r + 12
    S = size * ss
    c = S / 2
    R = r * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # soft shadow disc
    d.ellipse([c - R + 2 * ss, c - R + 5 * ss, c + R + 2 * ss, c + R + 5 * ss],
              fill=(120, 96, 60, 26))
    d.ellipse([c - R, c - R, c + R, c + R], fill=(253, 249, 241, 255),
              outline=(198, 168, 116, 255), width=int(2.0 * ss))

    lw = max(2, int(2.2 * ss))
    line = (92, 74, 54, 255)

    if kind == "baekseolgi":
        # stack: 2 blocks bottom, 1 block top — snowy white rice cake
        bw, bh = 0.56 * R, 0.27 * R
        fill, outl = (255, 253, 248, 255), (160, 136, 104, 255)
        x0, y0 = c - bw, c - 0.02 * R
        _rr(d, [x0, y0, x0 + bw * 0.96, y0 + bh], 0.05 * R, fill=fill, outline=outl, width=lw)
        _rr(d, [c + 0.04 * R, y0, c + bw, y0 + bh], 0.05 * R, fill=fill, outline=outl, width=lw)
        _rr(d, [c - bw / 2, y0 - bh * 0.95, c + bw / 2, y0 - bh * 0.95 + bh],
            0.05 * R, fill=fill, outline=outl, width=lw)
        # tiny flower stamp on top block
        ty = y0 - bh * 0.95 + bh / 2
        for ang in range(0, 360, 72):
            px = c + 0.075 * R * math.cos(math.radians(ang))
            py = ty + 0.075 * R * math.sin(math.radians(ang))
            d.ellipse([px - 0.028 * R, py - 0.028 * R, px + 0.028 * R, py + 0.028 * R],
                      fill=(214, 186, 140, 255))
        d.ellipse([c - 0.022 * R, ty - 0.022 * R, c + 0.022 * R, ty + 0.022 * R],
                  fill=(176, 140, 92, 255))

    elif kind == "songpyeon":
        # two half-moon rice cakes (pink + green) with pleat line
        def moon(cx, cy, rad, col, outl):
            d.pieslice([cx - rad, cy - rad, cx + rad, cy + rad], 0, 180,
                       fill=col, outline=outl, width=lw)
            d.arc([cx - rad * 0.62, cy - rad * 0.82, cx + rad * 0.62, cy + rad * 0.52],
                  200, 340, fill=outl, width=max(1, lw - ss))
        moon(c - 0.26 * R, c + 0.30 * R, 0.42 * R, (243, 206, 208, 255), (168, 122, 118, 255))
        moon(c + 0.26 * R, c - 0.02 * R, 0.44 * R, (206, 222, 184, 255), (118, 138, 100, 255))
        # small white one
        moon(c - 0.18 * R, c - 0.28 * R, 0.26 * R, (252, 249, 240, 255), (166, 148, 120, 255))

    elif kind == "jujube_chestnut":
        # jujubes (elongated red-brown) and chestnuts (round brown)
        def jujube(cx, cy, rx, ry, ang):
            tile = Image.new("RGBA", (int(rx * 2 + 8), int(ry * 2 + 8)), (0, 0, 0, 0))
            td = ImageDraw.Draw(tile)
            td.ellipse([4, 4, rx * 2 + 4, ry * 2 + 4], fill=(152, 52, 44, 255),
                       outline=(96, 30, 26, 255), width=lw)
            td.arc([rx * 0.7, ry * 0.55, rx * 2.4, ry * 1.5], 150, 250,
                   fill=(206, 116, 100, 255), width=max(1, lw - ss))
            tile = tile.rotate(ang, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))
        jujube(c - 0.22 * R, c + 0.18 * R, 0.17 * R, 0.34 * R, 32)
        jujube(c + 0.16 * R, c + 0.30 * R, 0.16 * R, 0.30 * R, -24)

        def chestnut(cx, cy, rad):
            d.ellipse([cx - rad, cy - rad * 0.92, cx + rad, cy + rad * 0.92],
                      fill=(158, 104, 62, 255), outline=(92, 58, 34, 255), width=lw)
            d.arc([cx - rad * 0.66, cy - rad * 0.68, cx + rad * 0.66, cy + rad * 0.62],
                  200, 300, fill=(214, 168, 120, 255), width=max(1, lw - ss))
            d.arc([cx - rad * 0.72, cy - rad * 0.30, cx + rad * 0.72, cy + rad * 0.90],
                  20, 160, fill=(222, 196, 164, 255), width=max(1, lw - ss))
        chestnut(c + 0.30 * R, c - 0.24 * R, 0.28 * R)
        chestnut(c - 0.30 * R, c - 0.30 * R, 0.24 * R)

    elif kind == "fruit":
        # apple + pear with leaf
        ac = (c - 0.20 * R, c + 0.14 * R)
        d.ellipse([ac[0] - 0.36 * R, ac[1] - 0.34 * R, ac[0] + 0.36 * R, ac[1] + 0.36 * R],
                  fill=(228, 128, 118, 255), outline=(154, 66, 60, 255), width=lw)
        d.arc([ac[0] - 0.26 * R, ac[1] - 0.24 * R, ac[0] + 0.02 * R, ac[1] + 0.10 * R],
              190, 260, fill=(250, 196, 188, 255), width=max(1, lw - ss))
        # pear
        pc = (c + 0.28 * R, c + 0.16 * R)
        d.ellipse([pc[0] - 0.26 * R, pc[1] - 0.16 * R, pc[0] + 0.26 * R, pc[1] + 0.38 * R],
                  fill=(236, 198, 110, 255), outline=(156, 120, 46, 255), width=lw)
        d.ellipse([pc[0] - 0.16 * R, pc[1] - 0.36 * R, pc[0] + 0.16 * R, pc[1] + 0.02 * R],
                  fill=(236, 198, 110, 255), outline=(156, 120, 46, 255), width=lw)
        d.ellipse([pc[0] - 0.18 * R, pc[1] - 0.05 * R, pc[0] + 0.18 * R, pc[1] + 0.25 * R],
                  fill=(236, 198, 110, 255))
        d.line([pc[0], pc[1] - 0.34 * R, pc[0] + 0.04 * R, pc[1] - 0.52 * R],
               fill=(96, 70, 40, 255), width=lw)
        # leaf
        d.polygon([(pc[0] + 0.02 * R, pc[1] - 0.44 * R),
                   (pc[0] + 0.34 * R, pc[1] - 0.60 * R),
                   (pc[0] + 0.20 * R, pc[1] - 0.34 * R)], fill=(136, 162, 108, 255),
                  outline=(84, 108, 66, 255))
        d.line([ac[0], ac[1] - 0.34 * R, ac[0] + 0.05 * R, ac[1] - 0.52 * R],
               fill=(96, 70, 40, 255), width=lw)

    elif kind == "pencil":
        # diagonal pencil
        a = 0.30 * R
        body = (240, 196, 96, 255)
        d.line([c - a, c + a, c + a * 0.62, c - a * 0.62], fill=body, width=int(0.34 * R))
        d.line([c - a, c + a, c + a * 0.62, c - a * 0.62], fill=None)
        # outline two strokes
        d.line([c + a * 0.62, c - a * 0.62, c + a, c - a], fill=(176, 82, 70, 255),
               width=int(0.22 * R))
        d.line([c - a * 1.05, c + a * 1.05, c - a * 0.86, c + a * 0.78],
               fill=(214, 176, 140, 255), width=int(0.14 * R))
        d.line([c - a * 0.86, c + a * 0.78, c - a * 0.55, c + a * 0.50],
               fill=(60, 50, 44, 255), width=int(0.09 * R))

    elif kind == "thread":
        # spool of thread (long life)
        sp = 0.30 * R
        d.rounded_rectangle([c - sp * 1.05, c - sp, c + sp * 1.05, c + sp], radius=sp * 0.22,
                            fill=(214, 108, 100, 255), outline=line, width=lw)
        for k in range(-2, 3):
            y = c + k * sp * 0.34
            d.line([c - sp * 0.98, y + sp * 0.12, c + sp * 0.98, y - sp * 0.12],
                   fill=(246, 206, 200, 255), width=max(1, lw - ss))
        for yy in (-sp * 1.22, sp * 1.22):
            d.rounded_rectangle([c - sp * 0.72, c + yy - sp * 0.16, c + sp * 0.72, c + yy + sp * 0.16],
                                radius=sp * 0.1, fill=(196, 158, 100, 255), outline=line, width=lw)
        d.line([c + sp * 1.05, c + sp * 0.3, c + sp * 1.35, c + sp * 0.85],
               fill=(214, 108, 100, 255), width=lw)

    elif kind == "coins":
        # two Korean coins with square hole
        def coin(cx, cy, rad, col, edge):
            d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col, outline=edge, width=lw)
            q = rad * 0.34
            d.rectangle([cx - q, cy - q, cx + q, cy + q], fill=(253, 249, 241, 255),
                        outline=edge, width=max(1, lw - ss))
        coin(c - 0.20 * R, c + 0.18 * R, 0.40 * R, (226, 190, 106, 255), (128, 98, 44, 255))
        coin(c + 0.24 * R, c - 0.10 * R, 0.38 * R, (240, 210, 130, 255), (128, 98, 44, 255))

    elif kind == "ricebowl":
        # rice bowl with mound and steam
        d.pieslice([c - 0.55 * R, c - 0.10 * R, c + 0.55 * R, c + 0.95 * R], 0, 180,
                   fill=(238, 228, 208, 255), outline=line, width=lw)
        d.rectangle([c - 0.26 * R, c + 0.66 * R, c + 0.26 * R, c + 0.80 * R],
                    fill=(214, 174, 110, 255), outline=line, width=max(1, lw - ss))
        d.chord([c - 0.50 * R, c - 0.34 * R, c + 0.50 * R, c + 0.26 * R], 180, 360,
                fill=(255, 253, 246, 255), outline=line, width=lw)
        for k in (-0.22, 0.0, 0.22):
            d.arc([c + k * R - 0.10 * R, c - 0.80 * R, c + k * R + 0.10 * R, c - 0.30 * R],
                  120, 300, fill=(170, 150, 124, 255), width=max(1, lw - ss))
        d.line([c - 0.55 * R, c + 0.10 * R, c + 0.55 * R, c + 0.10 * R],
               fill=(170, 132, 76, 255), width=max(1, lw - ss))

    return im.resize((size, size), Image.LANCZOS)


def paste_icon(dst, kind, cx, cy, r):
    tile = icon_tile(kind, r)
    dst.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))


def pill(img, box, fill, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    img.alpha_composite(layer)


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=310, bottom=470, alpha=214)

    # guide panel (semi-opaque cream card)
    px0, py0, px1, py1 = 62, 342, W - 62, 792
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

    f_h = font(SERIF, 68)
    f_kr = font(SERIF, 31)
    f_cap = font(SANS, 13)

    print("[pin17] width checks")
    check("Doljanchi &", f_h, 0.5)
    check("Doljabi Guide", f_h, 0.5)
    check("돌잔치 · 돌잡이 한영 안내 카드", f_kr, 1.8)
    check("KOREAN + ENGLISH · PRINTABLE · TABLE GUIDE", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 86), "Doljanchi &", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 162), "Doljabi Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 256), "돌잔치 · 돌잡이 한영 안내 카드", f_kr, INK, tracking=1.8)
    draw_tracked(d, (W / 2, 306), "KOREAN + ENGLISH · PRINTABLE · TABLE GUIDE", f_cap, MUTED,
                 tracking=1.8)

    # ---- panel section A: Doljanchi table
    f_sec = font(SERIF, 22)
    check("돌상 차림 · THE DOLJANCHI TABLE", f_sec, 2.2, 760, "secA ")
    draw_tracked(d, (W / 2, 360), "돌상 차림 · THE DOLJANCHI TABLE", f_sec, GOLD, tracking=2.2)

    f_idx = font(SANS, 14)
    f_en = font(SERIF, 27)
    f_kren = font(SERIF, 18)
    f_mean = font(SANS, 14)

    items = [
        ("baekseolgi", "Baekseolgi", "백설기 · Steamed rice cake", "Purity — a clean beginning"),
        ("songpyeon", "Songpyeon", "송편 · Half-moon rice cake", "Gratitude — a good harvest"),
        ("jujube_chestnut", "Jujubes & Chestnuts", "대추 · 밤 · Jujube & chestnut", "Family — many blessings"),
        ("fruit", "Fruit", "과일 · Apples & pears", "Abundance — a sweet year"),
    ]
    cols_x = [104, 512]
    rows_y = [398, 510]
    for i, (kind, en, kr, mean) in enumerate(items):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        paste_icon(img, kind, x + 50, y + 48, 44)
        d = ImageDraw.Draw(img)
        check(en, f_en, 0.3, 350, "item  ")
        check(kr, f_kren, 0.2, 350, "item  ")
        check(mean, f_mean, 0.2, 350, "item  ")
        draw_tracked(d, (x + 108, y + 2), f"0{i + 1}", f_idx, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x + 140, y + 0), en, f_en, INK, tracking=0.3, center=False)
        draw_tracked(d, (x + 108, y + 36), kr, f_kren, MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x + 108, y + 64), mean, f_mean, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 44, 610), (px1 - 44, 610)], fill=HAIR + (200,), width=1)

    # ---- panel section B: Doljabi table
    check("돌잡이 선물 · THE DOLJABI TABLE", f_sec, 2.2, 760, "secB ")
    draw_tracked(d, (W / 2, 620), "돌잡이 선물 · THE DOLJABI TABLE", f_sec, GOLD, tracking=2.2)

    chips = [
        ("pencil", "연필 · Pencil"),
        ("thread", "실타래 · Thread"),
        ("coins", "동전 · Coins"),
        ("ricebowl", "쌀그릇 · Rice bowl"),
    ]
    f_chip = font(SERIF, 17)
    for i, (kind, label) in enumerate(chips):
        cx = 196 + i * 203
        paste_icon(img, kind, cx, 690, 30)
        d = ImageDraw.Draw(img)
        check(label, f_chip, 0.2, 190, "chip  ")
        draw_tracked(d, (cx, 730), label, f_chip, INK, tracking=0.2)

    f_note = font(SANS, 13)
    check("8 classic picks on one board — each icon labeled in Korean + English",
          f_note, 0.4, 800, "note  ")
    draw_tracked(d, (W / 2, 758),
                 "8 classic picks on one board — each icon labeled in Korean + English",
                 f_note, MUTED, tracking=0.4)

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
    check("Doljanchi & Doljabi Bilingual Guide Card", f_l1, 0.4, 860, "foot  ")
    check("5×7 TABLE CARD · 11×14 DOLJABI BOARD · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Doljanchi & Doljabi Bilingual Guide Card", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "5×7 TABLE CARD · 11×14 DOLJABI BOARD · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb17.png")
    img.convert("RGB").crop((40, 330, 960, 800)).save("promo/etsy/source/_panelcrop17.png")


if __name__ == "__main__":
    main()
