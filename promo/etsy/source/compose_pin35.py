#!/usr/bin/env python3
"""Pinterest pin #35 (1000x1500, 2:3) — Korean Wedding Toast & Speech Cards.

Art: `images` CLI output (`wedding-toast-speech-art.png`, no text) — a pastel
watercolor still life on warm hanji: a wooden lectern with a blank folded speech
card, a vintage brass standing microphone, a celadon cup of barley tea, a gold
pen on an ivory napkin, two gold rings on a white dish, a porcelain vase of
white camellias and blush peonies and a blush silk ribbon. The upper part is
blank hanji (content begins at pin y≈656).

Guide panel: a sample host's welcome card (Korean + English) and three speaker
cards — host's welcome, congratulatory speech, couple's thanks — with who
speaks and how long. Every letter is typeset here with Noto Serif/Sans CJK KR.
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

ART = "promo/etsy/source/wedding-toast-speech-art.png"
OUT = "promo/etsy/pin-35-korean-wedding-toast-speech-cards.png"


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

    # guide panel — ends above the art (art content starts pin y≈656)
    px0, py0, px1, py1 = 62, 334, W - 62, 646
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

    print("[pin35] header width checks")
    check("Korean Wedding Toast", f_h, 0.5)
    check("& Speech Cards", f_h, 0.5)
    check("혼주 인사말 · 축사 — 결혼식 한영 인사 카드", f_kr, 1.2)
    check("HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE",
          f_cap, 1.3, 880)

    draw_tracked(d, (W / 2, 84), "Korean Wedding Toast", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "& Speech Cards", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "혼주 인사말 · 축사 — 결혼식 한영 인사 카드",
                 f_kr, INK, tracking=1.2)
    draw_tracked(d, (W / 2, 298),
                 "HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE",
                 f_cap, MUTED, tracking=1.3)

    # ---- panel section A: sample host's welcome card
    f_sec = font(SERIF, 20)
    check("혼주 인사말 샘플 · HOST'S WELCOME", f_sec, 1.8, 800, "secA ")
    draw_tracked(d, (W / 2, 340), "혼주 인사말 샘플 · HOST'S WELCOME",
                 f_sec, GOLD, tracking=1.8)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([88, 366, 912, 488], radius=16, fill=(253, 249, 241, 235),
                         outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_mlab = font(SANS, 10)
    f_mkr = font(SERIF, 15)
    f_men = font(SANS, 10.5)
    f_matt = font(SANS, 9.5)

    check("SAMPLE CARD · 혼주 인사말 · HOST'S WELCOME", f_mlab, 2.0, 760, "mlab  ")
    draw_tracked(d, (W / 2, 374), "SAMPLE CARD · 혼주 인사말 · HOST'S WELCOME",
                 f_mlab, GOLD, tracking=2.0)

    kr1 = "바쁘신 중에도 귀한 걸음 해 주신 여러분께 양가를 대표해 깊이 감사드립니다."
    kr2 = "두 사람이 서로 아끼며 살아가도록 따뜻한 눈으로 지켜봐 주십시오."
    en1 = "On behalf of both families, thank you for joining us on this happy day."
    en2 = "Please watch over the two of them as they begin their life together."
    att = "1–2 min · by the groom's or bride's father (or mother), for both families"

    check(kr1, f_mkr, 0.3, 780, "kr1   ")
    check(kr2, f_mkr, 0.3, 780, "kr2   ")
    check(en1, f_men, 0.2, 780, "en1   ")
    check(en2, f_men, 0.2, 780, "en2   ")
    check(att, f_matt, 0.2, 780, "att   ")

    draw_tracked(d, (W / 2, 392), kr1, f_mkr, INK, tracking=0.3)
    draw_tracked(d, (W / 2, 413), kr2, f_mkr, INK, tracking=0.3)
    draw_tracked(d, (W / 2, 439), en1, f_men, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 455), en2, f_men, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 472), att, f_matt, GOLD, tracking=0.2)

    d.line([(px0 + 40, 498), (px1 - 40, 498)], fill=HAIR + (200,), width=1)

    # ---- panel section B: three speaker cards
    check("결혼식 인사 3장 · WHO SPEAKS", f_sec, 1.8, 800, "secB ")
    draw_tracked(d, (W / 2, 502), "결혼식 인사 3장 · WHO SPEAKS",
                 f_sec, GOLD, tracking=1.8)

    boxes = [(84, 530, 353, 602), (367, 530, 636, 602), (650, 530, 919, 602)]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for b in boxes:
        ld.rounded_rectangle(list(b), radius=12, fill=(253, 249, 241, 235),
                             outline=HAIR + (190,), width=2)
    img.alpha_composite(layer)
    d = ImageDraw.Draw(img)

    f_pt = font(SERIF, 17)
    f_pe = font(SANS, 8.5)
    f_pk = font(SERIF, 10.5)
    f_pd = font(SANS, 8.5)

    cards = [
        ("혼주 인사말", "HOST'S WELCOME",
         "신랑 측·신부 측 아버지(어머니) · 1~2분", "Parents speak for both families"),
        ("축사", "CONGRATULATORY SPEECH",
         "어른·선배·친구 대표 · 2~3분", "An elder or friend gives a blessing"),
        ("신랑·신부 인사", "COUPLE'S THANKS",
         "두 사람이 함께 · 30초~1분", "Short thanks before the exit"),
    ]
    for i, (title, en, kr, desc) in enumerate(cards):
        x0, y0, x1, y1 = boxes[i]
        cx = (x0 + x1) / 2
        check(title, f_pt, 0.8, 256, "ptitle")
        check(en, f_pe, 1.2, 256, "pen   ")
        check(kr, f_pk, 0.2, 256, "pkr   ")
        check(desc, f_pd, 0.1, 256, "pdesc ")
        draw_tracked(d, (cx, y0 + 5), title, f_pt, INK, tracking=0.8)
        draw_tracked(d, (cx, y0 + 27), en, f_pe, GOLD, tracking=1.2)
        draw_tracked(d, (cx, y0 + 41), kr, f_pk, MUTED, tracking=0.2)
        draw_tracked(d, (cx, y0 + 56), desc, f_pd, MUTED, tracking=0.1)

    f_note = font(SANS, 10.5)
    f_notek = font(SERIF, 10.5)
    check("이름·호칭·인사말을 주시면 한글·영문 카드로 다시 조판합니다.", f_notek, 0.2, 800, "noteK ")
    check("Send your names, roles and lines — we typeset both cards in Korean and English.",
          f_note, 0.2, 830, "noteE ")
    draw_tracked(d, (W / 2, 607),
                 "이름·호칭·인사말을 주시면 한글·영문 카드로 다시 조판합니다.",
                 f_notek, MUTED, tracking=0.2)
    draw_tracked(d, (W / 2, 623),
                 "Send your names, roles and lines — we typeset both cards in Korean and English.",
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
    check("Korean Wedding Toast & Speech Cards", f_l1, 0.4, 860, "foot  ")
    check("HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE PDF",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Wedding Toast & Speech Cards",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb35.png")
    img.convert("RGB").crop((40, 326, 960, 660)).save("promo/etsy/source/_panelcrop35.png")
    img.convert("RGB").crop((0, 620, 1000, 760)).save("promo/etsy/source/_boundary35.png")


if __name__ == "__main__":
    main()
