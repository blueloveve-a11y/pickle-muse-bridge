#!/usr/bin/env python3
"""Pinterest pin #36 (1000x1500, 2:3) — Korean Wedding Terms: Bilingual Glossary Card.

Art: `images` CLI output (`korean-wedding-terms-art.png`, no text) — a pastel
watercolor still life on warm hanji: a low traditional Korean study desk with an
open blank hanji book, an ink stone and calligraphy brush on a brass rest, a
folded ivory silk cloth, a carved wooden goose (the wedding goose), a white
porcelain vase of pale plum blossom, a brass candle holder and a celadon dish of
jujubes and chestnuts. The upper half is blank hanji (content begins at pin y≈787).

Guide panel: eight key Korean wedding terms in two columns, each with the Korean
word, its romanisation, a Korean definition and an English definition. The
direction of yedan (bride's family → groom's family) and ham (groom's family →
bride's family) is stated explicitly, and paebaek is always written with both
spellings. Every letter is typeset here with Noto Serif/Sans CJK KR. Never
mentions a price or a sale, and never writes "dol" alone.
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

ART = "promo/etsy/source/korean-wedding-terms-art.png"
OUT = "promo/etsy/pin-36-bilingual-korean-wedding-terms-glossary.png"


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


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel — ends well above the art (art content starts pin y≈787)
    px0, py0, px1, py1 = 62, 334, W - 62, 718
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

    print("[pin36] header width checks")
    check("Korean Wedding Terms", f_h, 0.5)
    check("Bilingual Glossary Card", f_h, 0.5)
    check("한영 전통 혼례 용어 미니 가이드 — 뜻과 방향을 한눈에", f_kr, 1.2)
    check("8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding Terms", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Bilingual Glossary Card", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "한영 전통 혼례 용어 미니 가이드 — 뜻과 방향을 한눈에",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel: eight key terms, two columns
    f_sec = font(SERIF, 20)
    check("핵심 용어 8개 · KEY TERMS", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 344), "핵심 용어 8개 · KEY TERMS",
                 f_sec, GOLD, tracking=1.8)

    f_term = font(SERIF, 22)
    f_rom = font(SANS, 10.5)
    f_kdef = font(SERIF, 11.5)
    f_edef = font(SANS, 10)

    terms = [
        ("혼주", "HONJU",
         "남녀 양가 부모 — 예식을 주관하는 분",
         "Parents of the bride and groom, hosts of the wedding"),
        ("상견례", "SANGGYEONRYE",
         "결혼 전 양가 가족이 처음으로 인사하는 자리",
         "First formal meeting of both families before the wedding"),
        ("예단", "YEDAN",
         "신부 집 → 신랑 집으로 보내는 예",
         "Gifts sent from the bride's family to the groom's family"),
        ("함", "HAM",
         "신랑 집 → 신부 집으로 보내는 예물 상자",
         "Gift box sent from the groom's family to the bride's family"),
        ("폐백", "PAEBAEK · PYEBAEK",
         "예식 뒤 신랑·신부가 어른들께 올리는 첫 절",
         "Post-ceremony bows to the elders by the bride and groom"),
        ("피로연", "PIROYEON",
         "예식 뒤 하객을 맞아 대접하는 식사",
         "Reception meal served after the ceremony"),
        ("예물", "YEMUL",
         "신랑·신부가 서로 주고받는 예 — 반지·시계 등",
         "Gifts the couple exchange with each other — rings, watches"),
        ("혼인서약", "HONIN SEOYAK",
         "신랑·신부가 직접 낭독하는 결혼의 약속",
         "The marriage vows the couple reads aloud"),
    ]
    cols_x = [96, 514]
    rows_y = [384, 458, 532, 606]
    assert len(terms) == len(cols_x) * len(rows_y)
    for i, (kr, rom, kdef, edef) in enumerate(terms):
        col, row = i // 4, i % 4
        x = cols_x[col]
        y = rows_y[row]
        wterm = check(kr, f_term, 0.5, 120, "term  ")
        wrom = check(rom, f_rom, 1.0, 200, "rom   ")
        assert wterm + 12 + wrom <= 392, f"row head too wide: {kr} {rom}"
        check(kdef, f_kdef, 0.2, 392, "kdef  ")
        check(edef, f_edef, 0.2, 392, "edef  ")
        draw_tracked(d, (x, y), kr, f_term, INK, tracking=0.5, center=False, stroke=1)
        draw_tracked(d, (x + wterm + 12, y + 12), rom, f_rom, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x, y + 31), kdef, f_kdef, INK, tracking=0.2, center=False)
        draw_tracked(d, (x, y + 48), edef, f_edef, MUTED, tracking=0.2, center=False)

    # column divider
    d.line([(493, 378), (493, 666)], fill=HAIR + (170,), width=1)

    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("로마자 표기: Revised Romanization · 용어와 순서는 지역과 집안에 따라 다릅니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Romanisation follows the Revised Romanization system — customs differ by region and family.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 676),
                 "로마자 표기: Revised Romanization · 용어와 순서는 지역과 집안에 따라 다릅니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 691),
                 "Romanisation follows the Revised Romanization system — customs differ by region and family.",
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
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Korean Wedding Terms — Bilingual Glossary Card", f_l1, 0.4, 860, "foot  ")
    check("8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Terms — Bilingual Glossary Card",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb36.png")
    img.convert("RGB").crop((40, 326, 960, 726)).save("promo/etsy/source/_panelcrop36.png")
    img.convert("RGB").crop((0, 680, 1000, 820)).save("promo/etsy/source/_boundary36.png")


if __name__ == "__main__":
    main()
