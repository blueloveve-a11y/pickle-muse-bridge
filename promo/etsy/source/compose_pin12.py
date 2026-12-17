#!/usr/bin/env python3
"""Pinterest pin #12 (1000x1500, 2:3) — Baek-il & Doljanchi bilingual prep checklist.

Everything is drawn with Pillow + Noto Serif/Sans CJK KR: no generated art, so no
Korean can break and the checkboxes stay crisp. Composition is deliberately a
vertical timeline checklist (pin #10 was a 2x4 icon grid, pin #4 a watercolour
scene) so the board does not repeat itself.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
PAPER = (249, 243, 231)

OUT = "promo/etsy/pinterest-baekil-doljanchi-checklist-pin.png"

GROUPS = [
    ("8–10 WEEKS BEFORE · 두 달 전부터", [
        ("Set the date, the venue, and who is coming.", "날짜 · 장소 · 초대할 사람 정하기", True),
        ("Book the baek-il sang or the doljanchi table.", "백일상 · 돌상 예약하기", True),
        ("Order hanbok for the baby and the grandparents.", "아기 · 조부모 한복 준비하기", False),
    ]),
    ("3–4 WEEKS BEFORE · 한 달 전부터", [
        ("Pick the doljabi items for the tray.", "돌잡이 물건 정하기", True),
        ("Print the invitation and welcome sign in two languages.", "초대장 · 웰컴사인 한영으로 인쇄하기", False),
        ("Choose return gifts and thank-you cards.", "답례품 · 감사 카드 정하기", False),
    ]),
    ("WEEK OF · 당일 주간", [
        ("Write the photo order — doljabi first, then family.", "사진 순서 정하기 — 돌잡이 먼저", False),
        ("Put both languages on one card, not two printouts.", "한영을 한 장에 — 따로 인쇄하지 않기", False),
    ]),
]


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


def check(txt, fnt, tracking, limit, label=""):
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    w = text_width(tmp, txt, fnt, tracking)
    print(f"  {w:6.1f}px (limit {limit:4d})  {label}{txt}")
    assert w <= limit, f"overflow: {txt} ({w:.1f}px)"
    return w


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


def pill(img, box, fill, radius, border=None, border_w=2):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    if border:
        d.rounded_rectangle(box, radius=radius, outline=border, width=border_w)
    img.alpha_composite(layer)


def paper_base():
    """Cream hanji: vertical gradient + faint fibres, no external art."""
    y = np.linspace(0, 1, H)[:, None]
    base = np.zeros((H, W, 3), np.float32)
    top = np.array([252, 247, 236], np.float32)
    bottom = np.array([243, 235, 220], np.float32)
    for c in range(3):
        base[:, :, c] = top[c] + (bottom[c] - top[c]) * (y ** 0.9)
    rng = np.random.default_rng(7)
    noise = rng.normal(0, 1.6, (H, W, 1)).repeat(3, axis=2)
    base = np.clip(base + noise, 0, 255).astype(np.uint8)
    img = Image.fromarray(base, "RGB").convert("RGBA")

    fib = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(fib)
    for _ in range(260):
        x0 = rng.integers(20, W - 20)
        y0 = rng.integers(20, H - 20)
        ln = rng.integers(6, 26)
        a = int(rng.integers(6, 16))
        d.line([(x0, y0), (x0 + ln, y0 + rng.integers(-2, 3))], fill=(196, 176, 140, a), width=1)
    img.alpha_composite(fib.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def checkbox(d, x, y, checked):
    box = [x, y, x + 26, y + 26]
    d.rounded_rectangle(box, radius=5, outline=GOLD + (235,), width=2, fill=(255, 253, 246, 190))
    if checked:
        d.line([(x + 6, y + 14), (x + 11, y + 20), (x + 21, y + 6)],
               fill=DEEP_RED + (200,), width=3, joint="curve")


def main():
    img = paper_base()
    d = ImageDraw.Draw(img)

    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 70)
    f_kr = font(SERIF, 34)
    f_cap = font(SANS, 14)

    print("[pin12] width checks")
    check("Baek-il &", f_h, 0.5, 900, "head ")
    check("Doljanchi Checklist", f_h, 0.5, 900, "head ")
    check("백일 · 돌잔치 한영 준비 체크리스트", f_kr, 2.0, 900, "kr   ")
    check("100 DAYS · KOREAN 1ST BIRTHDAY · KOREAN + ENGLISH", f_cap, 2.4, 880, "cap  ")

    draw_tracked(d, (W / 2, 96), "Baek-il &", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 172), "Doljanchi Checklist", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 262), "백일 · 돌잔치 한영 준비 체크리스트", f_kr, INK, tracking=2.0)
    draw_tracked(d, (W / 2, 316), "100 DAYS · KOREAN 1ST BIRTHDAY · KOREAN + ENGLISH",
                 f_cap, MUTED, tracking=2.4)
    d.line([(90, 352), (W - 90, 352)], fill=HAIR + (170,), width=1)

    f_gh = font(SANS, 16)   # group header
    f_en = font(SERIF, 21)
    f_kr2 = font(SANS, 14)

    y = 372
    for header, items in GROUPS:
        gw = text_width(d, header, f_gh, 2.2)
        # group header: small diamond + tracked label + hairline to the right margin
        d.polygon([(86, y + 9), (92, y + 3), (98, y + 9), (92, y + 15)], fill=GOLD + (230,))
        draw_tracked(d, (108, y), header, f_gh, GOLD, tracking=2.2, center=False)
        d.line([(108 + gw + 16, y + 9), (W - 86, y + 9)], fill=HAIR + (140,), width=1)
        y += 40
        for en, kr, done in items:
            check(en, f_en, 0.2, 780, "item ")
            check(kr, f_kr2, 0.6, 780, "item ")
            checkbox(d, 82, y + 3, done)
            draw_tracked(d, (126, y), en, f_en, INK, tracking=0.2, center=False)
            draw_tracked(d, (128, y + 30), kr, f_kr2, MUTED, tracking=0.6, center=False)
            y += 82
        y += 6

    print("checklist ends at y =", y)

    pill(img, [70, 1190, W - 70, 1270], DEEP_RED + (255,), radius=38)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    f_l1 = font(SERIF, 21)
    f_l2 = font(SANS, 14)
    check("NO CANVA — WE TYPESET YOUR NAMES", f_b, 1.8, 800, "badge")
    draw_tracked(d, (W / 2, 1213), "NO CANVA — WE TYPESET YOUR NAMES", f_b, CREAM_TXT, tracking=1.8)
    check("5×7 INVITATION · 8×10 SIGN · 11×14 BOARD", f_l1, 0.4, 860, "foot ")
    check("seoulweddingpaper.etsy.com", f_l2, 1.8, 860, "foot ")
    draw_tracked(d, (W / 2, 1288), "5×7 INVITATION · 8×10 SIGN · 11×14 BOARD", f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1324), "KOREAN ABOVE · ENGLISH BELOW · SAME LAYOUT",
                 f_l2, MUTED, tracking=1.4)
    draw_tracked(d, (W / 2, 1362), "seoulweddingpaper.etsy.com", f_l2, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).resize((472, 708), Image.NEAREST).save(
        "promo/etsy/source/_thumb12_zoom.png")
    img.convert("RGB").crop((60, 360, 940, 1160)).save("promo/etsy/source/_listcrop.png")


if __name__ == "__main__":
    main()
