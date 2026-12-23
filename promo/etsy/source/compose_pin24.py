#!/usr/bin/env python3
"""Pinterest pin #24 (1000x1500, 2:3) — Bilingual Parents Appreciation Letter.

Art: `images` CLI output (`parents-appreciation-letter-art.png`, no text) —
pastel watercolor still life on warm hanji: an open blank cream letter card
with a thin gold border on a wooden desk, a cream envelope with a red wax
seal, a fountain pen, a porcelain teacup, white camellias and a blush peony,
a gold silk bojagi, deep red silk and small dishes of jujubes and chestnuts.
Upper half is blank hanji.

Guide panel: the sample letter (Korean + English lines), two designs (bride's
parents / groom's parents) and the occasion line. Every letter is typeset
here with Noto Serif/Sans CJK KR. Never mentions a price or a sale.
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

ART = "promo/etsy/source/parents-appreciation-letter-art.png"
OUT = "promo/etsy/pin-24-parents-appreciation-letter.png"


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
    f_kr = font(SERIF, 28)
    f_cap = font(SANS, 13)

    print("[pin24] header width checks")
    check("Bilingual Parents", f_h, 0.5)
    check("Appreciation Letter", f_h, 0.5)
    check("양가 부모님 한영 감사장 · 결혼식 · 환갑 · 칠순", f_kr, 1.2)
    check("WEDDING · HWANGAP · CHILSOON · KOREAN + ENGLISH · ONE CARD", f_cap, 1.7, 880)

    draw_tracked(d, (W / 2, 84), "Bilingual Parents", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Appreciation Letter", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "양가 부모님 한영 감사장 · 결혼식 · 환갑 · 칠순",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298), "WEDDING · HWANGAP · CHILSOON · KOREAN + ENGLISH · ONE CARD",
                 f_cap, MUTED, tracking=1.7)

    # ---- panel section A: what the letter says
    f_sec = font(SERIF, 21)
    check("감사장 문장 · WHAT THE LETTER SAYS", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 350), "감사장 문장 · WHAT THE LETTER SAYS", f_sec, GOLD, tracking=2.0)

    f_q = font(SERIF, 26)
    f_k = font(SERIF, 21)
    f_e = font(SERIF, 14.5)

    rows = [
        ("사랑하는 어머니, 아버지께", "To Mother and Father,"),
        ("저를 이 자리까지 키워 주셔서 감사합니다.", "Thank you for raising us to this day."),
        ("오늘 두 분께 처음으로 절을 올립니다.", "Today we bow to you for the first time."),
        ("— 지민 · 다니엘 드림", "with love, from your daughter and son"),
    ]
    row_y = [390, 432, 474, 516]
    kx, ex = 116, 528
    for i, (kr, en) in enumerate(rows):
        y = row_y[i]
        check(kr, f_k, 0.3, 400, "letterkr ")
        check(en, f_e, 0.2, 380, "letteren ")
        if i < 3:
            draw_tracked(d, (kx - 20, y - 4), "“", f_q, GOLD, tracking=0)
        draw_tracked(d, (kx, y), kr, f_k, INK, tracking=0.3, center=False)
        draw_tracked(d, (ex, y + 5), en, f_e, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 40, 560), (px1 - 40, 560)], fill=HAIR + (200,), width=1)

    # ---- panel section B: two designs
    check("두 가지 디자인 · TWO DESIGNS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 568), "두 가지 디자인 · TWO DESIGNS", f_sec, GOLD, tracking=2.0)

    boxes = [(96, 598, 488, 676), (512, 598, 904, 676)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=1)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_dt = font(SERIF, 16)
    f_ds = font(SANS, 11.5)
    designs = [
        ("01", "신부 부모님 · BRIDE'S PARENTS", "thank you for raising your daughter"),
        ("02", "신랑 부모님 · GROOM'S PARENTS", "thank you for raising your son"),
    ]
    for i, (num, title, sub) in enumerate(designs):
        bx0 = boxes[i][0]
        cx = (boxes[i][0] + boxes[i][2]) / 2
        check(f"{num}  {title}", f_dt, 0.3, 360, "design ")
        check(sub, f_ds, 0.2, 360, "designs")
        draw_tracked(d, (cx, 610), f"{num}  {title}", f_dt, INK, tracking=0.3)
        draw_tracked(d, (cx, 638), sub, f_ds, MUTED, tracking=0.2)

    f_note = font(SANS, 12)
    check("Wedding, hwangap or chilsoon — your wording, Korean and English on one card.",
          f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 700),
                 "Wedding, hwangap or chilsoon — your wording, Korean and English on one card.",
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
    check("Parents Appreciation Letter — Bilingual Korean & English", f_l1, 0.4, 860, "foot  ")
    check("WEDDING · HWANGAP · CHILSOON · TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF",
          f_l2, 1.3, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Parents Appreciation Letter — Bilingual Korean & English",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "WEDDING · HWANGAP · CHILSOON · TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.3)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb24.png")
    img.convert("RGB").crop((40, 326, 960, 750)).save("promo/etsy/source/_panelcrop24.png")
    img.convert("RGB").crop((0, 700, 1000, 950)).save("promo/etsy/source/_boundary24.png")


if __name__ == "__main__":
    main()
