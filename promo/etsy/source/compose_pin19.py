#!/usr/bin/env python3
"""Pinterest pin #19 (1000x1500, 2:3) — Sebae Etiquette & New Year Envelope Guide.

Art: `images` CLI output (`sebae-envelope-2027-art.png`, no text) — pastel
editorial still life on warm hanji: a blank crimson silk envelope with a gold
border, a blank ivory paper envelope, tangerines, a pine sprig, a white dish of
brass coin charms and a folded crimson bojagi. Upper half of the art is blank
hanji for the title + guide panel.

Every letter is typeset here with Noto Serif/Sans CJK KR. The vertical Korean
greeting on the crimson envelope is drawn glyph by glyph straight onto the
pin (no perspective warp needed: the envelope face is near-vertical).
The guide-panel icons and the two envelope-label samples are drawn with Pillow.
Never writes `dol` alone and never mentions a price.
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
ENV_RED = (142, 32, 34)
CREAM_TXT = (250, 243, 228)
CREAM = (247, 240, 227)
PANEL = (250, 244, 232)
ENV_GOLD_TXT = (240, 221, 184)

ART = "promo/etsy/source/sebae-envelope-2027-art.png"
OUT = "promo/etsy/pin-19-seollal-sebae-envelope-guide.png"

ART_W = 864
SCALE = W / ART_W          # 1.1574
YOFF = H - round(1152 * SCALE)   # 167 -> art bottom sits at pin bottom
AB = 167                   # top of the scaled art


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


def rr_rotated(w, h, radius, deg, fill, outline, width):
    """A rounded rectangle (w x h px) rotated by `deg`, 2x supersampled."""
    ss = 2
    tile = Image.new("RGBA", (int(w * ss) + 8, int(h * ss) + 8), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([4, 4, 4 + w * ss, 4 + h * ss], radius=radius * ss,
                         fill=fill, outline=outline, width=max(1, int(width * ss)))
    tile = tile.rotate(deg, expand=True, resample=Image.BICUBIC)
    return tile.resize((tile.width // ss, tile.height // ss), Image.LANCZOS)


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

    if kind == "hands":
        # two palms pressed together (the sebae bow)
        pw, ph = 0.34 * R, 0.90 * R
        for deg, cx_off in ((-10, -0.16 * R), (10, 0.16 * R)):
            t = rr_rotated(pw, ph, 0.16 * R, deg,
                           (250, 231, 212, 255), (128, 102, 76, 255), 1.6 * ss)
            im.alpha_composite(t, (int(c + cx_off - t.width / 2), int(c - ph / 2 + 0.04 * R)))
        # small gold spark above the fingertips
        for ang in range(0, 360, 90):
            dx = 0.10 * R * math.cos(math.radians(ang))
            dy = 0.10 * R * math.sin(math.radians(ang))
            d.line([c + dx * 0.35, c - 0.55 * R + dy * 0.35, c + dx, c - 0.55 * R + dy],
                   fill=(196, 156, 88, 255), width=max(1, lw - ss))

    elif kind == "speech":
        # blessing bubble with three dots
        bx0, by0, bx1, by1 = c - 0.52 * R, c - 0.42 * R, c + 0.52 * R, c + 0.24 * R
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=0.18 * R,
                            fill=(255, 252, 244, 255), outline=line, width=lw)
        d.polygon([(c - 0.22 * R, by1 - 2), (c - 0.02 * R, by1 - 2), (c - 0.26 * R, by1 + 0.26 * R)],
                  fill=(255, 252, 244, 255), outline=line)
        d.line([(c - 0.22 * R, by1 - 2), (c - 0.27 * R, by1 + 0.22 * R),
                (c - 0.04 * R, by1 - 2)], fill=line, width=max(1, lw - ss))
        for k in (-0.24, 0.0, 0.24):
            d.ellipse([c + k * R - 0.055 * R, c - 0.14 * R - 0.055 * R,
                       c + k * R + 0.055 * R, c - 0.14 * R + 0.055 * R],
                      fill=(186, 146, 78, 255))

    elif kind == "envelope":
        # sealed sebae envelope
        ex0, ey0, ex1, ey1 = c - 0.56 * R, c - 0.36 * R, c + 0.56 * R, c + 0.40 * R
        d.rounded_rectangle([ex0, ey0, ex1, ey1], radius=0.07 * R,
                            fill=(252, 247, 236, 255), outline=line, width=lw)
        d.line([(ex0 + 0.02 * R, ey0 + 0.03 * R), (c, ey0 + 0.40 * R),
                (ex1 - 0.02 * R, ey0 + 0.03 * R)], fill=(176, 140, 86, 255), width=lw)
        d.ellipse([c - 0.12 * R, ey0 + 0.28 * R, c + 0.12 * R, ey0 + 0.52 * R],
                  fill=(158, 27, 27, 255), outline=(110, 20, 20, 255), width=max(1, lw - ss))
        d.arc([c - 0.06 * R, ey0 + 0.34 * R, c + 0.06 * R, ey0 + 0.46 * R],
              200, 340, fill=(224, 150, 140, 255), width=max(1, lw - ss))

    elif kind == "letter_heart":
        # thank-you envelope with a heart seal
        ex0, ey0, ex1, ey1 = c - 0.56 * R, c - 0.30 * R, c + 0.56 * R, c + 0.42 * R
        d.rounded_rectangle([ex0, ey0, ex1, ey1], radius=0.07 * R,
                            fill=(248, 232, 220, 255), outline=line, width=lw)
        d.line([(ex0 + 0.02 * R, ey0 + 0.04 * R), (c, ey0 + 0.34 * R),
                (ex1 - 0.02 * R, ey0 + 0.04 * R)], fill=(176, 140, 86, 255), width=lw)
        # heart
        hx, hy, hs = c, ey0 + 0.44 * R, 0.17 * R
        d.ellipse([hx - hs, hy - hs * 0.55, hx, hy + hs * 0.45], fill=(158, 27, 27, 255))
        d.ellipse([hx, hy - hs * 0.55, hx + hs, hy + hs * 0.45], fill=(158, 27, 27, 255))
        d.polygon([(hx - hs * 0.98, hy + hs * 0.12), (hx + hs * 0.98, hy + hs * 0.12),
                   (hx, hy + hs * 1.05)], fill=(158, 27, 27, 255))

    return im.resize((size, size), Image.LANCZOS)


def paste_icon(dst, kind, cx, cy, r):
    tile = icon_tile(kind, r)
    dst.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))


def draw_envelope_label(dst, box, kind):
    """Vector envelope-label sample with bilingual text."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    layer = Image.new("RGBA", dst.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if kind == "sebae":
        fill = (252, 246, 233, 255)
        edge = GOLD + (255,)
        txt = INK
        sub = MUTED
        flap = (206, 176, 122, 255)
    else:
        fill = ENV_RED + (255,)
        edge = (208, 172, 104, 255)
        txt = CREAM_TXT
        sub = ENV_GOLD_TXT
        flap = (208, 172, 104, 230)
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=fill, outline=edge, width=2)
    d.rounded_rectangle([x0 + 7, y0 + 7, x1 - 7, y1 - 7], radius=4, outline=flap, width=1)
    # shallow flap
    d.line([(x0 + 9, y0 + 9), (cx, y0 + 30)], fill=flap, width=1)
    d.line([(x1 - 9, y0 + 9), (cx, y0 + 30)], fill=flap, width=1)
    dst.alpha_composite(layer)

    d = ImageDraw.Draw(dst)
    if kind == "sebae":
        f1 = font(SERIF, 19)
        f2 = font(SANS, 11)
        check("새해 복 많이 받으세요", f1, 0.5, 350, "envL1 ")
        check("Happy New Year · 2027", f2, 0.8, 350, "envL2 ")
        draw_tracked(d, (cx, y0 + 38), "새해 복 많이 받으세요", f1, txt, tracking=0.5)
        draw_tracked(d, (cx, y0 + 66), "Happy New Year · 2027", f2, sub, tracking=0.8)
    else:
        f1 = font(SERIF, 19)
        f2 = font(SANS, 11)
        check("감사합니다 · Thank you", f1, 0.4, 350, "envR1 ")
        check("for your love and blessings", f2, 0.5, 350, "envR2 ")
        draw_tracked(d, (cx, y0 + 38), "감사합니다 · Thank you", f1, txt, tracking=0.4)
        draw_tracked(d, (cx, y0 + 66), "for your love and blessings", f2, sub, tracking=0.5)


def draw_envelope_vertical_text(img):
    """Vertical Korean greeting on the crimson envelope face (art coords x~348)."""
    glyphs = "새해복많이받으세요"
    ax = 348
    ya, yb = 560, 826           # art-y span of the column
    step = (yb - ya) / len(glyphs)
    size = 30                   # pin px
    f = font(SERIF, size)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, ch in enumerate(glyphs):
        ay = ya + step * (i + 0.5)
        px = ax * SCALE
        py = ay * SCALE + (H - 1152 * SCALE)
        w = text_width(d, ch, f)
        d.text((px - w / 2, py - size * 0.58), ch, font=f, fill=ENV_GOLD_TXT + (242,))
    layer = layer.filter(ImageFilter.GaussianBlur(0.25))
    img.alpha_composite(layer)


def main():
    img = fit_art(ART).convert("RGBA")
    draw_envelope_vertical_text(img)
    veil_top(img, plateau=308, bottom=470, alpha=213)

    # guide panel (semi-opaque cream card)
    px0, py0, px1, py1 = 62, 342, W - 62, 748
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

    f_h = font(SERIF, 66)
    f_kr = font(SERIF, 30)
    f_cap = font(SANS, 13)

    print("[pin19] header width checks")
    check("Sebae Etiquette &", f_h, 0.5)
    check("New Year Envelope", f_h, 0.5)
    check("2027 설날 · 세배 예절 · 세뱃돈 · 감사 봉투 한영 안내 카드", f_kr, 1.4)
    check("SEOLLAL 2027 · FEB 7 · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 86), "Sebae Etiquette &", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 158), "New Year Envelope", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "2027 설날 · 세배 예절 · 세뱃돈 · 감사 봉투 한영 안내 카드",
                 f_kr, INK, tracking=1.4)
    draw_tracked(d, (W / 2, 300), "SEOLLAL 2027 · FEB 7 · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.8)

    # ---- panel section A: four steps of sebae
    f_sec = font(SERIF, 21)
    check("세배 예절 네 단계 · SEBAE IN FOUR STEPS", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 354), "세배 예절 네 단계 · SEBAE IN FOUR STEPS", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 13)
    f_en = font(SERIF, 22)
    f_desc = font(SANS, 12)

    items = [
        ("hands", "Sebae Bow", "세배 · 두 손 모아 큰절",
         "Right hand over left, bow to the elders."),
        ("speech", "New Year Greeting", "덕담 · 새해 복 많이 받으세요",
         "“Happy New Year” — said with a bow."),
        ("envelope", "Sebae Envelope", "세뱃돈 봉투 · new bills, new envelope",
         "Given with both hands, a wish for the year."),
        ("letter_heart", "Thank-You Envelope", "감사 봉투 · a bilingual note inside",
         "For the elders who blessed your new year."),
    ]
    cols_x = [100, 510]
    rows_y = [386, 466]
    for i, (kind, en, kr, desc) in enumerate(items):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        paste_icon(img, kind, x + 46, y + 44, 38)
        d = ImageDraw.Draw(img)
        check(en, f_en, 0.2, 350, "item  ")
        check(kr, f_desc, 0.2, 350, "itemkr")
        check(desc, f_desc, 0.2, 350, "itemds")
        draw_tracked(d, (x + 94, y + 4), f"0{i + 1}", f_idx, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x + 122, y + 0), en, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (x + 94, y + 30), kr, font(SERIF, 15), MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x + 94, y + 54), desc, f_desc, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 40, 546), (px1 - 40, 546)], fill=HAIR + (200,), width=1)

    # ---- panel section B: envelope labels we typeset
    check("봉투 라벨 · ENVELOPE LABELS WE TYPESET", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 554), "봉투 라벨 · ENVELOPE LABELS WE TYPESET", f_sec, GOLD, tracking=2.0)

    draw_envelope_label(img, (88, 586, 484, 684), "sebae")
    draw_envelope_label(img, (516, 586, 912, 684), "thanks")
    d = ImageDraw.Draw(img)

    f_cap2 = font(SERIF, 14)
    check("세뱃돈 봉투 · Sebae Envelope", f_cap2, 0.6, 380, "capL ")
    check("감사 봉투 · Thank-You Envelope", f_cap2, 0.6, 380, "capR ")
    draw_tracked(d, (286, 688), "세뱃돈 봉투 · Sebae Envelope", f_cap2, INK, tracking=0.6)
    draw_tracked(d, (714, 688), "감사 봉투 · Thank-You Envelope", f_cap2, INK, tracking=0.6)

    f_note = font(SANS, 12)
    check("Print, fold, tuck in — Korean above, English below.", f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 716), "Print, fold, tuck in — Korean above, English below.",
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
    check("Sebae Etiquette & New Year Envelope Card Set", f_l1, 0.4, 860, "foot  ")
    check("5×7 CARD · ENVELOPE LABELS · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Sebae Etiquette & New Year Envelope Card Set", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "5×7 CARD · ENVELOPE LABELS · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb19.png")
    img.convert("RGB").crop((40, 330, 960, 760)).save("promo/etsy/source/_panelcrop19.png")
    img.convert("RGB").crop((230, 760, 640, 1210)).save("promo/etsy/source/_envcrop19.png")


if __name__ == "__main__":
    main()
