#!/usr/bin/env python3
"""Pinterest pin #44 (1000x1500, 2:3) — Korean Wedding Ring Exchange Guide (예물 교환 · 결혼반지 교환).

Art: `images` CLI output (`korean-wedding-ring-exchange-art.png`, no text) — a
pastel watercolor still life on warm hanji: a small cream ring pillow with a
gold cord and crimson tassel holding a gold wedding band, an open small cream
ring box lined with ivory silk holding a second gold ring, a blank cream card
with a thin gold border on a small stand, a gold fountain pen, a small white
porcelain dish, a white porcelain vase of white camellias and pine sprigs, and
a crimson silk ribbon. The upper half is blank hanji (art content begins at
pin y≈765).

Guide panel: six bilingual cards — 01 교환 EXCHANGE (after the vows, before
the declaration), 02 누가 WHO (hall attendant or flower child brings them on a
tray or ring pillow), 03 어느 손 FINGER (left ring finger), 04 의미 MEANING
(a circle with no end), 05 순서 FLOW (groom first, then the bride),
06 오늘날 TODAY (many wear rings in or skip the exchange), plus a note that
order and handling differ by officiant and venue and that rings are handed
over before the ceremony. Every letter is typeset here with Noto Serif/Sans
CJK KR. Never mentions a price or a sale, never writes "dol" alone, and never
uses the word for funeral condolence money.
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

ART = "promo/etsy/source/korean-wedding-ring-exchange-art.png"
OUT = "promo/etsy/pin-44-korean-wedding-ring-exchange-guide.png"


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

    # guide panel — ends above the art (art content begins pin y≈765)
    px0, py0, px1, py1 = 62, 334, W - 62, 716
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

    print("[pin44] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Ring Exchange Guide", f_h, 0.5)
    check("결혼반지 · 예물 교환 한영 가이드 — 누가 언제 어느 손가락에", f_kr, 1.2)
    check("RING EXCHANGE · WHO · WHICH FINGER · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.2, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Ring Exchange Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "결혼반지 · 예물 교환 한영 가이드 — 누가 언제 어느 손가락에",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "RING EXCHANGE · WHO · WHICH FINGER · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.2)

    # ---- panel: six bilingual cards, two columns, three rows
    f_sec = font(SERIF, 19.5)
    check("결혼반지 교환 6가지 · RING EXCHANGE", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 341), "결혼반지 교환 6가지 · RING EXCHANGE",
                 f_sec, GOLD, tracking=1.8)

    f_num = font(SERIF, 19)
    f_title = font(SERIF, 22)
    f_lab = font(SANS, 8.6)
    f_kline = font(SERIF, 14.5)
    f_eline = font(SANS, 10.3)

    cues = [
        ("01", "교환", "EXCHANGE",
         "혼인서약 뒤, 성혼선언 앞에서 서로의 반지를 끼워 줍니다",
         "After the vows and before the declaration, each puts on the other's ring."),
        ("02", "누가", "WHO BRINGS",
         "보통 예도나 화동이 쟁반·링 필로우에 담아 전합니다",
         "Usually the hall attendant or a flower child brings a tray or ring pillow."),
        ("03", "어느 손", "FINGER",
         "왼손 약지(넷째 손가락) — 끝 없는 원처럼 영원한 사랑",
         "The left ring finger, the fourth — a circle with no end."),
        ("04", "의미", "MEANING",
         "끝이 없는 원 — 변하지 않는 사랑을 뜻합니다",
         "A ring is a circle with no end — a sign of lasting love."),
        ("05", "순서", "FLOW",
         "신랑이 신부에게 먼저, 이어서 신부가 신랑에게",
         "The groom goes first, then the bride slips the ring on him."),
        ("06", "오늘날", "TODAY",
         "반지를 미리 끼고 오거나 예물 교환을 생략하기도 합니다",
         "Many wear their rings in, or skip the exchange entirely."),
    ]
    cols_x = [98, 512]
    rows_y = [376, 470, 564]
    assert len(cues) == len(cols_x) * len(rows_y)
    for i, (num, kr, lab, kline, eline) in enumerate(cues):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        wnum = check(num, f_num, 0.5, 60, "num   ")
        wtitle = check(kr, f_title, 0.4, 150, "title ")
        wlab = check(lab, f_lab, 1.0, 180, "lab   ")
        assert wnum + 8 + wtitle + 12 + wlab <= 392, f"head too wide: {kr} {lab}"
        check(kline, f_kline, 0.1, 392, "kline ")
        check(eline, f_eline, 0.1, 392, "eline ")

        draw_tracked(d, (x, y + 4), num, f_num, GOLD, tracking=0.5, center=False)
        draw_tracked(d, (x + wnum + 8, y), kr, f_title, INK, tracking=0.4,
                     center=False, stroke=1)
        draw_tracked(d, (x + wnum + 8 + wtitle + 12, y + 12), lab, f_lab, GOLD,
                     tracking=1.0, center=False)
        draw_tracked(d, (x, y + 32), kline, f_kline, INK, tracking=0.1, center=False)
        draw_tracked(d, (x, y + 55), eline, f_eline, MUTED, tracking=0.1, center=False)

    # column + row dividers (stop above the note lines)
    d.line([(494, 372), (494, 456)], fill=HAIR + (170,), width=1)
    d.line([(494, 466), (494, 550)], fill=HAIR + (170,), width=1)
    d.line([(494, 560), (494, 638)], fill=HAIR + (170,), width=1)
    d.line([(98, 460), (902, 460)], fill=HAIR + (150,), width=1)
    d.line([(98, 554), (902, 554)], fill=HAIR + (150,), width=1)

    # notes inside the panel bottom
    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("순서와 진행은 주례·예식장에 따라 다릅니다 — 반지는 식 전에 맡겨 두세요.",
          f_notek, 0.2, 800, "noteK ")
    check("Order and handling vary by officiant and venue — hand over the rings before the ceremony.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 668),
                 "순서와 진행은 주례·예식장에 따라 다릅니다 — 반지는 식 전에 맡겨 두세요.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 684),
                 "Order and handling vary by officiant and venue — hand over the rings before the ceremony.",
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
    check("Korean Wedding Ring Exchange Guide", f_l1, 0.4, 860, "foot  ")
    check("RING EXCHANGE · ORDER · FINGER · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.1, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Ring Exchange Guide",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "RING EXCHANGE · ORDER · FINGER · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.1)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb44.png")
    img.convert("RGB").crop((40, 326, 960, 730)).save("promo/etsy/source/_panelcrop44.png")
    img.convert("RGB").crop((0, 700, 1000, 880)).save("promo/etsy/source/_boundary44.png")


if __name__ == "__main__":
    main()
