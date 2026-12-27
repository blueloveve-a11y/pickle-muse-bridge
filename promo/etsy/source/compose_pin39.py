#!/usr/bin/env python3
"""Pinterest pin #39 (1000x1500, 2:3) — Korean Wedding Invitation & RSVP Wording.

Art: `images` CLI output (`korean-wedding-invitation-art.png`, no text) — a
pastel watercolor still life on warm hanji: a blank ivory invitation card with
a crimson and gold double border, a matching envelope with a red wax seal, a
crimson silk norigae tassel with a jade bead, a carved wooden seal stamp on a
red ink pad, a gold fountain pen, a white porcelain vase of white camellias
and red plum blossom, and a brass dish of jujubes and chestnuts. The upper half
is blank hanji (art content begins at pin y≈780).

Guide panel: a sample bilingual wedding invitation (names, Korean and English
invitation lines, date and venue) and a sample RSVP reply card (reply deadline,
attend / cannot attend check boxes, name and guest count), with a note that the
wording is a sample and is typeset to order. Every letter is typeset here with
Noto Serif/Sans CJK KR. Never mentions a price or a sale, never writes "dol"
alone, and never uses the word for funeral condolence money.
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

ART = "promo/etsy/source/korean-wedding-invitation-art.png"
OUT = "promo/etsy/pin-39-korean-wedding-invitation-rsvp-wording.png"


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


def card_box(img, box, radius=16, fill=None, outline=None, width=2, inner=True):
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


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel — ends well above the art (art content starts pin y≈757)
    px0, py0, px1, py1 = 62, 334, W - 62, 738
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

    print("[pin39] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Invitation & RSVP", f_h, 0.5)
    check("한영 청첩장 문구 · RSVP 회신 카드 가이드", f_kr, 1.2)
    check("INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Invitation & RSVP", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "한영 청첩장 문구 · RSVP 회신 카드 가이드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel: sample invitation wording
    f_sec = font(SERIF, 20)
    check("청첩장 문구 샘플 · INVITATION WORDING", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 344), "청첩장 문구 샘플 · INVITATION WORDING",
                 f_sec, GOLD, tracking=1.8)

    card_box(img, [82, 376, W - 82, 540], radius=18, fill=CARD + (255,), outline=GOLD + (180,))
    d = ImageDraw.Draw(img)
    f_a0 = font(SANS, 10.5)
    f_a1 = font(SERIF, 25)
    f_a2 = font(SERIF, 17)
    f_a3 = font(SANS, 11.5)
    f_a4 = font(SANS, 10.5)
    f_a5 = font(SERIF, 12)
    check("INVITATION · 청첩장", f_a0, 2.0, 700, "inv ")
    check("도윤 & 수아 · DOYUN & SUA", f_a1, 0.5, 760, "inv ")
    check("저희 두 사람이 하나가 되려 합니다", f_a2, 0.4, 760, "inv ")
    check("We're getting married — and we would love for you to be there.", f_a3, 0.3, 760, "inv ")
    check("2027.09.18 SAT 12:00 · 서울 한옥 하우스 · HANOK HOUSE, SEOUL", f_a4, 0.8, 760, "inv ")
    check("함께해 주시면 큰 기쁨이겠습니다 · It would be our joy to share the day with you.",
          f_a5, 0.3, 760, "inv ")
    draw_tracked(d, (W / 2, 386), "INVITATION · 청첩장", f_a0, GOLD, tracking=2.0)
    draw_tracked(d, (W / 2, 402), "도윤 & 수아 · DOYUN & SUA", f_a1, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 440), "저희 두 사람이 하나가 되려 합니다", f_a2, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 466),
                 "We're getting married — and we would love for you to be there.",
                 f_a3, MUTED, tracking=0.3)
    draw_tracked(d, (W / 2, 490),
                 "2027.09.18 SAT 12:00 · 서울 한옥 하우스 · HANOK HOUSE, SEOUL",
                 f_a4, GOLD, tracking=0.8)
    draw_tracked(d, (W / 2, 514),
                 "함께해 주시면 큰 기쁨이겠습니다 · It would be our joy to share the day with you.",
                 f_a5, MUTED, tracking=0.3)

    # ---- panel: sample RSVP reply card
    check("RSVP 회신 카드 샘플 · RSVP CARD", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 548), "RSVP 회신 카드 샘플 · RSVP CARD",
                 f_sec, GOLD, tracking=1.8)

    card_box(img, [82, 580, W - 82, 692], radius=18, fill=CARD + (255,), outline=GOLD + (180,))
    d = ImageDraw.Draw(img)
    f_r0 = font(SANS, 10.5)
    f_r1 = font(SERIF, 17)
    f_r2 = font(SANS, 11.5)
    f_r3 = font(SANS, 11)
    f_r4 = font(SANS, 10)
    check("RSVP · 회신", f_r0, 2.0, 700, "rsvp ")
    check("참석 여부를 9월 4일까지 알려 주세요", f_r1, 0.4, 760, "rsvp ")
    check("Kindly reply by September 4", f_r2, 0.3, 760, "rsvp ")
    check("□ 참석합니다 Yes, I'll be there      □ 참석이 어렵습니다 Sorry, I can't make it",
          f_r3, 0.3, 780, "rsvp ")
    check("성함 Name ______________   ·   동반 인원 Guests __________", f_r4, 0.4, 780, "rsvp ")
    draw_tracked(d, (W / 2, 588), "RSVP · 회신", f_r0, GOLD, tracking=2.0)
    draw_tracked(d, (W / 2, 603), "참석 여부를 9월 4일까지 알려 주세요", f_r1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 628), "Kindly reply by September 4", f_r2, MUTED, tracking=0.3)
    draw_tracked(d, (W / 2, 650),
                 "□ 참석합니다 Yes, I'll be there      □ 참석이 어렵습니다 Sorry, I can't make it",
                 f_r3, INK, tracking=0.3)
    draw_tracked(d, (W / 2, 670),
                 "성함 Name ______________   ·   동반 인원 Guests __________",
                 f_r4, MUTED, tracking=0.4)

    # notes inside the panel bottom
    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("문구는 예시입니다 — 이름·날짜·장소를 주시면 한글·영문으로 다시 조판합니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Sample wording — send your names, date and venue and we typeset both languages for you.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 702),
                 "문구는 예시입니다 — 이름·날짜·장소를 주시면 한글·영문으로 다시 조판합니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 718),
                 "Sample wording — send your names, date and venue and we typeset both languages for you.",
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
    check("Korean Wedding Invitation & RSVP Wording Guide", f_l1, 0.4, 860, "foot  ")
    check("INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Invitation & RSVP Wording Guide",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb39.png")
    img.convert("RGB").crop((40, 326, 960, 770)).save("promo/etsy/source/_panelcrop39.png")
    img.convert("RGB").crop((0, 730, 1000, 880)).save("promo/etsy/source/_boundary39.png")


if __name__ == "__main__":
    main()
