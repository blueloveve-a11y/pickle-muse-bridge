#!/usr/bin/env python3
"""Pinterest pin #22 (1000x1500, 2:3) — Paebaek / Pyebaek Pocket Guide.

Art: `images` CLI output (`paebaek-pocket-guide-art.png`, no text) — pastel
editorial still life on warm hanji: a blank folded cream pocket card tied with
a blue and red silk cord, a white dish of jujubes and chestnuts, navy and red
silk pouches, an indigo cloth, pine needles and pale pink blossoms.

Guide panel: bow order (three steps) + sample blessing lines with romanization.
Every letter is typeset here with Noto Serif/Sans CJK KR. Icons are drawn with
Pillow at 4x and downsampled. Always writes `Paebaek / Pyebaek` together;
never writes `dol` alone, never mentions a price or a sale.
"""
import math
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

ART = "promo/etsy/source/paebaek-pocket-guide-art.png"
OUT = "promo/etsy/pin-22-paebaek-pyebaek-pocket-guide.png"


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
    """A rounded rectangle (w x h px) rotated by `deg`, 4x supersampled."""
    ss = 4
    tile = Image.new("RGBA", (int(w * ss) + 12, int(h * ss) + 12), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([6, 6, 6 + w * ss, 6 + h * ss], radius=radius * ss,
                         fill=fill, outline=outline, width=max(1, int(width * ss)))
    tile = tile.rotate(deg, expand=True, resample=Image.BICUBIC)
    return tile.resize((max(1, tile.width // ss), max(1, tile.height // ss)), Image.LANCZOS)


def ellipse_rotated(w, h, deg, fill, outline, width):
    """A rotated ellipse (w x h px), 4x supersampled."""
    ss = 4
    tile = Image.new("RGBA", (int(w * ss) + 12, int(h * ss) + 12), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.ellipse([6, 6, 6 + w * ss, 6 + h * ss], fill=fill, outline=outline,
               width=max(1, int(width * ss)))
    tile = tile.rotate(deg, expand=True, resample=Image.BICUBIC)
    return tile.resize((max(1, tile.width // ss), max(1, tile.height // ss)), Image.LANCZOS)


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
        # two palms pressed together (the paebaek / pyebaek bow)
        pw, ph = 0.34 * R, 0.90 * R
        for deg, cx_off in ((-10, -0.16 * R), (10, 0.16 * R)):
            t = rr_rotated(pw, ph, 0.16 * R, deg,
                           (250, 231, 212, 255), (128, 102, 76, 255), 1.6 * ss)
            im.alpha_composite(t, (int(c + cx_off - t.width / 2), int(c - ph / 2 + 0.04 * R)))
        for ang in range(0, 360, 90):
            dx = 0.10 * R * math.cos(math.radians(ang))
            dy = 0.10 * R * math.sin(math.radians(ang))
            d.line([c + dx * 0.35, c - 0.55 * R + dy * 0.35, c + dx, c - 0.55 * R + dy],
                   fill=(196, 156, 88, 255), width=max(1, lw - ss))

    elif kind == "dates":
        # white dish of red jujubes and chestnuts
        d.ellipse([c - 0.56 * R, c - 0.02 * R, c + 0.56 * R, c + 0.46 * R],
                  fill=(252, 249, 242, 255), outline=line, width=lw)
        d.ellipse([c - 0.48 * R, c + 0.04 * R, c + 0.48 * R, c + 0.40 * R],
                  outline=(200, 182, 150, 255), width=int(1.2 * ss))
        jujube = ((158, 52, 44, 255), (120, 36, 30, 255))
        chest = ((148, 100, 54, 255), (92, 62, 32, 255))
        for cx_o, cy_o, deg in ((-0.30, -0.08, -28), (0.02, -0.20, 12), (0.30, 0.00, 30)):
            t = ellipse_rotated(0.40 * R, 0.23 * R, deg, jujube[0], jujube[1], 1.4 * ss)
            im.alpha_composite(t, (int(c + cx_o * R - t.width / 2), int(c + cy_o * R - t.height / 2)))
        for cx_o, cy_o, deg in ((-0.14, 0.08, -8), (0.14, 0.12, 14)):
            t = ellipse_rotated(0.34 * R, 0.26 * R, deg, chest[0], chest[1], 1.4 * ss)
            im.alpha_composite(t, (int(c + cx_o * R - t.width / 2), int(c + cy_o * R - t.height / 2)))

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

    print("[pin22] header width checks")
    check("Paebaek / Pyebaek", f_h, 0.5)
    check("Pocket Guide", f_h, 0.5)
    check("폐백(Paebaek / Pyebaek) 절 순서 · 덕담 한영 포켓 가이드", f_kr, 1.2)
    check("PAEBAEK / PYEBAEK · BOW ORDER · BLESSING LINES · KOREAN + ENGLISH", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 84), "Paebaek / Pyebaek", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Pocket Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 250), "폐백(Paebaek / Pyebaek) 절 순서 · 덕담 한영 포켓 가이드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 296), "PAEBAEK / PYEBAEK · BOW ORDER · BLESSING LINES · KOREAN + ENGLISH",
                 f_cap, MUTED, tracking=1.8)

    # ---- panel section A: bow order (three columns)
    f_sec = font(SERIF, 21)
    check("절 순서 · BOW ORDER", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 350), "절 순서 · BOW ORDER", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 13)
    f_en = font(SERIF, 19)
    f_kr2 = font(SERIF, 15)
    f_desc = font(SANS, 11.5)

    steps = [
        ("hands", "To the Groom's Parents", "신랑 측 부모님께 절",
         "Bow here first, both of you together."),
        ("dates", "Dates & Chestnuts", "대추 · 밤 나누기",
         "Parents share dates and chestnuts."),
        ("hands", "To the Bride's Parents", "신부 측 부모님께 절",
         "Then the second bow — bride's parents."),
    ]
    col_cx = [210, 500, 790]
    for i, (kind, en, kr, desc) in enumerate(steps):
        cx = col_cx[i]
        paste_icon(img, kind, cx, 412, 33)
        d = ImageDraw.Draw(img)
        check(en, f_en, 0.2, 270, "step  ")
        check(kr, f_kr2, 0.2, 270, "stepkr")
        check(desc, f_desc, 0.2, 270, "stepds")
        draw_tracked(d, (cx, 452), f"0{i + 1}", f_idx, GOLD, tracking=1.0)
        draw_tracked(d, (cx, 470), en, f_en, INK, tracking=0.2)
        draw_tracked(d, (cx, 496), kr, f_kr2, MUTED, tracking=0.2)
        draw_tracked(d, (cx, 518), desc, f_desc, MUTED, tracking=0.2)

    # thin chevrons between columns
    d = ImageDraw.Draw(img)
    for cx in (355, 645):
        d.line([(cx - 8, 404), (cx + 4, 412), (cx - 8, 420)], fill=HAIR + (230,), width=2)

    d.line([(px0 + 40, 550), (px1 - 40, 550)], fill=HAIR + (200,), width=1)

    # ---- panel section B: blessing lines
    check("부모님 덕담 · BLESSING LINES TO SAY", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 558), "부모님 덕담 · BLESSING LINES TO SAY", f_sec, GOLD, tracking=2.0)

    f_q = font(SERIF, 26)
    f_tk = font(SERIF, 22)
    f_ro = font(SANS, 12)
    f_gl = font(SERIF, 15)

    lines = [
        ("잘 살아라", "jal sara", "Live well, the two of you."),
        ("행복하게 살아라", "haengbokhage sara", "Be happy together."),
        ("서로 아껴라", "seoro akkyeora", "Look after each other."),
    ]
    row_y = [594, 636, 678]
    for i, (kr, ro, gl) in enumerate(lines):
        y = row_y[i]
        check(kr, f_tk, 0.3, 180, "blesskr ")
        check(ro, f_ro, 0.5, 170, "blessro ")
        check(gl, f_gl, 0.2, 360, "blessgl ")
        draw_tracked(d, (96, y - 3), "“", f_q, GOLD, tracking=0, center=True)
        draw_tracked(d, (118, y), kr, f_tk, INK, tracking=0.3, center=False)
        draw_tracked(d, (325, y + 7), ro, f_ro, GOLD, tracking=0.5, center=False)
        draw_tracked(d, (520, y + 3), gl, f_gl, MUTED, tracking=0.2, center=False)

    f_note = font(SANS, 12)
    check("Hold it folded through the bow — Korean, romanized, English on one card.",
          f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 708),
                 "Hold it folded through the bow — Korean, romanized, English on one card.",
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
    check("Paebaek / Pyebaek Pocket Guide — Bow Order & Blessing Lines", f_l1, 0.4, 860, "foot  ")
    check("FOLDED POCKET CARD · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Paebaek / Pyebaek Pocket Guide — Bow Order & Blessing Lines",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "FOLDED POCKET CARD · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb22.png")
    img.convert("RGB").crop((40, 326, 960, 750)).save("promo/etsy/source/_panelcrop22.png")


if __name__ == "__main__":
    main()
