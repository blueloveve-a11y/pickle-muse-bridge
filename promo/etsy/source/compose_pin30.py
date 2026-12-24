#!/usr/bin/env python3
"""Pinterest pin #30 (1000x1500, 2:3) — Bilingual Doljanchi & Baek-il Invitation Cards.

Art: `images` CLI output (`doljanchi-baekil-invitation-art.png`, no text) — a
pastel watercolor still life on warm hanji: a pastel rainbow rice cake tower
on a cake stand, a small pink hanbok jacket, a dish of white rice cakes,
peach blossoms in a white vase, a silk lucky pouch with tassel, a blank cream
invitation card with a thin gold border and a small brass bowl. Upper half is
blank hanji.

Guide panel: a Doljanchi invitation sample card, then two small cards — a
Baek-il invitation sample and a matching thank-you card — and a note. Every
letter is typeset here with Noto Serif/Sans CJK KR. Never mentions a price
or a sale. Never writes "dol" on its own (always Doljanchi).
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

ART = "promo/etsy/source/doljanchi-baekil-invitation-art.png"
OUT = "promo/etsy/pin-30-bilingual-doljanchi-baekil-invitation.png"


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

    # guide panel (semi-opaque cream card) — ends above the art (art starts y≈706)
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

    print("[pin30] header width checks")
    check("Doljanchi & Baek-il", f_h, 0.5)
    check("Invitation Cards", f_h, 0.5)
    check("돌잔치 · 백일 한영 초대장", f_kr, 1.2)
    check("DOLJANCHI FIRST BIRTHDAY · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL",
          f_cap, 1.4, 880)

    draw_tracked(d, (W / 2, 84), "Doljanchi & Baek-il", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Invitation Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "돌잔치 · 백일 한영 초대장", f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "DOLJANCHI FIRST BIRTHDAY · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL",
                 f_cap, MUTED, tracking=1.4)

    # ---- panel section A: Doljanchi invitation sample
    f_sec = font(SERIF, 21)
    check("돌잔치 초대장 · DOLJANCHI INVITATION", f_sec, 1.8, 800, "secA ")
    draw_tracked(d, (W / 2, 344), "돌잔치 초대장 · DOLJANCHI INVITATION", f_sec, GOLD, tracking=1.8)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([96, 372, 904, 538], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_lab = font(SANS, 10.5)
    f_title = font(SERIF, 27)
    f_sub = font(SERIF, 15)
    f_date = font(SERIF, 18)
    f_venue = font(SANS, 12.5)
    f_fam = font(SANS, 11.5)

    check("DOLJANCHI · FIRST BIRTHDAY · 돌잔치", f_lab, 1.5, 760, "lab    ")
    draw_tracked(d, (W / 2, 382), "DOLJANCHI · FIRST BIRTHDAY · 돌잔치", f_lab, GOLD, tracking=1.5)
    check("서윤의 첫 생일잔치에 초대합니다", f_title, 0.6, 760, "title  ")
    draw_tracked(d, (W / 2, 400), "서윤의 첫 생일잔치에 초대합니다", f_title, INK, tracking=0.6)
    check("Seoyun's Doljanchi — our daughter turns one", f_sub, 0.4, 760, "sub    ")
    draw_tracked(d, (W / 2, 437), "Seoyun's Doljanchi — our daughter turns one",
                 f_sub, MUTED, tracking=0.4)
    d.line([(250, 461), (750, 461)], fill=HAIR + (200,), width=1)
    check("2027.03.14 SUN · 11:30 AM", f_date, 0.8, 760, "date   ")
    draw_tracked(d, (W / 2, 466), "2027.03.14 SUN · 11:30 AM", f_date, INK, tracking=0.8)
    check("서울 한옥 하우스 · HANOK HOUSE, SEOUL", f_venue, 0.5, 760, "venue  ")
    draw_tracked(d, (W / 2, 492), "서울 한옥 하우스 · HANOK HOUSE, SEOUL", f_venue, MUTED, tracking=0.5)
    check("김지훈 · 이서연 · JIHOON KIM & SEOYEON LEE", f_fam, 0.6, 760, "family ")
    draw_tracked(d, (W / 2, 514), "김지훈 · 이서연 · JIHOON KIM & SEOYEON LEE",
                 f_fam, MUTED, tracking=0.6)

    # ---- panel section B: Baek-il invitation + thank-you card
    check("백일 초대장 · 감사 카드 · BAEK-IL & THANK-YOU", f_sec, 1.4, 800, "secB ")
    draw_tracked(d, (W / 2, 548), "백일 초대장 · 감사 카드 · BAEK-IL & THANK-YOU",
                 f_sec, GOLD, tracking=1.4)

    boxes = [(96, 586, 490, 656), (510, 586, 904, 656)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=14, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_blab = font(SANS, 10)
    f_b1 = font(SERIF, 18)
    f_b2 = font(SANS, 11)

    mini = [
        ("BAEK-IL · 100 DAYS · 백일", "하준의 백일을 초대합니다", "Hajun's 100th Day · 2027.02.20 SAT"),
        ("THANK-YOU CARD · 감사 카드", "함께해 주셔서 감사합니다", "Thank you for celebrating with us"),
    ]
    for i, (lab, line1, line2) in enumerate(mini):
        cx = (boxes[i][0] + boxes[i][2]) / 2
        check(lab, f_blab, 1.4, 360, "blab  ")
        check(line1, f_b1, 0.5, 360, "bline1")
        check(line2, f_b2, 0.4, 360, "bline2")
        draw_tracked(d, (cx, 594), lab, f_blab, GOLD, tracking=1.4)
        draw_tracked(d, (cx, 609), line1, f_b1, INK, tracking=0.5)
        draw_tracked(d, (cx, 636), line2, f_b2, MUTED, tracking=0.4)

    f_note = font(SANS, 11)
    check("Send your child's name, date and venue — we typeset Korean and English on print and digital cards.",
          f_note, 0.2, 800, "note ")
    draw_tracked(d, (W / 2, 664),
                 "Send your child's name, date and venue — we typeset Korean and English on print and digital cards.",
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
    check("Bilingual Doljanchi & Baek-il Invitation Cards", f_l1, 0.4, 860, "foot  ")
    check("DOLJANCHI · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Bilingual Doljanchi & Baek-il Invitation Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "DOLJANCHI · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb30.png")
    img.convert("RGB").crop((40, 330, 960, 720)).save("promo/etsy/source/_panelcrop30.png")
    img.convert("RGB").crop((0, 650, 1000, 810)).save("promo/etsy/source/_boundary30.png")


if __name__ == "__main__":
    main()
