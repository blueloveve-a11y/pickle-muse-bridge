#!/usr/bin/env python3
"""Pinterest pin #23 (1000x1500, 2:3) — Doljabi Prediction Game.

Art: `images` CLI output (`doljabi-prediction-game-art.png`, no text) — pastel
watercolor still life on warm hanji: an easel with a blank cream board, and on
a low oak table the six picks (thread spool, brush, coin string, indigo book,
stethoscope, microphone), a fan of blank guest cards, a rolled certificate
with a red seal, silk bojagi and rice cakes. Upper half is blank hanji.

Guide panel: six symbols (3x2) + how to play (three steps). Every letter is
typeset here with Noto Serif/Sans CJK KR. Icons are drawn with Pillow at 4x
and downsampled. Writes Doljabi / Doljanchi only; never mentions a price or a
sale.
"""
import math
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

ART = "promo/etsy/source/doljabi-prediction-game-art.png"
OUT = "promo/etsy/pin-23-doljabi-prediction-game.png"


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


# ---------------------------------------------------------------- vector icons
def icon_tile(kind, r):
    """RGBA tile with a cream disc and a hand-drawn style icon (drawn at 4x)."""
    ss = 4
    size = 2 * r + 12
    S = size * ss
    c = S / 2
    R = r * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([c - R + 2 * ss, c - R + 5 * ss, c + R + 2 * ss, c + R + 5 * ss],
              fill=(120, 96, 60, 26))
    d.ellipse([c - R, c - R, c + R, c + R], fill=(253, 249, 241, 255),
              outline=(198, 168, 116, 255), width=int(2.0 * ss))

    lw = max(2, int(2.1 * ss))
    line = (92, 74, 54, 255)

    if kind == "thread":
        sp = 0.30 * R
        d.rounded_rectangle([c - sp, c - sp * 1.05, c + sp, c + sp * 1.05], radius=sp * 0.20,
                            fill=(212, 108, 100, 255), outline=line, width=lw)
        for k in range(-3, 4):
            y = c + k * sp * 0.28
            d.line([c - sp * 0.94, y + sp * 0.09, c + sp * 0.94, y - sp * 0.09],
                   fill=(246, 206, 200, 255), width=max(1, lw - ss))
        for yy in (-sp * 1.22, sp * 1.22):
            d.rounded_rectangle([c - sp * 0.82, c + yy - sp * 0.18, c + sp * 0.82, c + yy + sp * 0.18],
                                radius=sp * 0.09, fill=(204, 164, 106, 255), outline=line, width=lw)
        d.line([c + sp, c + sp * 0.4, c + sp * 1.38, c + sp * 0.98],
               fill=(212, 108, 100, 255), width=lw)

    elif kind == "brush":
        hw = 0.105 * R
        d.rounded_rectangle([c - hw, c - 0.09 * R, c + hw, c + 0.86 * R], radius=hw,
                            fill=(204, 164, 106, 255), outline=line, width=max(1, lw - ss))
        d.rectangle([c - hw * 1.12, c - 0.20 * R, c + hw * 1.12, c - 0.04 * R],
                    fill=(116, 92, 66, 255), outline=line, width=max(1, lw - ss))
        d.polygon([(c - hw * 1.05, c - 0.20 * R), (c + hw * 1.05, c - 0.20 * R),
                   (c, c - 0.94 * R)], fill=(66, 56, 48, 255), outline=(40, 32, 28, 255))
        d.line([c - hw * 0.28, c - 0.25 * R, c - hw * 0.08, c - 0.74 * R],
               fill=(146, 128, 112, 255), width=max(1, lw - ss))
        # small loop at the bottom of the handle
        d.ellipse([c - 0.09 * R, c + 0.82 * R, c + 0.09 * R, c + 1.06 * R],
                  outline=line, width=max(1, lw - ss))

    elif kind == "coins":
        def coin(cx, cy, rad, col, edge):
            d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col, outline=edge, width=lw)
            q = rad * 0.34
            d.rectangle([cx - q, cy - q, cx + q, cy + q], fill=(253, 249, 241, 255),
                        outline=edge, width=max(1, lw - ss))
        coin(c - 0.22 * R, c + 0.16 * R, 0.38 * R, (226, 190, 106, 255), (128, 98, 44, 255))
        coin(c + 0.20 * R, c - 0.08 * R, 0.38 * R, (240, 210, 130, 255), (128, 98, 44, 255))
        # tiny red knot tassel at the top right
        d.line([c + 0.42 * R, c - 0.46 * R, c + 0.56 * R, c - 0.70 * R],
               fill=(170, 48, 40, 255), width=max(1, lw - ss))
        for dx in (-0.05, 0.0, 0.05):
            d.line([c + 0.56 * R, c - 0.70 * R, c + (0.56 + dx) * R, c - 0.92 * R],
                   fill=(170, 48, 40, 255), width=max(1, lw - ss - 1))

    elif kind == "book":
        bw, bh = 0.68 * R, 0.88 * R
        d.rounded_rectangle([c - bw / 2, c - bh / 2, c + bw / 2, c + bh / 2], radius=0.06 * R,
                            fill=(62, 88, 122, 255), outline=(34, 52, 78, 255), width=lw)
        # stitched spine
        sx = c - bw / 2 + 0.12 * R
        for k in range(-2, 3):
            y = c + k * 0.14 * R
            d.line([sx - 0.03 * R, y, sx + 0.03 * R, y], fill=(228, 212, 176, 255),
                   width=max(1, lw - ss))
        # cream label
        d.rounded_rectangle([c - 0.06 * R, c - 0.26 * R, c + 0.26 * R, c + 0.04 * R],
                            radius=0.03 * R, fill=(240, 228, 200, 255),
                            outline=(168, 144, 100, 255), width=max(1, lw - ss))
        # page edge on the right
        d.line([c + bw / 2 - 0.02 * R, c - bh / 2 + 0.08 * R, c + bw / 2 - 0.02 * R, c + bh / 2 - 0.08 * R],
               fill=(232, 222, 200, 255), width=max(1, lw - ss))

    elif kind == "stethoscope":
        red = (150, 44, 44, 255)
        tw = max(2, int(0.10 * R))
        # U-shaped tube
        d.arc([c - 0.40 * R, c - 0.54 * R, c + 0.40 * R, c + 0.26 * R], 0, 180,
              fill=red, width=tw)
        # ear tubes up to the earpieces
        d.line([c - 0.40 * R, c - 0.14 * R, c - 0.36 * R, c - 0.68 * R], fill=red, width=tw)
        d.line([c + 0.40 * R, c - 0.14 * R, c + 0.36 * R, c - 0.68 * R], fill=red, width=tw)
        for sx in (-0.36, 0.36):
            d.ellipse([c + sx * R - 0.07 * R, c - 0.80 * R, c + sx * R + 0.07 * R, c - 0.64 * R],
                      fill=(196, 190, 180, 255), outline=line, width=max(1, lw - ss))
        # chest piece
        d.line([c, c + 0.26 * R, c, c + 0.42 * R], fill=red, width=tw)
        d.ellipse([c - 0.17 * R, c + 0.40 * R, c + 0.17 * R, c + 0.74 * R],
                  fill=(206, 200, 190, 255), outline=line, width=lw)
        d.ellipse([c - 0.08 * R, c + 0.49 * R, c + 0.08 * R, c + 0.65 * R],
                  fill=(232, 226, 216, 255), outline=(120, 110, 98, 255), width=max(1, lw - ss))

    elif kind == "microphone":
        mw, mh = 0.52 * R, 0.62 * R
        top = c - 0.78 * R
        d.rounded_rectangle([c - mw / 2, top, c + mw / 2, top + mh], radius=mw / 2,
                            fill=(180, 172, 162, 255), outline=line, width=lw)
        for k in range(-2, 3):
            y = top + mh * 0.5 + k * 0.07 * R
            d.line([c - mw * 0.36, y, c + mw * 0.36, y], fill=(96, 88, 80, 255),
                   width=max(1, lw - ss))
        d.arc([c - mw * 0.64, top + mh * 0.62, c + mw * 0.64, top + mh * 1.36], 0, 180,
              fill=line, width=lw)
        d.line([c, top + mh * 1.12, c, c + 0.74 * R], fill=line, width=lw)
        d.ellipse([c - 0.30 * R, c + 0.66 * R, c + 0.30 * R, c + 0.88 * R],
                  fill=(116, 104, 90, 255), outline=line, width=max(1, lw - ss))

    return im.resize((size, size), Image.LANCZOS)


def paste_icon(dst, kind, cx, cy, r):
    tile = icon_tile(kind, r)
    dst.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))


def main():
    img = fit_art(ART).convert("RGBA")
    veil_top(img, plateau=300, bottom=450, alpha=214)

    # guide panel (semi-opaque cream card) — ends above the easel in the art
    px0, py0, px1, py1 = 62, 330, W - 62, 690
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

    f_h = font(SERIF, 66)
    f_kr = font(SERIF, 27)
    f_cap = font(SANS, 13)

    print("[pin23] header width checks")
    check("Doljabi", f_h, 0.5)
    check("Prediction Game", f_h, 0.5)
    check("돌잡이 예측 게임 · 하객이 아기의 선택을 맞히는 한영 게임 카드", f_kr, 1.0)
    check("DOLJANCHI · KOREAN 1ST BIRTHDAY · GUESS THE BABY'S PICK · KOREAN + ENGLISH",
          f_cap, 1.6, 880)

    draw_tracked(d, (W / 2, 84), "Doljabi", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 158), "Prediction Game", f_h, INK, tracking=0.5, stroke=1)
    draw_tracked(d, (W / 2, 254), "돌잡이 예측 게임 · 하객이 아기의 선택을 맞히는 한영 게임 카드",
                 f_kr, INK, tracking=1.0)
    draw_tracked(d, (W / 2, 298),
                 "DOLJANCHI · KOREAN 1ST BIRTHDAY · GUESS THE BABY'S PICK · KOREAN + ENGLISH",
                 f_cap, MUTED, tracking=1.6)

    # ---- panel section A: six symbols (3 columns x 2 rows)
    f_sec = font(SERIF, 21)
    check("여섯 가지 상징 · SIX SYMBOLS", f_sec, 2.0, 800, "secA ")
    draw_tracked(d, (W / 2, 341), "여섯 가지 상징 · SIX SYMBOLS", f_sec, GOLD, tracking=2.0)

    picks = [
        ("thread", "Thread", "실타래 · 장수"),
        ("brush", "Brush", "붓 · 학업"),
        ("coins", "Coins", "엽전 · 재물"),
        ("book", "Book", "책 · 학문"),
        ("stethoscope", "Stethoscope", "청진기 · 의술"),
        ("microphone", "Microphone", "마이크 · 재능"),
    ]
    f_en = font(SERIF, 17)
    f_kr2 = font(SERIF, 13)
    col_x = [(116, 196), (416, 496), (716, 796)]   # (icon cx, text x)
    row_cy = [392, 450]
    for i, (kind, en, kr) in enumerate(picks):
        col = i % 3
        row = i // 3
        icx, tx = col_x[col]
        cy = row_cy[row]
        paste_icon(img, kind, icx, cy, 21)
        d = ImageDraw.Draw(img)
        check(en, f_en, 0.2, 170, "pick  ")
        check(kr, f_kr2, 0.2, 170, "pickkr")
        draw_tracked(d, (tx, cy - 19), en, f_en, INK, tracking=0.2, center=False)
        draw_tracked(d, (tx, cy + 4), kr, f_kr2, MUTED, tracking=0.2, center=False)

    d = ImageDraw.Draw(img)
    d.line([(px0 + 40, 484), (px1 - 40, 484)], fill=HAIR + (200,), width=1)

    # ---- panel section B: how to play (three steps)
    check("놀이 방법 · HOW TO PLAY", f_sec, 2.0, 800, "secB ")
    draw_tracked(d, (W / 2, 492), "놀이 방법 · HOW TO PLAY", f_sec, GOLD, tracking=2.0)

    f_idx = font(SANS, 12)
    f_step = font(SERIF, 18)
    f_kr3 = font(SERIF, 14)
    f_desc = font(SANS, 11)

    steps = [
        ("Guess", "예측하기", "Mark your pick on the 5×7 guest card."),
        ("Watch", "지켜보기", "The baby picks one of the six symbols."),
        ("Win", "맞히기", "The right guess wins the 5×7 certificate."),
    ]
    col_cx = [210, 500, 790]
    for i, (en, kr, desc) in enumerate(steps):
        cx = col_cx[i]
        check(en, f_step, 0.2, 270, "step  ")
        check(kr, f_kr3, 0.2, 270, "stepkr")
        check(desc, f_desc, 0.2, 270, "stepds")
        draw_tracked(d, (cx, 526), f"0{i + 1}", f_idx, GOLD, tracking=1.0)
        draw_tracked(d, (cx, 544), en, f_step, INK, tracking=0.2)
        draw_tracked(d, (cx, 569), kr, f_kr3, MUTED, tracking=0.2)
        draw_tracked(d, (cx, 590), desc, f_desc, MUTED, tracking=0.2)

    for cx in (355, 645):
        d.line([(cx - 8, 550), (cx + 4, 558), (cx - 8, 566)], fill=HAIR + (230,), width=2)

    f_note = font(SANS, 12)
    check("One card per guest · a board, a sheet and a certificate for the host.", f_note, 0.4, 800, "note ")
    draw_tracked(d, (W / 2, 640),
                 "One card per guest · a board, a sheet and a certificate for the host.",
                 f_note, MUTED, tracking=0.4)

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
    check("Doljabi Prediction Game — Guess the Baby's Pick", f_l1, 0.4, 860, "foot  ")
    check("5×7 GUEST CARD · 11×14 BOARD · 8×10 SHEET · CERTIFICATE · PRINTABLE PDF",
          f_l2, 1.3, 860, "foot  ")
    check("seoulweddingpaper.etsy.com", f_l3, 1.8, 860, "foot  ")
    draw_tracked(d, (W / 2, 1296), "Doljabi Prediction Game — Guess the Baby's Pick",
                 f_l1, INK, tracking=0.4)
    draw_tracked(d, (W / 2, 1332),
                 "5×7 GUEST CARD · 11×14 BOARD · 8×10 SHEET · CERTIFICATE · PRINTABLE PDF",
                 f_l2, MUTED, tracking=1.3)
    draw_tracked(d, (W / 2, 1360), "seoulweddingpaper.etsy.com", f_l3, GOLD, tracking=1.8)

    frame(img)
    img.convert("RGB").save(OUT, optimize=True)
    print("saved", OUT)

    img.convert("RGB").resize((236, 354), Image.LANCZOS).save("promo/etsy/source/_thumb23.png")
    img.convert("RGB").crop((40, 320, 960, 700)).save("promo/etsy/source/_panelcrop23.png")
    img.convert("RGB").crop((0, 660, 1000, 900)).save("promo/etsy/source/_boundary23.png")


if __name__ == "__main__":
    main()
