#!/usr/bin/env python3
"""Pinterest pin #29 (1000x1500, 2:3) — Bilingual Seating Chart & Escort Cards.

Art: `images` CLI output (`seating-chart-escort-cards-art.png`, no text) — a
pastel watercolor still life on warm hanji: a blank cream seating-chart board
in a thin gold frame on a light wooden easel, a brass tray of blank cream
tented escort cards, a white camellia and sage eucalyptus leaves, blush silk
ribbon, gold rings on a porcelain dish. Upper half is blank hanji.

Guide panel: a sample seating chart (four tables with guest names in Korean +
English) and three escort card samples. Every letter is typeset here with
Noto Serif/Sans CJK KR. Never mentions a price or a sale.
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

ART = "promo/etsy/source/seating-chart-escort-cards-art.png"
OUT = "promo/etsy/pin-29-bilingual-seating-chart-escort-cards.png"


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

    # guide panel (semi-opaque cream card) — ends above the art (art starts y≈762)
    px0, py0, px1, py1 = 62, 334, W - 62, 752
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

    print("[pin29] header width checks")
    check("Seating Chart", f_h, 0.5)
    check("& Escort Cards", f_h, 0.5)
    check("한영 좌석 배치표 · 에스코트 카드", f_kr, 1.2)
    check("KOREAN + ENGLISH · SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · PRINTABLE PDF",
          f_cap, 1.5, 880)

    draw_tracked(d, (W / 2, 84), "Seating Chart", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "& Escort Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "한영 좌석 배치표 · 에스코트 카드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "KOREAN + ENGLISH · SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · PRINTABLE PDF",
                 f_cap, MUTED, tracking=1.5)

    # ---- panel section A: sample seating chart
    f_sec = font(SERIF, 21)
    check("좌석 배치표 · SEATING CHART", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 346), "좌석 배치표 · SEATING CHART", f_sec, GOLD, tracking=2.0)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([96, 380, 904, 560], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_names = font(SERIF, 17)
    f_tab = font(SERIF, 16)
    f_kn = font(SANS, 12.5)
    f_en = font(SANS, 10.5)

    check("지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22", f_names, 0.4, 760, "names ")
    draw_tracked(d, (W / 2, 390), "지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22",
                 f_names, INK, tracking=0.4)
    d.line([(130, 418), (870, 418)], fill=HAIR + (200,), width=1)
    d.line([(500, 430), (500, 548)], fill=HAIR + (200,), width=1)
    d.line([(130, 488), (870, 488)], fill=HAIR + (160,), width=1)

    tables = [
        ("테이블 1 · TABLE 1 · 신랑측 가족", "김정호 · 이영희 · 김민준",
         "JUNGHO KIM · YOUNGHEE LEE · MINJUN KIM"),
        ("테이블 2 · TABLE 2 · 신부측 가족", "박성민 · 최은지 · 박하은",
         "SUNGMIN PARK · EUNJI CHOI · HAEUN PARK"),
        ("테이블 3 · TABLE 3 · 친구", "이도윤 · 강서연 · 윤지호",
         "DOYUN LEE · SEOYEON KANG · JIHO YOON"),
        ("테이블 4 · TABLE 4 · 직장 동료", "정하늘 · 오세진 · 한유진",
         "HANEUL JUNG · SEJIN OH · YUJIN HAN"),
    ]
    col_x = [124, 516]
    row_y = [430, 496]
    for i, (tab, kn, en) in enumerate(tables):
        col = i % 2
        r = i // 2
        x = col_x[col]
        yy = row_y[r]
        lim = 356
        check(tab, f_tab, 0.3, lim, "tab  ")
        check(kn, f_kn, 0.4, lim, "kn   ")
        check(en, f_en, 0.8, lim, "en   ")
        draw_tracked(d, (x, yy), tab, f_tab, GOLD, tracking=0.3, center=False)
        draw_tracked(d, (x, yy + 24), kn, f_kn, INK, tracking=0.4, center=False)
        draw_tracked(d, (x, yy + 44), en, f_en, MUTED, tracking=0.8, center=False)

    # ---- panel section B: escort card samples
    check("에스코트 카드 · ESCORT CARDS", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 570), "에스코트 카드 · ESCORT CARDS", f_sec, GOLD, tracking=2.0)

    boxes = [(96, 604, 352, 714), (372, 604, 628, 714), (648, 604, 904, 714)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_siglab = font(SANS, 10.5)
    f_sig1 = font(SERIF, 25)
    f_sig2 = font(SERIF, 14)
    f_sig3 = font(SANS, 12)

    cards = [
        ("ESCORT CARD · 에스코트 카드", "김정호", "JUNGHO KIM", "테이블 1 · TABLE 1"),
        ("ESCORT CARD · 에스코트 카드", "박성민", "SUNGMIN PARK", "테이블 2 · TABLE 2"),
        ("ESCORT CARD · 에스코트 카드", "이도윤", "DOYUN LEE", "테이블 3 · TABLE 3"),
    ]
    for i, (lab, kr, en, tbl) in enumerate(cards):
        cx = (boxes[i][0] + boxes[i][2]) / 2
        check(lab, f_siglab, 1.2, 230, "siglab ")
        check(kr, f_sig1, 0.6, 230, "sigkr  ")
        check(en, f_sig2, 0.6, 230, "sigen  ")
        check(tbl, f_sig3, 0.5, 230, "sigtbl ")
        draw_tracked(d, (cx, 611), lab, f_siglab, GOLD, tracking=1.2)
        draw_tracked(d, (cx, 627), kr, f_sig1, INK, tracking=0.6)
        draw_tracked(d, (cx, 661), en, f_sig2, MUTED, tracking=0.6)
        d.line([(cx - 44, 683), (cx + 44, 683)], fill=HAIR + (200,), width=1)
        draw_tracked(d, (cx, 689), tbl, f_sig3, DEEP_RED, tracking=0.5)

    f_note = font(SANS, 11.5)
    check("Send your guest list, table names and names in Hangul or English — we typeset both.",
          f_note, 0.3, 800, "note ")
    draw_tracked(d, (W / 2, 721),
                 "Send your guest list, table names and names in Hangul or English — we typeset both.",
                 f_note, MUTED, tracking=0.3)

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
    check("Bilingual Seating Chart & Escort Cards", f_l1, 0.4, 860, "foot  ")
    check("SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · 5×7 & A4 · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Bilingual Seating Chart & Escort Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · 5×7 & A4 · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb29.png")
    img.convert("RGB").crop((40, 330, 960, 770)).save("promo/etsy/source/_panelcrop29.png")
    img.convert("RGB").crop((0, 700, 1000, 860)).save("promo/etsy/source/_boundary29.png")


if __name__ == "__main__":
    main()
