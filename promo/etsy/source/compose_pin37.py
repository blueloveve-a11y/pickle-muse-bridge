#!/usr/bin/env python3
"""Pinterest pin #37 (1000x1500, 2:3) — Traditional Korean Wedding Rites Guide.

Art: `images` CLI output (`traditional-wedding-rites-art.png`, no text) — a
pastel watercolor still life on warm hanji: a low traditional Korean wedding
ritual table with a carved wooden goose on a crimson silk cushion, two gourd
dipper cups tied with red and blue thread, two brass candlesticks, a white
porcelain vase of pine and bamboo, a celadon dish of jujubes and chestnuts, a
folded ivory silk cloth and a crimson ribbon. The upper half is blank hanji
(art content begins at pin y≈838).

Guide panel: the four steps of a traditional Korean wedding in order —
jeonanrye (wooden goose), gyobaerye (facing bows), hapgeunrye (gourd cups) and
paebaek / pyebaek (first bows to the elders). Every letter is typeset here with
Noto Serif/Sans CJK KR. Never mentions a price or a sale, never writes "dol"
alone, and always writes both spellings of paebaek.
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

ART = "promo/etsy/source/traditional-wedding-rites-art.png"
OUT = "promo/etsy/pin-37-traditional-korean-wedding-rites-guide.png"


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


def card_box(img, box, radius=16, fill=None, outline=None, width=2, inner=True):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    if fill is not None:
        ld.rounded_rectangle(box, radius=radius, fill=fill)
    if outline is not None:
        ld.rounded_rectangle(box, radius=radius, outline=outline, width=width)
    if inner:
        x0, y0, x1, y1 = box
        ld.rounded_rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], radius=max(4, radius - 5),
                             outline=HAIR + (130,), width=1)
    img.alpha_composite(layer)


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel — ends well above the art (art content starts pin y≈838)
    px0, py0, px1, py1 = 62, 334, W - 62, 712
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
    f_kr = font(SERIF, 28)
    f_cap = font(SANS, 13)

    print("[pin37] header width checks")
    check("Traditional Korean", f_h, 0.5)
    check("Wedding Rites Guide", f_h, 0.5)
    check("전통 혼례 순서 — 전안례 · 교배례 · 합근례 · 폐백", f_kr, 1.2)
    check("JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Traditional Korean", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Wedding Rites Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "전통 혼례 순서 — 전안례 · 교배례 · 합근례 · 폐백",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel: four rites, two columns, two rows
    f_sec = font(SERIF, 20)
    check("전통 혼례 네 가지 예 · FOUR RITES", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 344), "전통 혼례 네 가지 예 · FOUR RITES",
                 f_sec, GOLD, tracking=1.8)

    f_num = font(SERIF, 20)
    f_title = font(SERIF, 27)
    f_rom = font(SANS, 10.5)
    f_kdef = font(SERIF, 13.5)
    f_edef = font(SANS, 11)

    rites = [
        ("01", "전안례", "JEONANRYE",
         ["신랑이 목안(나무 기러기)을 신부 집에 올리고",
          "절합니다 — 한번 짝하면 변치 않는 기러기처럼"],
         ["The groom sets a wooden goose on the bride's table and bows —",
          "the goose keeps one mate for life."]),
        ("02", "교배례", "GYOBAERYE",
         ["신랑은 동쪽, 신부는 서쪽 — 마주 보고 절하며",
          "평생 함께하기로 약속합니다"],
         ["Groom east, bride west — they face each other and bow,",
          "promising to share their lives."]),
        ("03", "합근례", "HAPGEUNRYE",
         ["한 박을 둘로 나눈 표주박에 술을 담아",
          "세 번 나누어 마시며 두 사람이 하나가 됩니다"],
         ["Two halves of one gourd share three cups of liquor —",
          "the couple become one."]),
        ("04", "폐백", "PAEBAEK · PYEBAEK",
         ["예식 뒤 어른들께 올리는 첫 절 — 전통적으로는",
          "신부가 신랑 댁에서 올렸습니다"],
         ["The first deep bows to the elders after the wedding —",
          "traditionally by the bride at the groom's home."]),
    ]
    cols_x = [96, 514]
    rows_y = [386, 532]
    assert len(rites) == len(cols_x) * len(rows_y)
    for i, (num, kr, rom, klines, elines) in enumerate(rites):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        wnum = check(num, f_num, 0.5, 60, "num   ")
        wtitle = check(kr, f_title, 0.5, 130, "title ")
        wrom = check(rom, f_rom, 1.0, 220, "rom   ")
        assert wnum + 8 + wtitle + 12 + wrom <= 392, f"row head too wide: {kr} {rom}"
        for k in klines:
            check(k, f_kdef, 0.2, 392, "kdef  ")
        for e in elines:
            check(e, f_edef, 0.2, 392, "edef  ")
        draw_tracked(d, (x, y + 4), num, f_num, GOLD, tracking=0.5, center=False)
        draw_tracked(d, (x + wnum + 8, y), kr, f_title, INK, tracking=0.5, center=False, stroke=1)
        draw_tracked(d, (x + wnum + 8 + wtitle + 12, y + 20), rom, f_rom, GOLD,
                     tracking=1.0, center=False)
        draw_tracked(d, (x, y + 42), klines[0], f_kdef, INK, tracking=0.2, center=False)
        draw_tracked(d, (x, y + 63), klines[1], f_kdef, INK, tracking=0.2, center=False)
        draw_tracked(d, (x, y + 90), elines[0], f_edef, MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x, y + 106), elines[1], f_edef, MUTED, tracking=0.2, center=False)

    # column + row dividers (stop above the note lines)
    d.line([(493, 380), (493, 506)], fill=HAIR + (170,), width=1)
    d.line([(493, 526), (493, 656)], fill=HAIR + (170,), width=1)
    d.line([(96, 516), (904, 516)], fill=HAIR + (150,), width=1)

    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("전통 혼례는 신부 집에서 열렸습니다 · 순서와 방식은 지역·집안에 따라 다릅니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Traditional weddings were held at the bride's home — order and customs differ by region and family.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 672),
                 "전통 혼례는 신부 집에서 열렸습니다 · 순서와 방식은 지역·집안에 따라 다릅니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 688),
                 "Traditional weddings were held at the bride's home — order and customs differ by region and family.",
                 f_note, MUTED, tracking=0.2)

    # bottom fade + badge + footer
    fade_layer(img, 1150, 1215)
    d = ImageDraw.Draw(img)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA · WE TYPESET IT FOR YOU", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA · WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 12.5)
    f_l3 = font(SANS, 14)
    check("Traditional Korean Wedding Rites Guide", f_l1, 0.4, 860, "foot  ")
    check("JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.0, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Traditional Korean Wedding Rites Guide",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.0)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb37.png")
    img.convert("RGB").crop((40, 326, 960, 722)).save("promo/etsy/source/_panelcrop37.png")
    img.convert("RGB").crop((0, 760, 1000, 900)).save("promo/etsy/source/_boundary37.png")


if __name__ == "__main__":
    main()
