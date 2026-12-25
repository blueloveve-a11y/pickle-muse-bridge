#!/usr/bin/env python3
"""Pinterest pin #33 (1000x1500, 2:3) — Korean Wedding Reception Menu & Food Labels.

Art: `images` CLI output (`wedding-reception-menu-art.png`, no text) — a pastel
watercolor still life on warm hanji: a blank cream tented menu card on a wooden
easel, three blank folded place cards on brass stands, a bowl of japchae, a dark
dish of galbijjim, a bowl of multigrain rice, a brass spoon and chopsticks, a
glass bowl of sikhye, a white porcelain vase of white camellias and pine. The
upper half is blank hanji (content begins at pin y≈704).

Guide panel: a sample bilingual reception menu card (six dishes) and four dish
labels, then a note. Every letter is typeset here with Noto Serif/Sans CJK KR.
Never mentions a price or a sale, never writes "dol" alone, and does not mention
paebaek.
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

ART = "promo/etsy/source/wedding-reception-menu-art.png"
OUT = "promo/etsy/pin-33-korean-wedding-reception-menu-food-labels.png"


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

    # guide panel — ends above the art (art content starts pin y≈704)
    px0, py0, px1, py1 = 62, 334, W - 62, 688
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

    print("[pin33] header width checks")
    check("Korean Wedding Reception", f_h, 0.5)
    check("Menu & Food Labels", f_h, 0.5)
    check("예식 피로연 한영 메뉴판 · 음식 이름표 · 식사 안내 카드", f_kr, 1.2)
    check("MENU CARD · DISH LABELS · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.4, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding Reception", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Menu & Food Labels", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "예식 피로연 한영 메뉴판 · 음식 이름표 · 식사 안내 카드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298), "MENU CARD · DISH LABELS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.4)

    # ---- panel section A: sample reception menu card
    f_sec = font(SERIF, 20)
    check("피로연 메뉴판 샘플 · SAMPLE MENU CARD", f_sec, 1.8, 800, "secA ")
    draw_tracked(d, (W / 2, 340), "피로연 메뉴판 샘플 · SAMPLE MENU CARD",
                 f_sec, GOLD, tracking=1.8)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([88, 368, 912, 538], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_mlab = font(SANS, 10.5)
    f_mtitle = font(SERIF, 16)
    f_mname = font(SERIF, 17)
    f_mdesc = font(SANS, 9.5)

    check("WEDDING RECEPTION · 예식 피로연", f_mlab, 2.2, 760, "mlab  ")
    draw_tracked(d, (W / 2, 376), "WEDDING RECEPTION · 예식 피로연", f_mlab, GOLD, tracking=2.2)
    check("오늘의 피로연 메뉴", f_mtitle, 1.0, 760, "mtitle")
    draw_tracked(d, (W / 2, 392), "오늘의 피로연 메뉴", f_mtitle, INK, tracking=1.0)
    d.line([(300, 414), (700, 414)], fill=HAIR + (200,), width=1)

    menu = [
        ("잡채 · Japchae", "Stir-fried glass noodles with vegetables"),
        ("갈비찜 · Galbijjim", "Braised beef short ribs"),
        ("잡곡밥 · Japgok-bap", "Multigrain rice"),
        ("된장국 · Doenjang-guk", "Soybean paste soup"),
        ("배추김치 · Baechu-kimchi", "Napa cabbage kimchi"),
        ("식혜 · Sikhye", "Sweet rice punch"),
    ]
    cols_x = [112, 520]
    rows_y = [420, 458, 496]
    for i, (name, desc) in enumerate(menu):
        col, row = i // 3, i % 3
        x = cols_x[col]
        y = rows_y[row]
        check(name, f_mname, 0.3, 360, "mname ")
        check(desc, f_mdesc, 0.2, 370, "mdesc ")
        draw_tracked(d, (x, y), name, f_mname, INK, tracking=0.3, center=False)
        draw_tracked(d, (x, y + 22), desc, f_mdesc, MUTED, tracking=0.2, center=False)

    # ---- panel section B: four dish labels
    check("음식 이름표 4종 · DISH LABELS", f_sec, 1.8, 800, "secB ")
    draw_tracked(d, (W / 2, 548), "음식 이름표 4종 · DISH LABELS",
                 f_sec, GOLD, tracking=1.8)

    boxes = [(98, 580, 287, 648), (303, 580, 492, 648),
             (508, 580, 697, 648), (713, 580, 902, 648)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=12, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_lkr = font(SERIF, 18)
    f_lkr2 = font(SERIF, 15)
    f_len = font(SANS, 10.5)
    f_ldesc = font(SANS, 8.5)

    labels = [
        ("잡채", "Japchae", "Sweet potato glass noodles"),
        ("갈비찜", "Galbijjim", "Braised beef short ribs"),
        ("잡곡밥", "Japgok-bap", "Multigrain rice"),
        ("식혜", "Sikhye", "Sweet rice punch"),
    ]
    for i, (kr, en, desc) in enumerate(labels):
        x0, y0, x1, y1 = boxes[i]
        cx = (x0 + x1) / 2
        check(f"{kr} · {en}", f_lkr2, 0.3, 176, "labkr ")
        check(desc, f_ldesc, 0.1, 176, "labdes")
        draw_tracked(d, (cx, y0 + 6), kr, f_lkr, INK, tracking=0.5)
        draw_tracked(d, (cx, y0 + 31), en, f_len, GOLD, tracking=0.8)
        draw_tracked(d, (cx, y0 + 49), desc, f_ldesc, MUTED, tracking=0.1)

    f_note = font(SANS, 10.5)
    check("Send your dish list — we typeset a bilingual menu card and matching dish labels.",
          f_note, 0.2, 800, "note ")
    draw_tracked(d, (W / 2, 660),
                 "Send your dish list — we typeset a bilingual menu card and matching dish labels.",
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
    check("Korean Wedding Reception Menu & Food Labels", f_l1, 0.4, 860, "foot  ")
    check("MENU CARD · DISH LABELS · TABLE SIGN · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Reception Menu & Food Labels",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "MENU CARD · DISH LABELS · TABLE SIGN · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb33.png")
    img.convert("RGB").crop((40, 326, 960, 708)).save("promo/etsy/source/_panelcrop33.png")
    img.convert("RGB").crop((0, 660, 1000, 800)).save("promo/etsy/source/_boundary33.png")


if __name__ == "__main__":
    main()
