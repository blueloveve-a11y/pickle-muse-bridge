#!/usr/bin/env python3
"""Pinterest pin #45 (1000x1500, 2:3) — Korean Wedding Family Photo Shot List
(결혼식 가족사진 촬영 순서 한영 체크리스트).

Art: `images` CLI output (`korean-wedding-photo-shot-list-art.png`, no text) — a
pastel watercolor still life on warm hanji: a blank cream checklist card in a
thin gold border on a little wooden stand, a neat stack of blank instant photo
prints with white borders, a plain vintage cream instant camera with no
lettering, a gold fountain pen, a small white porcelain dish, a white porcelain
vase of white camellias and pine sprigs, and a crimson silk ribbon on a light
wooden table. The upper part is blank hanji (art content begins at pin y≈734).

Guide panel: six numbered checklist cards (checkbox + 01~06) — 01 양가 부모님
PARENTS, 02 신랑 측 GROOM'S SIDE, 03 신부 측 BRIDE'S SIDE, 04 양가 전체 BOTH
FAMILIES, 05 친구·동료 FRIENDS & COLLEAGUES, 06 어르신·아이 먼저 ELDERS & KIDS
FIRST — plus a note that family photos are usually taken right after the
ceremony at the stage and that the order and number of shots vary by venue and
photographer. Every letter is typeset here with Noto Serif/Sans CJK KR. Never
mentions a price or a sale, never writes "dol" alone, and never uses the word
for funeral condolence money.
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

ART = "promo/etsy/source/korean-wedding-photo-shot-list-art.png"
OUT = "promo/etsy/pin-45-korean-wedding-family-photo-shot-list.png"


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

    # guide panel — ends above the art (art content begins pin y≈734)
    px0, py0, px1, py1 = 62, 334, W - 62, 700
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([px0, py0, px1, py1], radius=26, fill=PANEL + (242,),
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

    print("[pin45] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Family Photo Shot List", f_h, 0.5)
    check("결혼식 가족사진 촬영 순서 한영 체크리스트 — 누가 함께 찍나", f_kr, 1.2)
    check("FAMILY PHOTOS · SHOT ORDER · WHO JOINS · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.2, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Family Photo Shot List", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "결혼식 가족사진 촬영 순서 한영 체크리스트 — 누가 함께 찍나",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "FAMILY PHOTOS · SHOT ORDER · WHO JOINS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.2)

    # ---- panel: six numbered checklist cards, two columns, three rows
    f_sec = font(SERIF, 19.5)
    check("가족사진 촬영 순서 6가지 · FAMILY PHOTO LIST", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 341), "가족사진 촬영 순서 6가지 · FAMILY PHOTO LIST",
                 f_sec, GOLD, tracking=1.8)

    f_num = font(SERIF, 19)
    f_title = font(SERIF, 22)
    f_lab = font(SANS, 9.6)
    f_kline = font(SERIF, 14.5)
    f_eline = font(SANS, 10.3)

    cues = [
        ("01", "양가 부모님", "PARENTS",
         "신랑·신부와 양가 부모님",
         "The couple with both sets of parents."),
        ("02", "신랑 측", "GROOM'S SIDE",
         "신랑 쪽 가족과 친척 차례로",
         "The groom's family, then relatives."),
        ("03", "신부 측", "BRIDE'S SIDE",
         "신부 쪽 가족과 친척 차례로",
         "The bride's family, then relatives."),
        ("04", "양가 전체", "BOTH FAMILIES",
         "양가 가족 모두 한 프레임에",
         "Both families together in one frame."),
        ("05", "친구·동료", "FRIENDS & COLLEAGUES",
         "친구와 직장 동료는 마지막에",
         "Friends and coworkers come last."),
        ("06", "어르신·아이 먼저", "ELDERS & KIDS FIRST",
         "조부모님·아이는 앞 순서로",
         "Grandparents and children go early, while they are fresh."),
    ]
    cols_x = [98, 512]
    rows_y = [372, 458, 544]
    assert len(cues) == len(cols_x) * len(rows_y)
    for i, (num, kr, lab, kline, eline) in enumerate(cues):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        wnum = check(num, f_num, 0.5, 60, "num   ")
        wtitle = check(kr, f_title, 0.4, 170, "title ")
        wlab = check(lab, f_lab, 0.9, 210, "lab   ")
        assert 24 + wnum + 6 + wtitle + 10 + wlab <= 392, f"head too wide: {kr} {lab}"
        check(kline, f_kline, 0.1, 392, "kline ")
        check(eline, f_eline, 0.1, 392, "eline ")

        # checkbox (14x14) at the head of each numbered item
        d.rectangle([x, y + 7, x + 14, y + 21], outline=GOLD + (235,), width=2)
        draw_tracked(d, (x + 24, y + 4), num, f_num, GOLD, tracking=0.5, center=False)
        draw_tracked(d, (x + 24 + wnum + 6, y), kr, f_title, INK, tracking=0.4,
                     center=False, stroke=1)
        draw_tracked(d, (x + 24 + wnum + 6 + wtitle + 10, y + 12), lab, f_lab, GOLD,
                     tracking=0.9, center=False)
        draw_tracked(d, (x, y + 30), kline, f_kline, INK, tracking=0.1, center=False)
        draw_tracked(d, (x, y + 52), eline, f_eline, MUTED, tracking=0.1, center=False)

    # column + row dividers (stop above the note lines)
    d.line([(494, 368), (494, 436)], fill=HAIR + (170,), width=1)
    d.line([(494, 454), (494, 522)], fill=HAIR + (170,), width=1)
    d.line([(494, 540), (494, 608)], fill=HAIR + (170,), width=1)
    d.line([(98, 446), (902, 446)], fill=HAIR + (150,), width=1)
    d.line([(98, 532), (902, 532)], fill=HAIR + (150,), width=1)

    # notes inside the panel bottom
    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    nk = "보통 예식 직후 단상에서 찍습니다 — 순서·컷 수는 예식장과 사진작가에 따라 다릅니다."
    ne = "Usually taken right after the ceremony at the stage — order and number of shots vary by venue and photographer."
    check(nk, f_notek, 0.2, 800, "noteK ")
    check(ne, f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 630), nk, f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 652), ne, f_note, MUTED, tracking=0.2)

    # bottom fade + badge + footer (fade starts after the objects' bases, pin y≈1145)
    fade_layer(img, 1150, 1208)
    d = ImageDraw.Draw(img)

    pill(img, [70, 1218, W - 70, 1282], DEEP_RED + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA · WE TYPESET IT FOR YOU", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA · WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 12.5)
    f_l3 = font(SANS, 14)
    check("Korean Wedding Family Photo Shot List", f_l1, 0.4, 860, "foot  ")
    check("FAMILY PHOTOS · SHOT ORDER · WHO JOINS · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.1, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Family Photo Shot List",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "FAMILY PHOTOS · SHOT ORDER · WHO JOINS · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.1)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb45.png")
    img.convert("RGB").crop((40, 326, 960, 714)).save("promo/etsy/source/_panelcrop45.png")
    img.convert("RGB").crop((0, 690, 1000, 880)).save("promo/etsy/source/_boundary45.png")
    img.convert("RGB").crop((0, 1120, 1000, 1400)).save("promo/etsy/source/_bottom45.png")


if __name__ == "__main__":
    main()
