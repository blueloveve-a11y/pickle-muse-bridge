#!/usr/bin/env python3
"""Pinterest pin #34 (1000x1500, 2:3) — Korean Sanggyeonrye Guide & Place Cards.

Art: `images` CLI output (`korean-sanggyeonrye-art.png`, no text) — a pastel
watercolor still life on warm hanji: a quiet private dining room with a paper
screen, a round wooden table holding a blank cream menu card, two blank folded
place cards with crimson ribbons, a celadon tea set, a brass plate of yakgwa and
hangwa, a crimson silk bojagi gift box and a white porcelain vase of white
camellias and pine. The upper part is blank hanji (content begins at pin y≈644).

Guide panel: the four steps of the sanggyeonrye and two bilingual place cards
(groom's side, bride's side), then a note on the custom. Every letter is typeset
here with Noto Serif/Sans CJK KR. Never mentions a price or a sale, never writes
"dol" alone, and does not mention paebaek.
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

ART = "promo/etsy/source/korean-sanggyeonrye-art.png"
OUT = "promo/etsy/pin-34-korean-sanggyeonrye-guide-place-cards.png"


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

    # guide panel — ends above the art (art content starts pin y≈644)
    px0, py0, px1, py1 = 62, 334, W - 62, 628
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

    print("[pin34] header width checks")
    check("Korean Sanggyeonrye", f_h, 0.5)
    check("Guide & Place Cards", f_h, 0.5)
    check("상견례 — 양가 가족 첫 만남 · 한영 진행 안내 · 자리 카드", f_kr, 1.2)
    check("SANGGYEONRYE · THE FIRST FAMILY MEETING · PLACE CARDS · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Korean Sanggyeonrye", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Guide & Place Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "상견례 — 양가 가족 첫 만남 · 한영 진행 안내 · 자리 카드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "SANGGYEONRYE · THE FIRST FAMILY MEETING · PLACE CARDS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel section A: four steps
    f_sec = font(SERIF, 20)
    check("상견례 진행 4단계 · HOW IT GOES", f_sec, 1.8, 800, "secA ")
    draw_tracked(d, (W / 2, 340), "상견례 진행 4단계 · HOW IT GOES",
                 f_sec, GOLD, tracking=1.8)

    f_idx = font(SANS, 13)
    f_en = font(SERIF, 19)
    f_kr2 = font(SERIF, 13.5)
    f_desc = font(SANS, 10.5)

    steps = [
        ("Greet", "인사", "Greet one another standing as both families arrive."),
        ("Introduce", "가족 소개", "Each of you introduces your own family."),
        ("Sit & Dine", "식사", "Parents face each other; each of you sits beside your own parents."),
        ("Close", "마무리", "Share big-picture wedding plans, then say goodbye together."),
    ]
    cols_x = [92, 500]
    rows_y = [368, 424]
    for i, (en, kr, desc) in enumerate(steps):
        col, row = i % 2, i // 2
        x = cols_x[col]
        y = rows_y[row]
        check(en, f_en, 0.2, 350, "step    ")
        check(kr, f_kr2, 0.2, 360, "stepkr  ")
        check(desc, f_desc, 0.2, 370, "stepdesc")
        draw_tracked(d, (x, y + 4), f"0{i + 1}", f_idx, GOLD, tracking=1.0, center=False)
        draw_tracked(d, (x + 34, y - 2), en, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (x + 34, y + 24), kr, f_kr2, MUTED, tracking=0.2, center=False)
        draw_tracked(d, (x + 34, y + 43), desc, f_desc, MUTED, tracking=0.2, center=False)

    d.line([(px0 + 40, 486), (px1 - 40, 486)], fill=HAIR + (200,), width=1)

    # ---- panel section B: two place cards
    check("양가 자리 카드 샘플 · PLACE CARDS", f_sec, 1.8, 800, "secB ")
    draw_tracked(d, (W / 2, 490), "양가 자리 카드 샘플 · PLACE CARDS",
                 f_sec, GOLD, tracking=1.8)

    boxes = [(96, 518, 488, 582), (512, 518, 904, 582)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=12, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_pt = font(SERIF, 17)
    f_pk = font(SERIF, 13)
    f_pe = font(SANS, 9)

    cards = [
        ("신랑 측 · GROOM'S SIDE", "아버님 · 어머님 · 예비신랑", "FATHER · MOTHER · GROOM"),
        ("신부 측 · BRIDE'S SIDE", "아버님 · 어머님 · 예비신부", "FATHER · MOTHER · BRIDE"),
    ]
    for i, (title, kr, en) in enumerate(cards):
        x0, y0, x1, y1 = boxes[i]
        cx = (x0 + x1) / 2
        check(title, f_pt, 1.0, 360, "ptitle")
        check(kr, f_pk, 0.4, 360, "pkr   ")
        check(en, f_pe, 1.0, 360, "pen   ")
        draw_tracked(d, (cx, y0 + 7), title, f_pt, INK, tracking=1.0)
        draw_tracked(d, (cx, y0 + 31), kr, f_pk, MUTED, tracking=0.4)
        draw_tracked(d, (cx, y0 + 50), en, f_pe, GOLD, tracking=1.0)

    f_note = font(SANS, 10.5)
    check("관례상 장소는 신랑 측, 날짜는 신부 측이 정하지만 요즘은 양가가 함께 조율합니다.",
          f_note, 0.2, 800, "noteK ")
    check("By custom the groom's side picks the venue and the bride's side the date — today most families plan together.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 590),
                 "관례상 장소는 신랑 측, 날짜는 신부 측이 정하지만 요즘은 양가가 함께 조율합니다.",
                 f_note, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 606),
                 "By custom the groom's side picks the venue and the bride's side the date — today most families plan together.",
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
    check("Korean Sanggyeonrye — First Meeting Guide & Place Cards", f_l1, 0.4, 860, "foot  ")
    check("FOUR STEPS · PLACE CARDS · FAMILY INTRODUCTION · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Sanggyeonrye — First Meeting Guide & Place Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "FOUR STEPS · PLACE CARDS · FAMILY INTRODUCTION · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb34.png")
    img.convert("RGB").crop((40, 326, 960, 648)).save("promo/etsy/source/_panelcrop34.png")
    img.convert("RGB").crop((0, 600, 1000, 740)).save("promo/etsy/source/_boundary34.png")


if __name__ == "__main__":
    main()
