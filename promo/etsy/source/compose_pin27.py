#!/usr/bin/env python3
"""Pinterest pin #27 (1000x1500, 2:3) — Bilingual Wedding Ceremony Program & Table Signs.

Art: `images` CLI output (`wedding-program-table-signs-art.png`, no text) — a
pastel watercolor still life on warm hanji: a reception table corner with
blank cream tented table signs, a blank folded ceremony program tied with a
pale gold ribbon, magnolia and peony blossoms, gold rings on a dish, a gold
pen, silk ribbon. Upper half is blank hanji.

Guide panel: a sample wedding ceremony program card (six order items in
Korean + English), then three sign samples (welcome sign, table 1, table 2),
then a note. Every letter is typeset here with Noto Serif/Sans CJK KR.
Never mentions a price or a sale.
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

ART = "promo/etsy/source/wedding-program-table-signs-art.png"
OUT = "promo/etsy/pin-27-bilingual-wedding-program-table-signs.png"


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

    # guide panel (semi-opaque cream card) — ends above the art at y≈850
    px0, py0, px1, py1 = 62, 334, W - 62, 838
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

    print("[pin27] header width checks")
    check("Wedding Program", f_h, 0.5)
    check("& Table Signs", f_h, 0.5)
    check("한영 결혼식 식순지 · 테이블 사인 · 웰컴 사인", f_kr, 1.2)
    check("KOREAN + ENGLISH · WEDDING CEREMONY · TABLE SIGN · WELCOME SIGN · PRINTABLE PDF",
          f_cap, 1.6, 880)

    draw_tracked(d, (W / 2, 84), "Wedding Program", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "& Table Signs", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "한영 결혼식 식순지 · 테이블 사인 · 웰컴 사인",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "KOREAN + ENGLISH · WEDDING CEREMONY · TABLE SIGN · WELCOME SIGN · PRINTABLE PDF",
                 f_cap, MUTED, tracking=1.6)

    # ---- panel section A: sample ceremony program card
    f_sec = font(SERIF, 21)
    check("결혼식 식순지 · CEREMONY PROGRAM CARD", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 346), "결혼식 식순지 · CEREMONY PROGRAM CARD", f_sec, GOLD, tracking=2.0)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([96, 386, 904, 614], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_cardlab = font(SANS, 11.5)
    f_names = font(SERIF, 18)
    f_num = font(SANS, 11)
    f_item = font(SERIF, 19)
    f_desc = font(SANS, 11)

    check("WEDDING CEREMONY · 결혼식 식순", f_cardlab, 1.5, 760, "cardlab ")
    draw_tracked(d, (W / 2, 398), "WEDDING CEREMONY · 결혼식 식순", f_cardlab, GOLD, tracking=1.5)
    check("지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22", f_names, 0.4, 760, "names ")
    draw_tracked(d, (W / 2, 417), "지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22",
                 f_names, INK, tracking=0.4)
    d.line([(130, 448), (870, 448)], fill=HAIR + (200,), width=1)
    d.line([(500, 458), (500, 600)], fill=HAIR + (200,), width=1)

    program = [
        ("01", "입장 · Processional", "신부 입장 · Bride's entrance"),
        ("02", "개식 · Opening", "사회자 · Officiant"),
        ("03", "혼인서약 · Vows", "두 사람의 약속 · The couple's vows"),
        ("04", "축의 · Blessing", "양가 어른 · Family elder"),
        ("05", "축가 · Song", "축가 · Special song"),
        ("06", "성혼 선언 · Declaration", "주례 · Officiant"),
    ]
    col_x = [(120, 146), (520, 546)]
    row_y = [458, 506, 554]
    for i, (num, item, desc) in enumerate(program):
        col = i // 3
        r = i % 3
        nx, tx = col_x[col]
        yy = row_y[r]
        check(num, f_num, 1.0, 30, "num   ")
        check(item, f_item, 0.3, 350, "item  ")
        check(desc, f_desc, 0.2, 350, "desc  ")
        draw_tracked(d, (nx, yy + 3), num, f_num, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (tx, yy), item, f_item, INK, tracking=0.3, center=False)
        draw_tracked(d, (tx, yy + 25), desc, f_desc, MUTED, tracking=0.2, center=False)

    # ---- panel section B: table & welcome sign samples
    check("테이블 사인 · 웰컴 사인 · TABLE & WELCOME SIGNS", f_sec, 1.8, 800, "secB ")
    draw_tracked(d, (W / 2, 628), "테이블 사인 · 웰컴 사인 · TABLE & WELCOME SIGNS",
                 f_sec, GOLD, tracking=1.8)

    boxes = [(96, 664, 352, 794), (372, 664, 628, 794), (648, 664, 904, 794)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_siglab = font(SANS, 10.5)
    f_sig1 = font(SERIF, 22)
    f_sig2 = font(SERIF, 15)
    f_sig3 = font(SANS, 10)

    signs = [
        ("WELCOME SIGN · 웰컴 사인", "환영합니다", "Welcome", "JIMIN & DANIEL · 2027.05.22"),
        ("TABLE SIGN · 테이블 사인", "테이블 1", "신랑측 가족", "Groom's family"),
        ("TABLE SIGN · 테이블 사인", "테이블 2", "신부측 친구", "Bride's friends"),
    ]
    for i, (lab, big, sub, meta) in enumerate(signs):
        cx = (boxes[i][0] + boxes[i][2]) / 2
        check(lab, f_siglab, 1.2, 230, "siglab ")
        check(big, f_sig1, 0.4, 230, "sigbig ")
        check(sub, f_sig2, 0.4, 230, "sigsub ")
        check(meta, f_sig3, 1.0, 230, "sigmet ")
        draw_tracked(d, (cx, 674), lab, f_siglab, GOLD, tracking=1.2)
        draw_tracked(d, (cx, 696), big, f_sig1, INK, tracking=0.4)
        draw_tracked(d, (cx, 730), sub, f_sig2, MUTED, tracking=0.4)
        draw_tracked(d, (cx, 760), meta, f_sig3, MUTED, tracking=1.0)

    f_note = font(SANS, 12)
    check("Send your order of service, names and table list — we typeset Korean and English.",
          f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 806),
                 "Send your order of service, names and table list — we typeset Korean and English.",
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
    check("Bilingual Wedding Ceremony Program & Table Signs", f_l1, 0.4, 860, "foot  ")
    check("PROGRAM · TABLE SIGN · WELCOME SIGN · 5×7 & A4 · PRINTABLE PDF", f_l2, 1.3, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Bilingual Wedding Ceremony Program & Table Signs",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "PROGRAM · TABLE SIGN · WELCOME SIGN · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.3)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb27.png")
    img.convert("RGB").crop((40, 330, 960, 860)).save("promo/etsy/source/_panelcrop27.png")
    img.convert("RGB").crop((0, 780, 1000, 960)).save("promo/etsy/source/_boundary27.png")


if __name__ == "__main__":
    main()
