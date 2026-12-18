#!/usr/bin/env python3
"""Pinterest pin #14 (1000x1500, 2:3) — Korean Family Milestone Guide.

Art: `images` CLI output (`milestone-guide-art.png`, no text): top-down flat lay
of a baby hanbok jacket, peonies, white porcelain cup, red silk ribbon, blank
cards and a wooden thread spool. The hero photo fades into cream hanji paper,
where the five family milestones are typeset (Noto Serif/Sans CJK KR) — big
Korean name, romanisation, the English description and the Korean line.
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

ART = "promo/etsy/source/milestone-guide-art.png"
OUT = "promo/etsy/pinterest-korean-family-planner-pin-14.png"

HERO_H = 660

MILESTONES = [
    ("백일", "BAEK-IL", "100 Days",
     "Baek-il card, welcome sign & photo prop",
     "백일 카드 · 사인 · 사진 소품"),
    ("돌잔치", "DOLJANCHI", "1st Birthday",
     "Invitation, welcome sign & doljabi board",
     "초대장 · 웰컴사인 · 돌잡이 보드"),
    ("환갑", "HWANGAP", "60th Birthday",
     "Tribute letter, table cards & banner",
     "감사 편지 · 테이블 카드 · 배너"),
    ("칠순", "CHILSUN", "70th Birthday",
     "Tribute letter & table cards",
     "감사 편지 · 테이블 카드"),
    ("팔순", "PALSUN", "80th Birthday",
     "Tribute letter & table cards",
     "감사 편지 · 테이블 카드"),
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


def pill(img, box, fill, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill)
    img.alpha_composite(layer)


def paper_base():
    """Cream hanji: vertical gradient + faint fibres, same recipe as pin #12."""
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


def top_wash(img, plateau=344, bottom=530, alpha=215):
    """Cream veil: flat through the text block, then fades out by `bottom`."""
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


def hero_fade(img, y0, y1):
    """Fade the bottom of the hero photo into the cream paper."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        a = int(255 * (t ** 1.35))
        d.line([(0, y), (W, y)], fill=PAPER + (a,))
    # below y1 the cream paper shows anyway; blend one more full band to be safe
    img.alpha_composite(layer)


def main():
    art = Image.open(ART).convert("RGB").resize((W, H), Image.LANCZOS)
    hero = art.crop((0, 0, W, HERO_H))

    img = paper_base()
    img.paste(hero, (0, 0))
    top_wash(img, plateau=344, bottom=530, alpha=215)
    hero_fade(img, 520, HERO_H)

    d = ImageDraw.Draw(img)
    draw_tracked(d, (W / 2, 44), "SEOUL WEDDING PAPER", font(SANS, 17), GOLD, tracking=5.0)
    d.line([(W / 2 - 60, 74), (W / 2 + 60, 74)], fill=HAIR + (220,), width=1)

    f_h = font(SERIF, 68)
    f_kr = font(SERIF, 30)
    f_cap = font(SANS, 13)

    print("[pin14] width checks")
    check("Korean Family", f_h, 0.5, 900, "head ")
    check("Milestone Guide", f_h, 0.5, 900, "head ")
    check("백일 · 돌잔치 · 환갑 · 칠순 한영 의례 가이드", f_kr, 1.8, 900, "kr   ")
    check("BAEK-IL · DOLJANCHI · HWANGAP · CHILSUN · PALSUN", f_cap, 2.0, 880, "cap  ")
    check("KOREAN + ENGLISH · NO CANVA · WE TYPESET IT", f_cap, 2.2, 880, "cap  ")

    draw_tracked(d, (W / 2, 88), "Korean Family", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 158), "Milestone Guide", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 250), "백일 · 돌잔치 · 환갑 · 칠순 한영 의례 가이드", f_kr, INK, tracking=1.8)
    draw_tracked(d, (W / 2, 300), "BAEK-IL · DOLJANCHI · HWANGAP · CHILSUN · PALSUN",
                 f_cap, MUTED, tracking=2.0)
    draw_tracked(d, (W / 2, 324), "KOREAN + ENGLISH · NO CANVA · WE TYPESET IT",
                 f_cap, MUTED, tracking=2.2)

    # section header for the milestone list
    y = 612
    hdr = "FIVE MILESTONES · 다섯 가지 가족 의례"
    f_gh = font(SANS, 15)
    gw = text_width(d, hdr, f_gh, 2.0)
    d.polygon([(86, y + 9), (92, y + 3), (98, y + 9), (92, y + 15)], fill=GOLD + (230,))
    draw_tracked(d, (108, y), hdr, f_gh, GOLD, tracking=2.0, center=False)
    d.line([(108 + gw + 16, y + 9), (W - 86, y + 9)], fill=HAIR + (140,), width=1)

    f_m = font(SERIF, 31)       # Korean milestone name
    f_rom = font(SANS, 11)      # romanisation
    f_en = font(SERIF, 21)
    f_kr2 = font(SANS, 13)

    y = 656
    for kr_name, rom, age_en, en_desc, kr_desc in MILESTONES:
        check(kr_name, f_m, 1.5, 200, "name  ")
        check(rom, f_rom, 2.0, 220, "rom   ")
        check(en_desc, f_en, 0.2, 580, "item  ")
        check(kr_desc, f_kr2, 0.6, 580, "item  ")
        draw_tracked(d, (92, y), kr_name, f_m, INK, tracking=1.5, center=False, stroke=1)
        draw_tracked(d, (94, y + 42), rom, f_rom, GOLD, tracking=2.0, center=False)
        draw_tracked(d, (300, y + 2), en_desc, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (302, y + 32), kr_desc, f_kr2, MUTED, tracking=0.6, center=False)
        # age badge on the right edge of the row
        age_w = text_width(d, age_en.upper(), font(SANS, 12), 1.6)
        d.text((W - 74 - age_w - 2, y + 8), age_en.upper(), font=font(SANS, 12), fill=DEEP_RED)
        y += 90
        if y < 656 + 90 * 5 - 4:
            d.line([(90, y - 14), (W - 90, y - 14)], fill=HAIR + (110,), width=1)

    print("list ends at y =", y)

    pill(img, [70, 1172, W - 70, 1242], DEEP_RED + (255,), radius=36)
    d = ImageDraw.Draw(img)
    f_b = font(SERIF, 25)
    check("PRINTABLE PDF · CUSTOM NAMES INCLUDED", f_b, 1.8, 800, "badge ")
    draw_tracked(d, (W / 2, 1190), "PRINTABLE PDF · CUSTOM NAMES INCLUDED",
                 f_b, CREAM_TXT, tracking=1.8)

    f_l1 = font(SERIF, 22)
    f_l2 = font(SANS, 13)
    check("Korean + English on one page — names typeset for you", f_l1, 0.4, 860, "foot  ")
    check("5×7 CARD · 8×10 SIGN · 11×14 BOARD · A4", f_l2, 1.4, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l2, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1262), "Korean + English on one page — names typeset for you",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1304), "5×7 CARD · 8×10 SIGN · 11×14 BOARD · A4",
                 f_l2, MUTED, tracking=1.4)
    draw_tracked(d, (W / 2, 1342), "seoulweddingpaper.etsy.com", f_l2, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb14.png")
    img.convert("RGB").crop((60, 590, 940, 1390)).save("promo/etsy/source/_listcrop14.png")


if __name__ == "__main__":
    main()
