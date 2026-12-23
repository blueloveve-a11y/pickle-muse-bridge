#!/usr/bin/env python3
"""Pinterest pin #25 (1000x1500, 2:3) — Bilingual Korean-English Wedding Vow Cards.

Art: `images` CLI output (`bilingual-wedding-vow-cards-art.png`, no text) —
pastel watercolor still life on warm hanji: a blank cream vow card propped
open with a thin gold border and empty pages, two gold wedding bands on a
small white porcelain dish, a gold fountain pen, white magnolia and blush
peony blossoms, pale gold silk bojagi, blush ribbon. Upper half is blank hanji.

Guide panel: the two-sided vow card layout — FRONT (Korean vow) and BACK
(English vow) sample cards — then how it works (three steps). Every letter is
typeset here with Noto Serif/Sans CJK KR. Never mentions a price or a sale.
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

ART = "promo/etsy/source/bilingual-wedding-vow-cards-art.png"
OUT = "promo/etsy/pin-25-bilingual-wedding-vow-cards.png"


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

    # guide panel (semi-opaque cream card) — ends above the art at y≈892
    px0, py0, px1, py1 = 62, 334, W - 62, 836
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

    print("[pin25] header width checks")
    check("Bilingual Wedding", f_h, 0.5)
    check("Vow Cards", f_h, 0.5)
    check("한영 혼인서약서 카드 · 국제커플 · 재외교포 웨딩", f_kr, 1.2)
    check("KOREAN + ENGLISH · TWO-SIDED VOW CARDS · INTERNATIONAL COUPLES · PRINTABLE PDF",
          f_cap, 1.6, 880)

    draw_tracked(d, (W / 2, 84), "Bilingual Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Vow Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "한영 혼인서약서 카드 · 국제커플 · 재외교포 웨딩",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "KOREAN + ENGLISH · TWO-SIDED VOW CARDS · INTERNATIONAL COUPLES · PRINTABLE PDF",
                 f_cap, MUTED, tracking=1.6)

    # ---- panel section A: two-sided layout (front / back sample cards)
    f_sec = font(SERIF, 21)
    check("서약서 양면 레이아웃 · TWO-SIDED LAYOUT", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 346), "서약서 양면 레이아웃 · TWO-SIDED LAYOUT", f_sec, GOLD, tracking=2.0)

    boxes = [(96, 388, 488, 642), (512, 388, 904, 642)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=16, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_lab = font(SANS, 12)
    f_sal = font(SERIF, 18)
    f_body = font(SERIF, 21)
    f_meta = font(SANS, 12.5)

    cards = [
        {
            "label": "01 FRONT · 앞면 · KOREAN",
            "sal": "사랑하는 나의 사람에게",
            "body1": "오늘 우리는 서로의 삶을",
            "body2": "함께 걷기로 약속합니다.",
            "meta": "지민 · 다니엘 · 2027.05.22",
        },
        {
            "label": "02 BACK · 뒷면 · ENGLISH",
            "sal": "To my person,",
            "body1": "Today we promise to walk",
            "body2": "through life together.",
            "meta": "JIMIN & DANIEL · MAY 22, 2027",
        },
    ]
    for i, c in enumerate(cards):
        cx = (boxes[i][0] + boxes[i][2]) / 2
        check(c["label"], f_lab, 1.5, 360, "label ")
        check(c["sal"], f_sal, 0.4, 340, "sal   ")
        check(c["body1"], f_body, 0.3, 340, "body1 ")
        check(c["body2"], f_body, 0.3, 340, "body2 ")
        check(c["meta"], f_meta, 1.0, 340, "meta  ")
        draw_tracked(d, (cx, 400), c["label"], f_lab, GOLD, tracking=1.5)
        draw_tracked(d, (cx, 430), c["sal"], f_sal, MUTED, tracking=0.4)
        draw_tracked(d, (cx, 466), c["body1"], f_body, INK, tracking=0.3)
        draw_tracked(d, (cx, 498), c["body2"], f_body, INK, tracking=0.3)
        d.line([(cx - 54, 542), (cx + 54, 542)], fill=HAIR + (210,), width=1)
        draw_tracked(d, (cx, 556), c["meta"], f_meta, MUTED, tracking=1.0)

    d.line([(px0 + 40, 658), (px1 - 40, 658)], fill=HAIR + (200,), width=1)

    # ---- panel section B: how it works (three steps)
    check("주문 방법 · HOW IT WORKS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 668), "주문 방법 · HOW IT WORKS", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 12)
    f_step = font(SERIF, 18)
    f_kr3 = font(SERIF, 13.5)
    f_desc = font(SANS, 10.5)

    steps = [
        ("Send your words", "문구 보내기", "Vows in Korean or English — or our sample."),
        ("We set the type", "조판", "Front and back, your names and the date."),
        ("Print & hold", "출력", "5×7 and A4, print-ready PDF at 300 dpi."),
    ]
    col_cx = [210, 500, 790]
    for i, (en, kr, desc) in enumerate(steps):
        cx = col_cx[i]
        check(en, f_step, 0.2, 260, "step  ")
        check(kr, f_kr3, 0.2, 260, "stepkr")
        check(desc, f_desc, 0.2, 260, "stepds")
        draw_tracked(d, (cx, 706), f"0{i + 1}", f_idx, GOLD, tracking=1.0)
        draw_tracked(d, (cx, 724), en, f_step, INK, tracking=0.2)
        draw_tracked(d, (cx, 750), kr, f_kr3, MUTED, tracking=0.2)
        draw_tracked(d, (cx, 772), desc, f_desc, MUTED, tracking=0.2)

    for cx in (355, 645):
        d.line([(cx - 8, 738), (cx + 4, 746), (cx - 8, 754)], fill=HAIR + (230,), width=2)

    f_note = font(SANS, 12)
    check("Korean on one side, English on the other — or both on each side.", f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 806),
                 "Korean on one side, English on the other — or both on each side.",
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
    check("Bilingual Korean-English Wedding Vow Cards", f_l1, 0.4, 860, "foot  ")
    check("TWO-SIDED · KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.3, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Bilingual Korean-English Wedding Vow Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "TWO-SIDED · KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.3)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb25.png")
    img.convert("RGB").crop((40, 330, 960, 860)).save("promo/etsy/source/_panelcrop25.png")
    img.convert("RGB").crop((0, 800, 1000, 950)).save("promo/etsy/source/_boundary25.png")


if __name__ == "__main__":
    main()
