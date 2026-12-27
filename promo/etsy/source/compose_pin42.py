#!/usr/bin/env python3
"""Pinterest pin #42 (1000x1500, 2:3) — Korean Wedding MC Script & Cue Cards.

Art: `images` CLI output (`korean-wedding-mc-script-art.png`, no text) — a
pastel watercolor still life on warm hanji: a small stack of blank cream cue
cards tied with a crimson silk ribbon, a black vintage handheld microphone on
a small round wooden stand, a small brass hand bell, a folded ivory card, a
celadon cup of barley tea, a gold pen, and a white porcelain vase of white
camellias and pine sprigs, in one compact row. The upper half is blank hanji
(art content begins at pin y≈759).

Guide panel: six bilingual announcement cue cards for a wedding emcee —
before the ceremony, opening, bride's entrance, vows, declaration, and the
reception notice — each with a Korean line and an English line, plus a note
that the lines are samples and are typeset to order. Every letter is typeset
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

ART = "promo/etsy/source/korean-wedding-mc-script-art.png"
OUT = "promo/etsy/pin-42-korean-wedding-mc-script-cue-cards.png"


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

    # guide panel — ends well above the art (art content starts pin y≈759)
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

    print("[pin42] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("MC Script & Cue Cards", f_h, 0.5)
    check("결혼식 사회자 한영 진행 멘트 카드 — 개식부터 피로연까지", f_kr, 1.2)
    check("MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.2, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "MC Script & Cue Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "결혼식 사회자 한영 진행 멘트 카드 — 개식부터 피로연까지",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.2)

    # ---- panel: six MC cue cards, two columns, three rows
    f_sec = font(SERIF, 19.5)
    check("사회자 멘트 6장 · MC CUE CARDS", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 341), "사회자 멘트 6장 · MC CUE CARDS",
                 f_sec, GOLD, tracking=1.8)

    f_num = font(SERIF, 19)
    f_title = font(SERIF, 22)
    f_lab = font(SANS, 8.6)
    f_kline = font(SERIF, 14.5)
    f_eline = font(SANS, 10.3)

    cues = [
        ("01", "예식 전", "BEFORE THE CEREMONY",
         "「잠시 후 예식이 시작됩니다 — 자리에 앉아 주세요」",
         "“The ceremony will begin shortly — please take your seats.”"),
        ("02", "개식", "OPENING",
         "「지금부터 신랑 신부의 결혼식을 시작하겠습니다」",
         "“We now begin the wedding ceremony of the groom and bride.”"),
        ("03", "신부 입장", "BRIDE'S ENTRANCE",
         "「신부가 아버지의 손을 잡고 입장합니다」",
         "“The bride enters with her father — please stand and welcome her.”"),
        ("04", "혼인서약", "VOWS",
         "「두 사람이 서로의 약속을 낭독합니다」",
         "“The couple will now read their vows to each other.”"),
        ("05", "성혼 선언", "DECLARATION",
         "「두 사람이 부부가 되었음을 선언합니다」",
         "“We now declare them husband and wife — congratulations!”"),
        ("06", "피로연 안내", "RECEPTION",
         "「예식 뒤 피로연장에서 뵙겠습니다」",
         "“Please join us for the reception after the ceremony.”"),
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
    check("멘트는 예시입니다 — 이름·순서·문구를 주시면 한글·영문으로 다시 조판합니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Sample lines — send names, order and wording; we typeset both languages for you.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 668),
                 "멘트는 예시입니다 — 이름·순서·문구를 주시면 한글·영문으로 다시 조판합니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 684),
                 "Sample lines — send names, order and wording; we typeset both languages for you.",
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
    check("Korean Wedding MC Script & Cue Cards", f_l1, 0.4, 860, "foot  ")
    check("MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.1, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding MC Script & Cue Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.1)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb42.png")
    img.convert("RGB").crop((40, 326, 960, 730)).save("promo/etsy/source/_panelcrop42.png")
    img.convert("RGB").crop((0, 700, 1000, 880)).save("promo/etsy/source/_boundary42.png")


if __name__ == "__main__":
    main()
