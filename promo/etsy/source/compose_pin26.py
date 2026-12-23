#!/usr/bin/env python3
"""Pinterest pin #26 (1000x1500, 2:3) — Baek-il & Doljanchi Thank-You Favor Tags.

Art: `images` CLI output (`baekil-doljanchi-favor-tags-art.png`, no text) —
pastel watercolor still life on warm hanji: a woven basket of hanji favor gift
bags tied with red silk cords and blank cream tags, a silk bokjumeoni lucky
pouch with a red tassel, a folded saekdong rainbow cloth, a dish of white rice
cake with jujubes, a small rainbow rice cake and loose petals. Upper half is
blank hanji.

Guide panel: two sample tags (Baek-il 100 days / Doljanchi first birthday) and
the three motifs (traditional knot, lucky pouch, rainbow) drawn with Pillow at
4x and downsampled. Every letter is typeset here with Noto Serif/Sans CJK KR.
Writes Baek-il / Doljanchi only; never mentions a price or a sale.
"""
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
PANEL = (250, 244, 232)

ART = "promo/etsy/source/baekil-doljanchi-favor-tags-art.png"
OUT = "promo/etsy/pin-26-baekil-doljanchi-favor-tags.png"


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


def veil_top(img, plateau=300, bottom=450, alpha=214):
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

    lw = max(2, int(2.1 * ss))
    line = (92, 74, 54, 255)
    red = (172, 48, 42, 255)
    deep = (128, 40, 36, 255)
    goldfill = (228, 194, 112, 255)
    goldedge = (128, 98, 44, 255)

    if kind == "knot":
        # top cord
        d.line([c, c - 0.90 * R, c, c - 0.44 * R], fill=red, width=lw)
        # bow loops
        d.ellipse([c - 0.82 * R, c - 0.52 * R, c - 0.04 * R, c + 0.10 * R],
                  outline=red, width=lw)
        d.ellipse([c + 0.04 * R, c - 0.52 * R, c + 0.82 * R, c + 0.10 * R],
                  outline=red, width=lw)
        # diamond knot body
        outer = [(c, c - 0.42 * R), (c + 0.30 * R, c - 0.08 * R),
                 (c, c + 0.26 * R), (c - 0.30 * R, c - 0.08 * R)]
        d.polygon(outer, fill=goldfill, outline=goldedge)
        d.line(outer + [outer[0]], fill=goldedge, width=lw)
        k = 0.58
        inner = [(c + (x - c) * k, c - 0.08 * R + (y - (c - 0.08 * R)) * k) for x, y in outer]
        d.line(inner + [inner[0]], fill=goldedge, width=max(1, lw - ss))
        d.line([inner[0], inner[2]], fill=goldedge, width=max(1, lw - ss))
        d.line([inner[1], inner[3]], fill=goldedge, width=max(1, lw - ss))
        d.ellipse([c - 0.07 * R, c - 0.15 * R, c + 0.07 * R, c - 0.01 * R],
                  fill=red, outline=deep, width=max(1, lw - ss))
        # tassel
        d.line([c, c + 0.26 * R, c, c + 0.40 * R], fill=red, width=lw)
        d.ellipse([c - 0.09 * R, c + 0.36 * R, c + 0.09 * R, c + 0.50 * R],
                  fill=goldfill, outline=goldedge, width=max(1, lw - ss))
        for dx in (-0.18, -0.06, 0.06, 0.18):
            d.line([c + dx * 0.35 * R, c + 0.50 * R, c + dx * R, c + 0.86 * R],
                   fill=red, width=max(1, lw - ss))

    elif kind == "pouch":
        # body
        d.rounded_rectangle([c - 0.52 * R, c - 0.10 * R, c + 0.52 * R, c + 0.78 * R],
                            radius=0.34 * R, fill=(212, 92, 92, 255),
                            outline=deep, width=lw)
        # gold band
        d.line([c - 0.44 * R, c + 0.54 * R, c + 0.44 * R, c + 0.54 * R],
               fill=goldfill, width=lw)
        # neck
        d.rounded_rectangle([c - 0.20 * R, c - 0.30 * R, c + 0.20 * R, c - 0.06 * R],
                            radius=0.07 * R, fill=goldfill, outline=goldedge, width=lw)
        # bow loops
        d.ellipse([c - 0.42 * R, c - 0.60 * R, c - 0.02 * R, c - 0.30 * R],
                  outline=red, width=lw)
        d.ellipse([c + 0.02 * R, c - 0.60 * R, c + 0.42 * R, c - 0.30 * R],
                  outline=red, width=lw)
        # emblem
        d.ellipse([c - 0.14 * R, c + 0.16 * R, c + 0.14 * R, c + 0.44 * R],
                  fill=(250, 240, 210, 255), outline=goldedge, width=max(1, lw - ss))
        d.ellipse([c - 0.05 * R, c + 0.25 * R, c + 0.05 * R, c + 0.35 * R],
                  fill=red)
        # side tassel
        d.line([c + 0.46 * R, c + 0.10 * R, c + 0.62 * R, c + 0.24 * R],
               fill=red, width=lw)
        d.line([c + 0.62 * R, c + 0.24 * R, c + 0.62 * R, c + 0.62 * R],
               fill=red, width=lw)
        for dx in (-0.06, 0.0, 0.06):
            d.line([c + 0.62 * R, c + 0.58 * R, c + (0.62 + dx) * R, c + 0.84 * R],
                   fill=red, width=max(1, lw - ss))

    elif kind == "rainbow":
        base_y = c + 0.30 * R
        cols = [
            (204, 92, 92, 255),
            (232, 150, 72, 255),
            (236, 200, 96, 255),
            (118, 168, 118, 255),
            (96, 138, 188, 255),
            (148, 120, 180, 255),
        ]
        bw = 0.095 * R
        r0 = 0.72 * R
        for i, col in enumerate(cols):
            rad = r0 - i * bw * 0.92
            d.arc([c - rad, base_y - rad, c + rad, base_y + rad], 180, 360,
                  fill=col, width=int(bw))
        # cloud puffs at both feet
        for sx in (-1, 1):
            bx = c + sx * r0
            for (dx, dy, rr) in ((0.0, 0.0, 0.12), (-0.14, 0.06, 0.09), (0.14, 0.06, 0.09)):
                px = bx + sx * dx * R
                py = base_y + dy * R
                d.ellipse([px - rr * R, py - rr * R, px + rr * R, py + rr * R],
                          fill=(253, 249, 241, 255), outline=(198, 168, 116, 255),
                          width=max(1, int(1.6 * ss)))

    return im.resize((size, size), Image.LANCZOS)


def paste_icon(dst, kind, cx, cy, r):
    tile = icon_tile(kind, r)
    dst.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel (semi-opaque cream card) — ends above the art at y≈853
    px0, py0, px1, py1 = 62, 334, W - 62, 772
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
    f_kr = font(SERIF, 27)
    f_cap = font(SANS, 13)

    print("[pin26] header width checks")
    check("Baek-il & Doljanchi", f_h, 0.5)
    check("Thank-You Favor Tags", f_h, 0.5)
    check("백일·돌잔치 답례품 감사 태그 · 한글·영문 이름과 날짜 맞춤 조판", f_kr, 1.0)
    check("BAEK-IL 100 DAYS · KOREAN FIRST BIRTHDAY · CUSTOM NAMES & DATE · KOREAN + ENGLISH",
          f_cap, 1.5, 880)

    draw_tracked(d, (W / 2, 84), "Baek-il & Doljanchi", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Thank-You Favor Tags", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252),
                 "백일·돌잔치 답례품 감사 태그 · 한글·영문 이름과 날짜 맞춤 조판",
                 f_kr, INK, tracking=1.0)
    draw_tracked(d, (W / 2, 298),
                 "BAEK-IL 100 DAYS · KOREAN FIRST BIRTHDAY · CUSTOM NAMES & DATE · KOREAN + ENGLISH",
                 f_cap, MUTED, tracking=1.5)

    # ---- panel section A: two sample tags
    f_sec = font(SERIF, 21)
    check("태그 한 장에 담는 것 · WHAT'S ON EACH TAG", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 346), "태그 한 장에 담는 것 · WHAT'S ON EACH TAG",
                 f_sec, GOLD, tracking=2.0)

    tag_boxes = [(92, 388, 488, 556), (512, 388, 908, 556)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in tag_boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 240),
                             outline=HAIR + (200,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    # punch hole + red string on each tag
    for b in tag_boxes:
        cx = (b[0] + b[2]) / 2
        hy = b[1] + 17
        d.ellipse([cx - 5, hy - 5, cx + 5, hy + 5], fill=PANEL + (255,),
                  outline=goldedge_solid, width=2)
        d.arc([cx - 11, hy - 17, cx + 11, hy + 5], 190, 350, fill=(170, 48, 40, 255), width=3)

    f_tagcap = font(SANS, 11)
    f_tagname = font(SERIF, 27)
    f_tagdate = font(SERIF, 15)
    f_tagmsg = font(SERIF, 17)

    tags = [
        ("BAEK-IL · 100일 · 100 DAYS", "서아 · SEOA", "2027.03.14", "감사합니다 · Thank you"),
        ("DOLJANCHI · 첫돌 · FIRST BIRTHDAY", "도윤 · DOYUN", "2027.05.02", "감사합니다 · Thank you"),
    ]
    for i, (cap, name, date, msg) in enumerate(tags):
        b = tag_boxes[i]
        cx = (b[0] + b[2]) / 2
        check(cap, f_tagcap, 1.4, 360, "tagcap")
        check(name, f_tagname, 0.5, 360, "tagnam")
        check(date, f_tagdate, 1.2, 360, "tagdat")
        check(msg, f_tagmsg, 0.4, 360, "tagmsg")
        draw_tracked(d, (cx, 418), cap, f_tagcap, GOLD, tracking=1.4)
        draw_tracked(d, (cx, 438), name, f_tagname, INK, tracking=0.5)
        draw_tracked(d, (cx, 480), date, f_tagdate, MUTED, tracking=1.2)
        draw_tracked(d, (cx, 506), msg, f_tagmsg, INK, tracking=0.4)

    d.line([(px0 + 40, 570), (px1 - 40, 570)], fill=HAIR + (200,), width=1)

    # ---- panel section B: three motifs
    check("세 가지 모티프 · THREE MOTIFS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 578), "세 가지 모티프 · THREE MOTIFS", f_sec, GOLD, tracking=2.0)

    motifs = [
        ("knot", "전통 매듭 · Traditional Knot"),
        ("pouch", "복주머니 · Lucky Pouch"),
        ("rainbow", "무지개 · Rainbow"),
    ]
    f_motif = font(SERIF, 14)
    col_cx = [210, 500, 790]
    for i, (kind, label) in enumerate(motifs):
        cx = col_cx[i]
        paste_icon(img, kind, cx, 645, 26)
        d = ImageDraw.Draw(img)
        check(label, f_motif, 0.3, 260, "motif ")
        draw_tracked(d, (cx, 688), label, f_motif, INK, tracking=0.3)

    # small diamond dividers between the three motif columns
    for cx in (355, 645):
        pts = [(cx, 638), (cx + 5, 645), (cx, 652), (cx - 5, 645), (cx, 638)]
        d.line(pts, fill=HAIR + (230,), width=2)

    f_note = font(SANS, 12)
    check("Send the name and date — we set them in Korean and English, with your motif.",
          f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 732),
                 "Send the name and date — we set them in Korean and English, with your motif.",
                 f_note, MUTED, tracking=0.4)

    # bottom fade + badge + footer
    fade_layer(img, 1150, 1215)
    d = ImageDraw.Draw(img)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("PRINTABLE · WE SET THE NAMES", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "PRINTABLE · WE SET THE NAMES", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 24)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Baek-il & Doljanchi Thank-You Favor Tags — Korean & English", f_l1, 0.4, 860, "foot  ")
    check("CUSTOM NAME & DATE · KOREAN + ENGLISH · 2×3.5 IN TAGS · PRINTABLE PDF",
          f_l2, 1.3, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1297),
                 "Baek-il & Doljanchi Thank-You Favor Tags — Korean & English",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "CUSTOM NAME & DATE · KOREAN + ENGLISH · 2×3.5 IN TAGS · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.3)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb26.png")
    img.convert("RGB").crop((40, 330, 960, 790)).save("promo/etsy/source/_panelcrop26.png")
    img.convert("RGB").crop((0, 730, 1000, 900)).save("promo/etsy/source/_boundary26.png")


goldedge_solid = (128, 98, 44, 255)

if __name__ == "__main__":
    main()
