#!/usr/bin/env python3
"""Pinterest pin #32 (1000x1500, 2:3) — Chilsoon & Palsoon 70th & 80th Birthday Set.

Art: `images` CLI output (`chilsoon-palsoon-banquet-art.png`, no text) — a
pastel watercolor still life on warm hanji: a blank cream folding screen
(byeongpung) corner, a brass stand piled high with white & pink rice cakes
(goim tteok), a porcelain vase of red camellias and pine, a tea tray with a
white teapot and two celadon cups, a bowl of persimmons, a crimson silk bojagi
with a gold ribbon, a blank invitation card on a stand and a blank folded
program card on a brass dish. Upper half is blank hanji.

Guide panel: the three pieces in the set (invitation, program card, tribute
card) and a Palsoon invitation sample card. Every letter is typeset here with
Noto Serif/Sans CJK KR. Never mentions a price or a sale, never writes "dol"
alone, and does not mention paebaek.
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

ART = "promo/etsy/source/chilsoon-palsoon-banquet-art.png"
OUT = "promo/etsy/pin-32-chilsoon-palsoon-birthday-set.png"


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

    # guide panel (semi-opaque cream card) — ends just above the art (art starts y≈702)
    px0, py0, px1, py1 = 62, 334, W - 62, 692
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

    print("[pin32] header width checks")
    check("Chilsoon & Palsoon", f_h, 0.5)
    check("70th & 80th Birthday Set", f_h, 0.5)
    check("칠순 · 팔순 한영 초대장 · 식순지 · 감사장", f_kr, 1.2)
    check("CHILSOON 70TH · PALSOON 80TH · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.6, 880)

    draw_tracked(d, (W / 2, 84), "Chilsoon & Palsoon", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "70th & 80th Birthday Set", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "칠순 · 팔순 한영 초대장 · 식순지 · 감사장", f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298), "CHILSOON 70TH · PALSOON 80TH · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.6)

    # ---- panel section A: three pieces in the set
    f_sec = font(SERIF, 21)
    check("칠순 · 팔순 잔치 세트 · THREE PIECES IN THE SET", f_sec, 1.8, 800, "secA ")
    draw_tracked(d, (W / 2, 342), "칠순 · 팔순 잔치 세트 · THREE PIECES IN THE SET",
                 f_sec, GOLD, tracking=1.8)

    boxes = [(96, 378, 356, 462), (370, 378, 630, 462), (644, 378, 904, 462)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_blab = font(SANS, 9.5)
    f_btitle = font(SERIF, 20)
    f_bkr = font(SERIF, 12.5)
    f_ben = font(SANS, 9.5)

    pieces = [
        ("01 · INVITATION", "초대장", "날짜 · 장소 · 자녀 이름",
         "Date, venue and names — Korean + English"),
        ("02 · PROGRAM CARD", "식순지", "인사 · 감사장 · 건배 · 식사",
         "The order of the day on one card"),
        ("03 · TRIBUTE CARD", "감사장", "부모님께 드리는 한영 편지",
         "A bilingual letter to your parents"),
    ]
    for i, (lab, title, line1, line2) in enumerate(pieces):
        x0, y0, x1, y1 = boxes[i]
        cx = (x0 + x1) / 2
        check(lab, f_blab, 1.6, 236, "blab  ")
        check(title, f_btitle, 0.5, 236, "btitle")
        check(line1, f_bkr, 0.3, 236, "bline1")
        check(line2, f_ben, 0.1, 236, "bline2")
        draw_tracked(d, (cx, y0 + 8), lab, f_blab, GOLD, tracking=1.6)
        draw_tracked(d, (cx, y0 + 23), title, f_btitle, INK, tracking=0.5)
        draw_tracked(d, (cx, y0 + 51), line1, f_bkr, MUTED, tracking=0.3)
        draw_tracked(d, (cx, y0 + 69), line2, f_ben, MUTED, tracking=0.1)

    # ---- panel section B: sample invitation (Palsoon)
    check("초대장 샘플 · SAMPLE INVITATION", f_sec, 1.8, 800, "secB ")
    draw_tracked(d, (W / 2, 470), "초대장 샘플 · SAMPLE INVITATION", f_sec, GOLD, tracking=1.8)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([96, 502, 904, 660], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_lab = font(SANS, 10.5)
    f_title = font(SERIF, 27)
    f_sub = font(SERIF, 15)
    f_date = font(SERIF, 18)
    f_venue = font(SANS, 12.5)
    f_fam = font(SANS, 11.5)

    check("PALSOON · 80TH BIRTHDAY · 팔순", f_lab, 1.5, 760, "lab    ")
    draw_tracked(d, (W / 2, 510), "PALSOON · 80TH BIRTHDAY · 팔순", f_lab, GOLD, tracking=1.5)
    check("어머니의 팔순 잔치에 초대합니다", f_title, 0.6, 760, "title  ")
    draw_tracked(d, (W / 2, 526), "어머니의 팔순 잔치에 초대합니다", f_title, INK, tracking=0.6)
    check("You are invited to our mother's 80th birthday", f_sub, 0.4, 760, "sub    ")
    draw_tracked(d, (W / 2, 564), "You are invited to our mother's 80th birthday",
                 f_sub, MUTED, tracking=0.4)
    d.line([(250, 589), (750, 589)], fill=HAIR + (200,), width=1)
    check("2027.10.16 SAT · 12:00 PM", f_date, 0.8, 760, "date   ")
    draw_tracked(d, (W / 2, 594), "2027.10.16 SAT · 12:00 PM", f_date, INK, tracking=0.8)
    check("서울 한식당 · HANSIK RESTAURANT, SEOUL", f_venue, 0.5, 760, "venue  ")
    draw_tracked(d, (W / 2, 619), "서울 한식당 · HANSIK RESTAURANT, SEOUL", f_venue, MUTED, tracking=0.5)
    check("김지훈 · 김서연 · 자녀 일동 · WITH LOVE, THE CHILDREN", f_fam, 0.6, 760, "family ")
    draw_tracked(d, (W / 2, 640), "김지훈 · 김서연 · 자녀 일동 · WITH LOVE, THE CHILDREN",
                 f_fam, MUTED, tracking=0.6)

    f_note = font(SANS, 11)
    check("Send the name, date and venue — we typeset the invitation, program card and tribute in Korean and English.",
          f_note, 0.2, 800, "note ")
    draw_tracked(d, (W / 2, 666),
                 "Send the name, date and venue — we typeset the invitation, program card and tribute in Korean and English.",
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
    check("Chilsoon & Palsoon — 70th & 80th Birthday Banquet Set", f_l1, 0.4, 860, "foot  ")
    check("INVITATION · PROGRAM CARD · TRIBUTE LETTER · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Chilsoon & Palsoon — 70th & 80th Birthday Banquet Set",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "INVITATION · PROGRAM CARD · TRIBUTE LETTER · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb32.png")
    img.convert("RGB").crop((40, 326, 960, 720)).save("promo/etsy/source/_panelcrop32.png")
    img.convert("RGB").crop((0, 660, 1000, 800)).save("promo/etsy/source/_boundary32.png")


if __name__ == "__main__":
    main()
