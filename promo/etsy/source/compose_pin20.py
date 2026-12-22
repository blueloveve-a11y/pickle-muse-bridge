#!/usr/bin/env python3
"""Pinterest pin #20 (1000x1500, 2:3) — Baek-il (100 Days) Family Table Checklist.

Art: `images` CLI output (`baekil-100days-table-art.png`, no text) — pastel
editorial still life on warm hanji: a blank ivory tent card with a gold border
on a dark wood tray, a white bowl, a plate of snow-white and red-bean rice
cakes, a pink camellia, a pine sprig and a navy silk bojagi tied with gold
ribbon. Upper half of the art is blank hanji for the title + checklist panel.

The blank card face is typeset with a bilingual baek-il sample warped onto the
gold border (perspective), like pins #16 and #18. Every other letter is set
with Noto Serif/Sans CJK KR. Palette: hanji cream, navy and gold.
Never writes `dol` alone and never mentions a price.
"""
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1000, 1500
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

INK = (43, 40, 37)
GOLD = (156, 120, 55)
HAIR = (188, 158, 104)
MUTED = (112, 90, 60)
NAVY = (30, 46, 80)
CREAM_TXT = (250, 243, 228)
CREAM = (247, 240, 227)
PANEL = (250, 244, 232)
CARD_INK = (62, 54, 46)

ART = "promo/etsy/source/baekil-100days-table-art.png"
OUT = "promo/etsy/pin-20-baekil-100days-checklist.png"

ART_W = 864
SCALE = W / ART_W         # 1.1574
YOFF = H - round(1152 * SCALE)   # 167

# gold inner border of the blank tent card, measured in ART pixel coords (TL, TR, BR, BL)
QUAD_ART = [(150, 661), (436, 623), (469, 829), (181, 888)]


def art_to_pin(p):
    x, y = p
    return (x * SCALE, y * SCALE + YOFF)


QUAD = [art_to_pin(p) for p in QUAD_ART]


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


def build_bg():
    art = Image.open(ART).convert("RGB")
    aw, ah = art.size
    print("art size", aw, ah)
    sh = round(ah * W / aw)          # 1333
    scaled = art.resize((W, sh), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), CREAM)
    canvas.paste(scaled, (0, H - sh))
    strip = scaled.crop((0, 0, W, H - sh)).transpose(Image.FLIP_TOP_BOTTOM)
    canvas.paste(strip, (0, 0))
    return canvas


def veil_top(img, plateau=306, bottom=470, alpha=210):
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


def card_face_text():
    """Bilingual baek-il 100-days table-card sample for the blank tent card."""
    cw, ch = 620, 500
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    cx = cw / 2

    f_top = font(SANS, 19)
    f_h = font(SERIF, 46)
    f_kr = font(SERIF, 27)
    f_en = font(SERIF, 20)
    f_fam = font(SERIF, 23)
    f_fam_en = font(SANS, 15)

    print("[pin20] card face width checks")
    check("BAEK-IL · 100 DAYS", f_top, 2.6, 540, "card  ")
    check("100일을 축하해요", f_h, 1.0, 540, "card  ")
    check("사랑하는 우리 아기", f_kr, 0.8, 540, "card  ")
    check("100 days of you, and every day after", f_en, 0.2, 540, "card  ")
    check("엄마 · 아빠가", f_fam, 0.6, 540, "card  ")
    check("with love, from Mom and Dad", f_fam_en, 0.3, 540, "card  ")

    draw_tracked(d, (cx, 58), "BAEK-IL · 100 DAYS", f_top, GOLD, tracking=2.6)
    draw_tracked(d, (cx, 98), "100일을 축하해요", f_h, CARD_INK, tracking=1.0, stroke=1)
    d.line([(cx - 50, 174), (cx + 50, 174)], fill=GOLD + (210,), width=2)

    draw_tracked(d, (cx, 192), "사랑하는 우리 아기", f_kr, CARD_INK, tracking=0.8)
    draw_tracked(d, (cx, 240), "100 days of you, and every day after", f_en, MUTED, tracking=0.2)

    d.line([(cx - 50, 288), (cx + 50, 288)], fill=GOLD + (210,), width=2)
    draw_tracked(d, (cx, 304), "엄마 · 아빠가", f_fam, CARD_INK, tracking=0.6)
    draw_tracked(d, (cx, 348), "with love, from Mom and Dad", f_fam_en, MUTED, tracking=0.3)
    return canvas


def warp_card_text(img):
    src = card_face_text()
    sw, sh = src.size
    src_pts = np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]])

    cx = sum(p[0] for p in QUAD) / 4
    cy = sum(p[1] for p in QUAD) / 4
    dst_pts = np.float32([[cx + (x - cx) * 0.86, cy + (y - cy) * 0.86] for x, y in QUAD])

    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped = cv2.warpPerspective(np.array(src), M, (W, H), flags=cv2.INTER_LANCZOS4,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    layer = Image.fromarray(warped).filter(ImageFilter.GaussianBlur(0.3))
    img.alpha_composite(layer)


def draw_diamond(d, x, y, r, color):
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color)


def draw_checkbox(d, x, y, checked):
    d.rounded_rectangle([x, y, x + 22, y + 22], radius=4,
                        fill=(253, 250, 243, 255), outline=GOLD + (255,), width=2)
    if checked:
        d.line([(x + 5, y + 12), (x + 10, y + 17), (x + 18, y + 6)],
               fill=NAVY + (255,), width=3, joint="curve")


def main():
    print("QUAD (pin px):", [(round(x, 1), round(y, 1)) for x, y in QUAD])
    img = build_bg().convert("RGBA")

    warp_card_text(img)
    veil_top(img, plateau=306, bottom=470, alpha=210)
    fade_layer(img, 1160, 1215)

    # checklist panel
    px0, py0, px1, py1 = 62, 342, W - 62, 806
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([px0, py0, px1, py1], radius=26, fill=PANEL + (240,),
                         outline=GOLD + (200,), width=2)
    ld.rounded_rectangle([px0 + 9, py0 + 9, px1 - 9, py1 - 9], radius=19,
                         outline=HAIR + (150,), width=1)
    img.alpha_composite(layer)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 64)
    f_kr = font(SERIF, 30)
    f_cap = font(SANS, 13)

    print("[pin20] header width checks")
    check("Baek-il · 100 Days", f_h, 0.5)
    check("Checklist & Table Card", f_h, 0.5)
    check("백일 가족 모임 · 한영 준비 체크리스트 · 테이블 카드", f_kr, 1.3)
    check("100 DAYS CELEBRATION · KOREAN + ENGLISH · NO CANVA", f_cap, 1.8, 880)

    draw_tracked(d, (W / 2, 88), "Baek-il · 100 Days", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 160), "Checklist & Table Card", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "백일 가족 모임 · 한영 준비 체크리스트 · 테이블 카드",
                 f_kr, INK, tracking=1.3)
    draw_tracked(d, (W / 2, 298), "100 DAYS CELEBRATION · KOREAN + ENGLISH · NO CANVA",
                 f_cap, MUTED, tracking=1.8)

    f_sec = font(SANS, 13)
    f_en = font(SERIF, 19)
    f_krline = font(SERIF, 13)

    groups = [
        ("D-60 · 두 달 전 · PLAN AHEAD", 356, [
            ("Book the baek-il table (baekilsang) or plan a home table.",
             "백일상 예약하거나 집에서 상 차리기", True),
            ("Order rice cakes to share — baekseolgi and red bean cakes.",
             "나눌 떡 주문 — 백설기 · 수수팥떡", False),
        ]),
        ("D-14 · 2주 전 · TWO WEEKS BEFORE", 498, [
            ("Send the 100-day card in Korean and English.",
             "한영 백일 카드 · 초대장 보내기", True),
            ("Typeset one table card with the baby's name and the date.",
             "아기 이름 · 날짜로 한영 테이블 카드", False),
        ]),
        ("D-DAY · 백일 당일 · THE DAY", 640, [
            ("Place the table card where both families can read it.",
             "양가가 함께 읽도록 테이블 카드 놓기", True),
            ("Photo with the card, then share out the rice cakes.",
             "카드와 사진 남기고 떡 나눠 주기", False),
        ]),
    ]

    print("[pin20] checklist width checks")
    for header, hy, items in groups:
        draw_diamond(d, 88, hy + 8, 4, GOLD + (255,))
        w = draw_tracked(d, (102, hy), header, f_sec, GOLD, tracking=1.6, center=False)
        d.line([(102 + w + 16, hy + 9), (px1 - 40, hy + 9)], fill=HAIR + (170,), width=1)
        for j, (en, kr, done) in enumerate(items):
            ey = hy + 30 + j * 52
            draw_checkbox(d, 92, ey + 2, done)
            check(en, f_en, 0.2, 740, "item  ")
            check(kr, f_krline, 0.3, 740, "itemkr")
            draw_tracked(d, (132, ey), en, f_en, INK, tracking=0.2, center=False)
            draw_tracked(d, (132, ey + 26), kr, f_krline, MUTED, tracking=0.3, center=False)

    f_note = font(SANS, 12)
    check("100 days, one table — Korean and English read side by side.", f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 778), "100 days, one table — Korean and English read side by side.",
                 f_note, MUTED, tracking=0.4)

    # badge + footer
    pill(img, [70, 1218, W - 70, 1282], NAVY + (255,), radius=32)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("NO CANVA · WE TYPESET IT FOR YOU", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1236), "NO CANVA · WE TYPESET IT FOR YOU", f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 25)
    f_l2 = font(SANS, 13)
    f_l3 = font(SANS, 14)
    check("Baek-il 100 Days Table Card & Bilingual Checklist", f_l1, 0.4, 860, "foot  ")
    check("5×7 TABLE CARD · A4 · 100-DAY CARD · PRINTABLE PDF", f_l2, 1.5, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Baek-il 100 Days Table Card & Bilingual Checklist", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332), "5×7 TABLE CARD · A4 · 100-DAY CARD · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.5)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb20.png")
    img.convert("RGB").crop((180, 850, 620, 1250)).save("promo/etsy/source/_cardcrop20.png")


if __name__ == "__main__":
    main()
