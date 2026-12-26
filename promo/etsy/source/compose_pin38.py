#!/usr/bin/env python3
"""Pinterest pin #38 (1000x1500, 2:3) — Korean Wedding Guest Book Sign & Advice Cards.

Art: `images` CLI output (`wedding-guest-book-art.png`, no text) — a pastel
watercolor still life on warm hanji: an open blank guest book with a gold pen,
a small wooden tray of blank cream advice cards, a blush silk ribbon, a white
porcelain vase of white camellias and pale blush peonies, and a brass dish of
jujubes and chestnuts. The upper half is blank hanji (art content begins at pin
y≈805).

Guide panel: a sample guest book sign (GUEST BOOK · 방명록) and three sample
advice cards — a congratulation, a piece of advice for life and a wish for the
first ten years — each in Korean and English. Every letter is typeset here with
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

ART = "promo/etsy/source/wedding-guest-book-art.png"
OUT = "promo/etsy/pin-38-korean-wedding-guest-book-advice-cards.png"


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

    # guide panel — ends well above the art (art content starts pin y≈805)
    px0, py0, px1, py1 = 62, 334, W - 62, 722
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

    print("[pin38] header width checks")
    check("Korean Wedding", f_h, 0.5)
    check("Guest Book & Advice Cards", f_h, 0.5)
    check("결혼식 방명록 사인 · 축하 메시지 카드 — 한영", f_kr, 1.2)
    check("GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE", f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Guest Book & Advice Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "결혼식 방명록 사인 · 축하 메시지 카드 — 한영",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel: sample guest book sign
    f_sec = font(SERIF, 20)
    check("방명록 사인 샘플 · GUEST BOOK SIGN", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 344), "방명록 사인 샘플 · GUEST BOOK SIGN",
                 f_sec, GOLD, tracking=1.8)

    card_box(img, [82, 376, W - 82, 492], radius=18, fill=CARD + (255,), outline=GOLD + (180,))
    d = ImageDraw.Draw(img)
    f_s0 = font(SANS, 10.5)
    f_s1 = font(SERIF, 26)
    f_s2 = font(SANS, 14)
    f_s3 = font(SANS, 10.5)
    check("GUEST BOOK · 방명록", f_s0, 2.0, 700, "sign  ")
    check("신랑 신부에게 축하의 한마디를 남겨 주세요", f_s1, 0.4, 760, "sign  ")
    check("Leave a wish for the bride and groom", f_s2, 0.4, 760, "sign  ")
    check("하린 & 준호 · HARIN & JUNHO · 2027.06.05", f_s3, 1.2, 760, "sign  ")
    draw_tracked(d, (W / 2, 386), "GUEST BOOK · 방명록", f_s0, GOLD, tracking=2.0)
    draw_tracked(d, (W / 2, 408), "신랑 신부에게 축하의 한마디를 남겨 주세요",
                 f_s1, INK, tracking=0.4, stroke=1)
    draw_tracked(d, (W / 2, 448), "Leave a wish for the bride and groom",
                 f_s2, MUTED, tracking=0.4)
    draw_tracked(d, (W / 2, 470), "하린 & 준호 · HARIN & JUNHO · 2027.06.05",
                 f_s3, GOLD, tracking=1.2)

    # ---- panel: three sample advice cards
    check("축하 메시지 카드 샘플 · ADVICE CARDS", f_sec, 1.8, 800, "sec ")
    draw_tracked(d, (W / 2, 502), "축하 메시지 카드 샘플 · ADVICE CARDS",
                 f_sec, GOLD, tracking=1.8)

    cards = [
        ("FOR THE COUPLE", "신랑·신부에게",
         ["결혼을 진심으로 축하해요!", "늘 서로의 편이 되어 주세요."],
         ["Congratulations on your wedding —", "always be on each other's side."]),
        ("ADVICE FOR LIFE", "평생의 덕담",
         ["다투어도 그날 안에 꼭 안아 주세요.", "서로의 말을 먼저 들어 주세요."],
         ["When you argue, make up the same day —", "listen to each other first."]),
        ("FOR THE FIRST TEN YEARS", "첫 10년을 위한 한마디",
         ["웃는 날이 더 많기를 빌어요.", "작은 것에도 함께 감사해요."],
         ["May you laugh more than you cry —", "and stay thankful for the small things."]),
    ]
    f_c0 = font(SANS, 8.5)
    f_c1 = font(SERIF, 15.5)
    f_c2 = font(SERIF, 11.5)
    f_c3 = font(SANS, 9.5)
    xs = [82, 366, 650]
    cw = 268
    cy0, cy1 = 536, 668
    for i, (caps, title, krl, enl) in enumerate(cards):
        x = xs[i]
        card_box(img, [x, cy0, x + cw, cy1], radius=14, fill=CARD + (255,), outline=GOLD + (170,))
        d = ImageDraw.Draw(img)
        cx = x + cw / 2
        check(caps, f_c0, 1.4, cw - 26, f"c{i} ")
        check(title, f_c1, 0.4, cw - 26, f"c{i} ")
        for k in krl:
            check(k, f_c2, 0.2, cw - 24, f"c{i} ")
        for e in enl:
            check(e, f_c3, 0.2, cw - 24, f"c{i} ")
        draw_tracked(d, (cx, cy0 + 13), caps, f_c0, GOLD, tracking=1.4)
        draw_tracked(d, (cx, cy0 + 28), title, f_c1, INK, tracking=0.4, stroke=1)
        draw_tracked(d, (cx, cy0 + 58), krl[0], f_c2, INK, tracking=0.2)
        draw_tracked(d, (cx, cy0 + 75), krl[1], f_c2, INK, tracking=0.2)
        draw_tracked(d, (cx, cy0 + 96), enl[0], f_c3, MUTED, tracking=0.2)
        draw_tracked(d, (cx, cy0 + 110), enl[1], f_c3, MUTED, tracking=0.2)

    f_note = font(SANS, 10)
    f_notek = font(SERIF, 10.5)
    check("이름·날짜·문구를 주시면 한글·영문으로 다시 조판합니다.",
          f_notek, 0.2, 800, "noteK ")
    check("Send your names, date and message — we typeset both cards in Korean and English.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 682),
                 "이름·날짜·문구를 주시면 한글·영문으로 다시 조판합니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 698),
                 "Send your names, date and message — we typeset both cards in Korean and English.",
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
    check("Korean Wedding Guest Book Sign & Advice Cards", f_l1, 0.4, 860, "foot  ")
    check("GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Guest Book Sign & Advice Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb38.png")
    img.convert("RGB").crop((40, 326, 960, 732)).save("promo/etsy/source/_panelcrop38.png")
    img.convert("RGB").crop((0, 730, 1000, 880)).save("promo/etsy/source/_boundary38.png")


if __name__ == "__main__":
    main()
