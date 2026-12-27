#!/usr/bin/env python3
"""Pinterest pin #41 (1000x1500, 2:3) — Korean Wedding Ham & Yedan Checklist.

Art: `images` CLI output (`korean-wedding-ham-yedan-art.png`, no text) — a
pastel watercolor still life on warm hanji: a dark lacquered ham chest wrapped
in crimson silk cloth with a cream cord and tassel, a neat stack of folded
silk yedan fabric bolts in crimson, sage and indigo tied with a gold cord, a
blank cream card with a thin gold border on a small wooden easel, a gold pen,
a brass dish of jujubes and chestnuts, and a white porcelain vase of white
camellias and pine sprigs. The upper half is blank hanji (art content begins
at pin y≈778).

Guide panel: a two-card bilingual checklist — 01 함 HAM (groom's family →
bride's family: wedding letter, silk fabric, bride's gifts; 1–4 weeks before,
traditionally the day before) and 02 예단 YEDAN (bride's family → groom's
family: gifts, gift money, letter; 1–2 months before), with a note that
today yedan usually goes first and that order, items and timing differ by
family. Every letter is typeset here with Noto Serif/Sans CJK KR. Never
mentions a price or a sale, never writes "dol" alone, and never uses the
word for funeral condolence money.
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
CARD = (253, 249, 240)
BODY_FILL = (252, 246, 233)

ART = "promo/etsy/source/korean-wedding-ham-yedan-art.png"
OUT = "promo/etsy/pin-41-korean-wedding-ham-yedan-checklist.png"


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


def card_box(img, box, radius=18, fill=None, outline=None, width=2, inner=True):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    if fill is not None:
        ld.rounded_rectangle(box, radius=radius, fill=fill)
    if outline is not None:
        ld.rounded_rectangle(box, radius=radius, outline=outline, width=width)
    if inner:
        x0, y0, x1, y1 = box
        ld.rounded_rectangle([x0 + 5, y0 + 5, x1 - 5, y1 - 5], radius=max(4, radius - 4),
                             outline=HAIR + (130,), width=1)
    img.alpha_composite(layer)


def direction_pill(img, box, kr, en, f_kr, f_en):
    """Deep red pill showing the direction of a gift (who sends to whom)."""
    pill(img, box, DEEP_RED + (255,), radius=14)
    d = ImageDraw.Draw(img)
    cx = (box[0] + box[2]) / 2
    check(kr, f_kr, 0.8, box[2] - box[0] - 24, "dirK ")
    check(en, f_en, 0.9, box[2] - box[0] - 24, "dirE ")
    draw_tracked(d, (cx, box[1] + 4), kr, f_kr, CREAM_TXT, tracking=0.8)
    draw_tracked(d, (cx, box[1] + 25), en, f_en, (244, 226, 198), tracking=0.9)


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel — ends well above the art (art content starts pin y≈778)
    px0, py0, px1, py1 = 62, 334, W - 62, 748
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

    print("[pin41] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Ham & Yedan Checklist", f_h, 0.5)
    check("함 · 예단 한영 체크리스트 — 누가 누구에게 보내는 예물", f_kr, 1.2)
    check("HAM · YEDAN · WHO GIVES WHOM · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.2, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Ham & Yedan Checklist", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "함 · 예단 한영 체크리스트 — 누가 누구에게 보내는 예물",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "HAM · YEDAN · WHO GIVES WHOM · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.2)

    # ---- panel heading
    f_sec = font(SERIF, 19.5)
    check("함 · 예단 한영 체크리스트 · HAM & YEDAN CHECKLIST", f_sec, 1.6, 800, "sec ")
    draw_tracked(d, (W / 2, 341), "함 · 예단 한영 체크리스트 · HAM & YEDAN CHECKLIST",
                 f_sec, GOLD, tracking=1.6)

    f_num = font(SERIF, 20)
    f_title = font(SERIF, 28)
    f_rom = font(SANS, 10.5)
    f_kdef = font(SERIF, 15)
    f_edef = font(SANS, 11)
    f_chk = font(SERIF, 12.5)
    f_when = font(SERIF, 12.5)
    f_dir_k = font(SERIF, 16.5)
    f_dir_e = font(SANS, 8.2)

    cards = [
        dict(
            box=[84, 374, 916, 532],
            num="01", kr="함", rom="HAM",
            dir_kr="신랑 측 → 신부 측",
            dir_en="FROM THE GROOM'S FAMILY TO THE BRIDE'S FAMILY",
            kdef="신랑 집이 신부 집으로 보내는 예물 상자 — 함진객이 메고 갑니다",
            edef="The gift chest the groom's family sends to the bride's family — a friend carries it in.",
            chk="□ 혼서지 · wedding letter      □ 채단 · silk fabric      □ 신부 예물 · bride's gifts",
            when="보내는 때 · 예식 1~4주 전 (전통적으로는 예식 전날) — 1–4 weeks before",
        ),
        dict(
            box=[84, 540, 916, 698],
            num="02", kr="예단", rom="YEDAN",
            dir_kr="신부 측 → 신랑 측",
            dir_en="FROM THE BRIDE'S FAMILY TO THE GROOM'S FAMILY",
            kdef="신부 집이 신랑 집으로 보내는 예물 — 현물 예단 · 예단비 · 예단 편지",
            edef="Gifts the bride's family sends to the groom's family — keepsake gifts, gift money and a letter.",
            chk="□ 현물 예단 (침구·반상기 등)      □ 예단비      □ 예단 편지",
            when="보내는 때 · 예식 1~2개월 전 — 1–2 months before the wedding",
        ),
    ]

    for c in cards:
        x0, y0, x1, y1 = c["box"]
        # direction pill sits at the top-right of the card
        pbox = [x1 - 340, y0 + 10, x1 - 14, y0 + 48]
        card_box(img, c["box"], radius=18, fill=CARD + (255,), outline=GOLD + (180,))
        direction_pill(img, pbox, c["dir_kr"], c["dir_en"], f_dir_k, f_dir_e)
        d = ImageDraw.Draw(img)

        wnum = check(c["num"], f_num, 0.5, 60, "num   ")
        wtitle = check(c["kr"], f_title, 0.5, 160, "title ")
        wrom = check(c["rom"], f_rom, 1.0, 200, "rom   ")
        assert wnum + 8 + wtitle + 12 + wrom <= 470, f"head too wide: {c['kr']}"
        check(c["kdef"], f_kdef, 0.2, 760, "kdef  ")
        check(c["edef"], f_edef, 0.1, 760, "edef  ")
        check(c["chk"], f_chk, 0.2, 760, "chk   ")
        check(c["when"], f_when, 0.2, 760, "when  ")

        draw_tracked(d, (104, y0 + 14), c["num"], f_num, GOLD, tracking=0.5, center=False)
        draw_tracked(d, (104 + wnum + 8, y0 + 8), c["kr"], f_title, INK,
                     tracking=0.5, center=False, stroke=1)
        draw_tracked(d, (104 + wnum + 8 + wtitle + 12, y0 + 28), c["rom"], f_rom, GOLD,
                     tracking=1.0, center=False)

        draw_tracked(d, (104, y0 + 60), c["kdef"], f_kdef, INK, tracking=0.2, center=False)
        draw_tracked(d, (104, y0 + 84), c["edef"], f_edef, MUTED, tracking=0.1, center=False)
        draw_tracked(d, (104, y0 + 108), c["chk"], f_chk, INK, tracking=0.2, center=False)
        draw_tracked(d, (104, y0 + 132), c["when"], f_when, GOLD, tracking=0.2, center=False)

    # notes inside the panel bottom
    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("오늘날에는 예단을 먼저 보내고 함을 뒤에 보냅니다 · 순서·품목·시기는 지역과 집안에 따라 다릅니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Today yedan is usually sent first, then ham — order, items and timing differ by family.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 706),
                 "오늘날에는 예단을 먼저 보내고 함을 뒤에 보냅니다 · 순서·품목·시기는 지역과 집안에 따라 다릅니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 722),
                 "Today yedan is usually sent first, then ham — order, items and timing differ by family.",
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
    check("Korean Wedding Ham & Yedan Checklist", f_l1, 0.4, 860, "foot  ")
    check("HAM · YEDAN · GIFT DIRECTIONS · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.1, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Ham & Yedan Checklist",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "HAM · YEDAN · GIFT DIRECTIONS · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.1)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb41.png")
    img.convert("RGB").crop((40, 326, 960, 760)).save("promo/etsy/source/_panelcrop41.png")
    img.convert("RGB").crop((0, 730, 1000, 880)).save("promo/etsy/source/_boundary41.png")


if __name__ == "__main__":
    main()
