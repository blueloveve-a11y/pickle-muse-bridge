#!/usr/bin/env python3
"""Pinterest pin #28 (1000x1500, 2:3) — Korean Family Celebration Planning Timeline
(Baek-il, Doljanchi, Hwangap & Paebaek / Pyebaek).

Art: `images` CLI output (`celebration-timeline-checklist-art.png`, no text) —
pastel watercolor still life on warm hanji: a light wooden table with four
celebration vignettes (white rice cake stack and tiny hanbok for Baek-il, a
rainbow rice cake tower with silk pouch for Doljanchi, peonies and a gold
bojagi gift for Hwangap, a chestnut-and-jujube tray on red silk for the
Paebaek bow) and a blank cream folded card. Upper half is blank hanji.

Guide panel: a vertical countdown timeline — four stops (12, 8, 6, 4 weeks
before) with a check-box item for prep and print for each celebration. Every
letter is typeset here with Noto Serif/Sans CJK KR. Never mentions a price
or a sale. `Paebaek` is always paired with `Pyebaek`.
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

ART = "promo/etsy/source/celebration-timeline-checklist-art.png"
OUT = "promo/etsy/pin-28-korean-family-celebration-planning-timeline.png"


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

    # guide panel (semi-opaque cream card) — ends above the art at y≈945
    px0, py0, px1, py1 = 62, 334, W - 62, 862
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

    print("[pin28] header width checks")
    check("Family Celebration", f_h, 0.5)
    check("Planning Timeline", f_h, 0.5)
    check("백일 · 돌잔치 · 환갑 · 폐백(Paebaek / Pyebaek) 준비 타임라인", f_kr, 1.0)
    check("BAEK-IL 100 DAYS · DOLJANCHI 1ST BIRTHDAY · HWANGAP 60TH · PAEBAEK / PYEBAEK",
          f_cap, 1.5, 880)

    draw_tracked(d, (W / 2, 84), "Family Celebration", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 156), "Planning Timeline", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 252), "백일 · 돌잔치 · 환갑 · 폐백(Paebaek / Pyebaek) 준비 타임라인",
                 f_kr, INK, tracking=1.0)
    draw_tracked(d, (W / 2, 298),
                 "BAEK-IL 100 DAYS · DOLJANCHI 1ST BIRTHDAY · HWANGAP 60TH · PAEBAEK / PYEBAEK",
                 f_cap, MUTED, tracking=1.5)

    # ---- timeline
    f_sec = font(SERIF, 21)
    check("준비 타임라인 · PLANNING TIMELINE", f_sec, 2.0, 800, "sec ")
    draw_tracked(d, (W / 2, 346), "준비 타임라인 · PLANNING TIMELINE", f_sec, GOLD, tracking=2.0)

    # vertical timeline spine
    d.line([(140, 398), (140, 806)], fill=HAIR + (220,), width=2)
    # small diamond cap at the bottom of the spine
    d.polygon([(140, 808), (146, 818), (140, 828), (134, 818)], fill=GOLD + (230,))

    rows = [
        {
            "wk": "12", "kr": "백일", "ro": "BAEK-IL · 100 DAYS",
            "t1": "Book the date, venue & guest list · 날짜·장소·초대 정하기",
            "t2": "Order the Baek-il card & welcome sign · 백일 카드·웰컴 사인 주문",
        },
        {
            "wk": "8", "kr": "돌잔치", "ro": "DOLJANCHI · 1ST BIRTHDAY",
            "t1": "Pick the doljabi items & guest list · 돌잡이 물건·초대 정하기",
            "t2": "Order the invitation, doljabi board & signs · 초대장·돌잡이 보드·사인",
        },
        {
            "wk": "6", "kr": "환갑", "ro": "HWANGAP · 60TH BIRTHDAY",
            "t1": "Gather children's names & tribute words · 자녀 이름·덕담 모으기",
            "t2": "Order the tribute card & table signs · 감사장·테이블 카드",
        },
        {
            "wk": "4", "kr": "폐백", "ro": "PAEBAEK / PYEBAEK · WEDDING BOW",
            "t1": "Check the bow order & blessing lines · 절 순서·덕담 확인",
            "t2": "Order the pocket guide & blessing card · 포켓 가이드·덕담 카드",
        },
    ]
    cys = [446, 554, 662, 770]
    f_wk = font(SERIF, 26)
    f_wks = font(SANS, 8.5)
    f_kr2 = font(SERIF, 30)
    f_ro = font(SANS, 12.5)
    f_task = font(SANS, 12.5)

    for i, r in enumerate(rows):
        cy = cys[i]
        # circle badge
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse([140 - 42, cy - 42, 140 + 42, cy + 42], fill=(253, 249, 241, 250),
                   outline=GOLD + (230,), width=2)
        ld.ellipse([140 - 35, cy - 35, 140 + 35, cy + 35], outline=HAIR + (150,), width=1)
        img.alpha_composite(layer)
        d = ImageDraw.Draw(img)
        draw_tracked(d, (140, cy - 28), r["wk"], f_wk, INK, tracking=0.5)
        draw_tracked(d, (140, cy + 8), "WEEKS", f_wks, GOLD, tracking=1.6)

        # title line
        kr_w = text_width(d, r["kr"], f_kr2, 0.4)
        ro_x = 208 + kr_w + 14
        draw_tracked(d, (208, cy - 44), r["kr"], f_kr2, INK, tracking=0.4, center=False)
        check(r["ro"], f_ro, 1.4, 900 - ro_x, "ro    ")
        draw_tracked(d, (ro_x, cy - 30), r["ro"], f_ro, GOLD, tracking=1.4, center=False)

        # checklist items
        for j, key in enumerate(("t1", "t2")):
            ty = cy - 4 + j * 27
            d.rounded_rectangle([210, ty + 3, 225, ty + 18], radius=3,
                                outline=GOLD + (230,), width=2)
            check(r[key], f_task, 0.2, 690, "task  ")
            draw_tracked(d, (236, ty), r[key], f_task, INK, tracking=0.2, center=False)

        if i < 3:
            d.line([(208, cy + 50), (900, cy + 50)], fill=HAIR + (120,), width=1)

    f_note = font(SANS, 11.5)
    check("Suggested countdown — work back from your date. Send names and wording; we typeset Korean + English.",
          f_note, 0.3, 800, "note ")
    draw_tracked(d, (W / 2, 836),
                 "Suggested countdown — work back from your date. Send names and wording; we typeset Korean + English.",
                 f_note, MUTED, tracking=0.3)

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
    check("Korean Family Celebration Planning Checklist", f_l1, 0.4, 860, "foot  ")
    check("BAEK-IL · DOLJANCHI · HWANGAP · PAEBAEK / PYEBAEK · KOREAN + ENGLISH",
          f_l2, 1.2, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Korean Family Celebration Planning Checklist",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "BAEK-IL · DOLJANCHI · HWANGAP · PAEBAEK / PYEBAEK · KOREAN + ENGLISH",
                 f_l2, MUTED, tracking=1.2)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb28.png")
    img.convert("RGB").crop((40, 330, 960, 880)).save("promo/etsy/source/_panelcrop28.png")
    img.convert("RGB").crop((0, 820, 1000, 990)).save("promo/etsy/source/_boundary28.png")


if __name__ == "__main__":
    main()
