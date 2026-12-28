#!/usr/bin/env python3
"""Pinterest pin #43 (1000x1500, 2:3) — Korean Wedding Candle Lighting Guide (화촉 점화).

Art: `images` CLI output (`korean-wedding-hwachok-art.png`, no text) — a pastel
watercolor still life on warm hanji: two tall taper candles, one pale indigo
blue and one soft crimson red, in antique brass candlesticks, both lit; a slim
brass candle lighter; a folded blank cream card with a thin gold border; a
celadon dish of jujubes and chestnuts; a white porcelain vase of white
camellias and pine sprigs; a crimson silk ribbon. The upper half is blank
hanji (art content begins at pin y≈731).

Guide panel: six bilingual cards — 01 화촉 HWACHOK (the word), 02 누가 WHO
LIGHTS (both mothers), 03 촛불 CANDLES (blue groom's side, red bride's side,
white common today), 04 순서 ORDER (enter → light → bow → greet → sit),
05 의미 MEANING (two families become one light), 06 언제 WHEN (right after the
opening; some venues skip or vary it), plus a note that order, candle colors
and whether it is included differ by venue and family. Every letter is typeset
here with Noto Serif/Sans CJK KR. Never mentions a price or a sale, never
writes "dol" alone, and never uses the word for funeral condolence money.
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

ART = "promo/etsy/source/korean-wedding-hwachok-art.png"
OUT = "promo/etsy/pin-43-korean-wedding-candle-lighting-guide.png"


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

    # guide panel — ends above the art (art content begins pin y≈731)
    px0, py0, px1, py1 = 62, 334, W - 62, 696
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

    print("[pin43] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Candle Lighting Guide", f_h, 0.5)
    check("화촉 점화 한영 가이드 — 양가 어머니가 밝히는 첫 불빛", f_kr, 1.2)
    check("HWACHOK · CANDLE LIGHTING · WHO LIGHTS · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.2, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Candle Lighting Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "화촉 점화 한영 가이드 — 양가 어머니가 밝히는 첫 불빛",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "HWACHOK · CANDLE LIGHTING · WHO LIGHTS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.2)

    # ---- panel: six bilingual cards, two columns, three rows
    f_sec = font(SERIF, 19.5)
    check("화촉 점화 6가지 · HWACHOK CANDLE LIGHTING", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 341), "화촉 점화 6가지 · HWACHOK CANDLE LIGHTING",
                 f_sec, GOLD, tracking=1.8)

    f_num = font(SERIF, 19)
    f_title = font(SERIF, 22)
    f_lab = font(SANS, 8.6)
    f_kline = font(SERIF, 14)
    f_eline = font(SANS, 10.0)

    cues = [
        ("01", "화촉", "HWACHOK",
         "빛날 화 · 촛불 촉 — 혼인을 '화촉을 밝힌다'고 합니다",
         "“Bright candle” — “to light the hwachok” also means to get married."),
        ("02", "누가", "WHO LIGHTS",
         "양가 어머니가 한 자씩 — 오늘은 네 분이 함께하기도",
         "Each mother lights one candle — today all four parents may join."),
        ("03", "촛불", "CANDLES",
         "신랑 측 푸른 초 · 신부 측 붉은 초 — 흰 초도 흔합니다",
         "Blue for the groom's side, red for the bride's — white is common too."),
        ("04", "순서", "ORDER",
         "입장 → 점화 → 맞절 → 하객 인사 → 혼주석 착석",
         "Walk in → light → bow to each other → greet guests → take seats."),
        ("05", "의미", "MEANING",
         "두 집안이 만나 하나의 빛 — 두 사람의 앞날을 밝힙니다",
         "Two families become one light — a blessing on the couple's future."),
        ("06", "언제", "WHEN",
         "개식 직후 첫 순서 — 예식장에 따라 생략하기도 합니다",
         "Right after the opening — some venues skip it or change the order."),
    ]
    cols_x = [98, 512]
    rows_y = [372, 466, 560]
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
        draw_tracked(d, (x, y + 54), eline, f_eline, MUTED, tracking=0.1, center=False)

    # column + row dividers (stop above the note lines)
    d.line([(494, 368), (494, 452)], fill=HAIR + (170,), width=1)
    d.line([(494, 462), (494, 546)], fill=HAIR + (170,), width=1)
    d.line([(494, 556), (494, 634)], fill=HAIR + (170,), width=1)
    d.line([(98, 456), (902, 456)], fill=HAIR + (150,), width=1)
    d.line([(98, 550), (902, 550)], fill=HAIR + (150,), width=1)

    # notes inside the panel bottom
    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("순서 · 촛불 색 · 생략 여부는 예식장과 집안에 따라 다릅니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Order, candle colors and whether it is included vary by venue and family.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 656),
                 "순서 · 촛불 색 · 생략 여부는 예식장과 집안에 따라 다릅니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 672),
                 "Order, candle colors and whether it is included vary by venue and family.",
                 f_note, MUTED, tracking=0.2)

    # bottom fade + badge + footer
    fade_layer(img, 1178, 1214)
    d = ImageDraw.Draw(img)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA · WE TYPESET IT FOR YOU", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA · WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 12.5)
    f_l3 = font(SANS, 14)
    check("Korean Wedding Candle Lighting Guide", f_l1, 0.4, 860, "foot  ")
    check("HWACHOK · CANDLE COLORS · ORDER · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.1, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Candle Lighting Guide",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "HWACHOK · CANDLE COLORS · ORDER · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.1)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb43.png")
    img.convert("RGB").crop((40, 326, 960, 710)).save("promo/etsy/source/_panelcrop43.png")
    img.convert("RGB").crop((0, 690, 1000, 860)).save("promo/etsy/source/_boundary43.png")


if __name__ == "__main__":
    main()
