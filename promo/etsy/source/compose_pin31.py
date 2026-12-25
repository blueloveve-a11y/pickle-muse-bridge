#!/usr/bin/env python3
"""Pinterest pin #31 (1000x1500, 2:3) — Korean Wedding Bojagi & Gift Wrapping Guide.

Art: `images` CLI output (`wedding-bojagi-gift-wrapping-art.png`, no text) — a
pastel watercolor still life on warm hanji: folded silk bojagi cloths (crimson,
blush, sage, indigo + a jogakbo patchwork square), a dark lacquered ham chest
tied with a crimson ribbon and norigae tassel, a blank cream gift tag, a blank
cream folded card, white camellias, pine sprigs and a brass dish of jujubes &
chestnuts. Upper half is blank hanji.

Guide panel: four wrapping steps (2x2) and three wedding gifts — yedan, ham and
dapryepum (favor) — then a note. Every letter is typeset here with Noto
Serif/Sans CJK KR. Never mentions a price or a sale, never writes "dol" alone,
and does not mention paebaek.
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

ART = "promo/etsy/source/wedding-bojagi-gift-wrapping-art.png"
OUT = "promo/etsy/pin-31-korean-wedding-bojagi-gift-wrapping.png"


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

    # guide panel (semi-opaque cream card) — ends well above the art (art starts y≈848)
    px0, py0, px1, py1 = 62, 334, W - 62, 760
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

    print("[pin31] header width checks")
    check("Korean Wedding Bojagi", f_h, 0.5)
    check("& Gift Wrapping Guide", f_h, 0.5)
    check("혼례 보자기 · 예단 · 함 · 답례품 한영 포장 안내 카드", f_kr, 1.2)
    check("BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.4, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding Bojagi", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "& Gift Wrapping Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "혼례 보자기 · 예단 · 함 · 답례품 한영 포장 안내 카드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.4)

    # ---- panel section A: four wrapping steps (2x2)
    f_sec = font(SERIF, 21)
    check("보자기 포장 4단계 · HOW TO WRAP", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 344), "보자기 포장 4단계 · HOW TO WRAP", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 13)
    f_en = font(SERIF, 21)
    f_kr2 = font(SERIF, 15)
    f_desc = font(SANS, 11.5)

    steps = [
        ("Lay the Cloth", "보자기 펴기", "Lay the square cloth flat, inside facing up."),
        ("Place the Gift", "선물 놓기", "Set the gift in the centre, then fold the corners over."),
        ("Tie the Knot", "매듭 묶기", "Gather the corners and tie a silk ribbon knot."),
        ("Add a Tag", "선물 태그", "Tie on a bilingual tag with your names and date."),
    ]
    cols_x = [92, 500]
    rows_y = [380, 450]
    for i, (en, kr, desc) in enumerate(steps):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        check(en, f_en, 0.2, 350, "step    ")
        check(kr, f_kr2, 0.2, 360, "stepkr  ")
        check(desc, f_desc, 0.2, 360, "stepdesc")
        draw_tracked(d, (x, y + 2), f"0{i + 1}", f_idx, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x + 34, y - 2), en, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (x + 34, y + 28), kr, f_kr2, MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x + 34, y + 50), desc, f_desc, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 40, 522), (px1 - 40, 522)], fill=HAIR + (200,), width=1)

    # ---- panel section B: three wedding gifts
    check("세 가지 결혼 선물 · THREE WEDDING GIFTS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 530), "세 가지 결혼 선물 · THREE WEDDING GIFTS",
                 f_sec, GOLD, tracking=2.0)

    f_num = font(SERIF, 17)
    f_lab = font(SANS, 11.5)
    f_tk = font(SERIF, 18)
    f_te = font(SANS, 11)

    gifts = [
        ("예단 · YEDAN", "신랑 측이 신부 측에 보내는 예물",
         "Gifts from the groom's family to the bride's family, wrapped in bojagi."),
        ("함 · HAM", "신랑 측이 신부 댁에 보내는 함 상자",
         "The wedding chest sent to the bride's home before the wedding."),
        ("답례품 · DAPRYEPUM", "하객에게 드리는 감사 선물",
         "Thank-you gifts for guests, tied with a bilingual tag."),
    ]
    row_y = [560, 614, 668]
    for i, (label, kr, en) in enumerate(gifts):
        y = row_y[i]
        check(label, f_lab, 1.2, 700, "giftlab ")
        check(kr, f_tk, 0.2, 700, "giftkr  ")
        check(en, f_te, 0.2, 700, "giften  ")
        draw_tracked(d, (96, y + 1), f"0{i + 1}", f_num, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (126, y + 4), label, f_lab, GOLD, tracking=1.2, center=False)
        draw_tracked(d, (126, y + 19), kr, f_tk, INK, tracking=0.2, center=False)
        draw_tracked(d, (126, y + 42), en, f_te, MUTED, tracking=0.2, center=False)

    f_note = font(SANS, 11)
    check("Send your names, date and message — we typeset Korean and English gift tags and cards.",
          f_note, 0.2, 800, "note ")
    draw_tracked(d, (W / 2, 731),
                 "Send your names, date and message — we typeset Korean and English gift tags and cards.",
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
    check("Korean Wedding Bojagi & Gift Wrapping Guide", f_l1, 0.4, 860, "foot  ")
    check("BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · GIFT TAGS · 5×7 CARD · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Bojagi & Gift Wrapping Guide",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · GIFT TAGS · 5×7 CARD · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb31.png")
    img.convert("RGB").crop((40, 326, 960, 780)).save("promo/etsy/source/_panelcrop31.png")
    img.convert("RGB").crop((0, 760, 1000, 940)).save("promo/etsy/source/_boundary31.png")


if __name__ == "__main__":
    main()
