# -*- coding: utf-8 -*-
"""우리동네제철마켓 2027 설 스마트스토어·쿠팡 대표 이미지 시안 3종 (1000x1000 RGB PNG).

입력: 2026-12-21 대표님 최종 확정 뮤즈(똑똑이) 제작 1600x1600 순수 과일 기본 사진 3종
- promo/jecheolmarket/jecheolmarket-base-apple-pear.png   (사과·배 혼합)
- promo/jecheolmarket/jecheolmarket-base-apple-busa.png   (부사 사과 단독)
- promo/jecheolmarket/jecheolmarket-base-shine-muscat.png (샤인머스켓)

출력 (promo/jecheolmarket/):
- jecheolmarket-final-card-apple-pear.png
- jecheolmarket-final-card-apple-busa.png
- jecheolmarket-final-card-shine-muscat.png

조판 원칙
- 확정 과일 실사 영역(중앙~하단)은 절대 가리지 않는다. 상단 여백에는 브랜드 + 깔끔한 배지,
  하단 여백에는 클린 신뢰 바(파손 100% 보장 문구)만 둔다.
- 기본 사진의 과일 bbox를 그대로 살리고 흰 배경 가장자리만 캔버스 배경에 페더링으로 녹인다.
- 금지: 무인증 인증성 문구(친환경·무농약·유기농·오가닉·무공해), 미확인 당도선별,
  보자기/리본/고급 선물상자 포장 약속, 허위 판매 실적·후기 수치, 개인 휴대폰 번호·계좌번호.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BASE = {
    "apple-pear": os.path.join(OUT, "jecheolmarket-base-apple-pear.png"),
    "apple-busa": os.path.join(OUT, "jecheolmarket-base-apple-busa.png"),
    "shine-muscat": os.path.join(OUT, "jecheolmarket-base-shine-muscat.png"),
}

W = H = 1000

# ---------- 레이아웃 ----------
HEADER_H = 118          # 상단 여백: 브랜드 + 배지
BAR_Y = 862             # 하단 신뢰 바 시작 (바 높이 138)
PHOTO_TOP = HEADER_H
PHOTO_BOTTOM = BAR_Y
PHOTO_ZONE_H = PHOTO_BOTTOM - PHOTO_TOP

# ---------- 팔레트 (기존 제철마켓 브랜드 계열) ----------
CANVAS_BG = (250, 250, 251)
INK = (38, 32, 28)
GREEN = (44, 92, 68)
GREEN_D = (28, 66, 49)
GOLD = (182, 142, 76)
GOLD_L = (224, 196, 138)
WHITE = (255, 255, 252)
SOFT_WHITE = (224, 236, 226)
GREEN_T = (30, 78, 56)

WARN = []


def F(size):
    return ImageFont.truetype(SANS, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def fit_size(draw, text, size, maxw, min_size=12):
    while size > min_size and tw(draw, text, F(size)) > maxw:
        size -= 1
    return size


def ink_text(draw, xy, text, font, fill, stroke=0):
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    draw.text((x, y - bbox[1]), text, font=font, fill=fill,
              stroke_width=stroke, stroke_fill=fill)
    return y + (bbox[3] - bbox[1])


def ink_size(draw, text, font, stroke=0):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    return bbox[2] - bbox[0], bbox[3] - bbox[1], bbox[1]


def fruit_mark(base, cx, cy, r):
    """브랜드 마크: 강조색 열매 + 위쪽 초록 잎 두 장 (기존 제철마켓 계열)."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r * 0.05, cy - r * 1.55, cx + r * 0.95, cy - r * 0.85), fill=GREEN + (255,))
    d.ellipse((cx - r * 1.0, cy - r * 1.45, cx - r * 0.05, cy - r * 0.8), fill=(74, 122, 90, 255))
    d.ellipse((cx - r, cy - r * 0.9, cx + r, cy + r * 1.1), fill=(214, 92, 28, 255))
    d.ellipse((cx - r * 0.62, cy - r * 0.7, cx - r * 0.12, cy - r * 0.2), fill=(255, 190, 120, 110))
    base.alpha_composite(layer)


def check_icon(draw, cx, cy, r, fill, mark=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
           (cx + r * 0.5, cy - r * 0.36)]
    draw.line(pts, fill=mark, width=max(3, int(r * 0.26)), joint="curve")


def content_bbox(im):
    """과일·그림자 등 배경이 아닌 영역의 bbox. 밝은 흰 배경(>=238, 저채도)을 제외."""
    a = np.array(im.convert("RGB")).astype(np.int16)
    lum = a.mean(axis=2)
    sat = a.max(axis=2) - a.min(axis=2)
    mask = (lum < 234) | (sat > 26)
    ys, xs = np.where(mask)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def paste_photo_feathered(canvas, x0, y0, photo, feather=26):
    """photo(RGBA)를 canvas의 (x0,y0)에 붙이되, 흰 배경 가장자리만 부드럽게 녹인다.

    과일 픽셀(채도 있거나 어두움)은 가장자리에서도 그대로 불투명 유지 → 실사 영역 무손상.
    """
    w, h = photo.size
    p = np.array(photo).astype(np.float32)
    rgb = p[..., :3]
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    # 배경일 가능성(밝고 저채도) 0..1
    bgw = np.clip((lum - 224.0) / 18.0, 0, 1) * np.clip((34.0 - sat) / 16.0, 0, 1)

    yy, xx = np.mgrid[0:h, 0:w]
    d_edge = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    ramp = np.clip(d_edge / float(feather), 0, 1)          # 가장자리 0 → 내부 1
    alpha = 1.0 - (1.0 - ramp) * bgw                       # 과일은 1 유지
    a = (np.array(photo)[..., 3].astype(np.float32) / 255.0) * alpha
    p[..., 3] = a * 255.0
    photo_f = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA")

    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(photo_f, (x0, y0))
    canvas.alpha_composite(layer)


def build(item, out_name):
    base = Image.new("RGBA", (W, H), CANVAS_BG + (255,))

    # ---------- 1. 확정 기본 사진: 과일 bbox 그대로, 상·하단 여백 확보 ----------
    im = Image.open(item["base_path"]).convert("RGB")
    bx0, by0, bx1, by1 = content_bbox(im)
    pad = 6
    cx0 = max(0, bx0 - pad)
    cy0 = max(0, by0 - pad)
    cx1 = min(im.width, bx1 + pad)
    cy1 = min(im.height, by1 + pad)
    crop = im.crop((cx0, cy0, cx1, cy1))

    scale = min(W / crop.width, PHOTO_ZONE_H / crop.height)
    pw = int(round(crop.width * scale))
    ph = int(round(crop.height * scale))
    photo = crop.resize((pw, ph), Image.LANCZOS).convert("RGBA")

    px = (W - pw) // 2
    py = PHOTO_BOTTOM - ph          # 하단을 신뢰 바 위에 맞춤
    if py < PHOTO_TOP:
        WARN.append(f"{out_name}: photo top {py} < header {PHOTO_TOP}")
    paste_photo_feathered(base, px, py, photo)

    # ---------- 2. 상단: 브랜드 + 깔끔한 배지 ----------
    d = ImageDraw.Draw(base)
    brand_cy = HEADER_H // 2
    fruit_mark(base, 60, brand_cy, 14)
    d = ImageDraw.Draw(base)
    f_brand = F(27)
    _, bh, bb = ink_size(d, "우리동네제철마켓", f_brand, 1)
    ink_text(d, (90, brand_cy - (bb + bh / 2)), "우리동네제철마켓", f_brand, INK, 1)

    # 배지 (우측 정렬, 딥그린 + 골드 헤어라인)
    badge_text = item["badge"]
    f_badge = F(fit_size(d, badge_text, 26, 600))
    btw = tw(d, badge_text, f_badge)
    pad_x, pad_y = 24, 12
    bw = int(btw + pad_x * 2)
    bh_box = f_badge.size + pad_y * 2 + 4
    bx = 956 - bw
    by = brand_cy - bh_box // 2
    if bx < 90 + 200 + 24:
        WARN.append(f"{out_name}: badge overlaps brand (bx={bx})")
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((bx, by, bx + bw, by + bh_box), radius=bh_box // 2,
                         fill=GREEN + (255,), outline=GOLD_L + (255,), width=2)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    _, th, tb = ink_size(d, badge_text, f_badge, 1)
    ink_text(d, (bx + pad_x, by + (bh_box - th) / 2 - tb), badge_text, f_badge, WHITE, 1)

    # ---------- 3. 하단: 클린 신뢰 바 (과일 영역 미침범) ----------
    bar_h = H - BAR_Y
    band = Image.new("RGBA", base.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    for y in range(BAR_Y, H):
        t = (y - BAR_Y) / max(1, bar_h - 1)
        c = tuple(int(GREEN[i] * (1 - t) + GREEN_D[i] * t) for i in range(3))
        bd.line([(0, y), (W, y)], fill=c + (252,))
    bd.rectangle((0, BAR_Y, W, BAR_Y + 4), fill=GOLD + (255,))
    bd.rectangle((0, BAR_Y + 4, W, BAR_Y + 5), fill=GOLD_L + (170,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    text_x = 106
    maxw = W - text_x - 44
    line1 = item["bar_line1"]
    line2 = item["bar_line2"]
    s1 = fit_size(d, line1, 26, maxw)
    s2 = fit_size(d, line2, 36, maxw)
    f1, f2 = F(s1), F(s2)
    w1, h1, t1 = ink_size(d, line1, f1, 1)
    w2, h2, t2 = ink_size(d, line2, f2, 1)
    gap = 12
    block_h = h1 + gap + h2
    top = BAR_Y + (bar_h - block_h) // 2 + 2

    # 체크 아이콘 (텍스트 블록 세로 중앙)
    check_icon(d, 64, top + block_h // 2, 24, WHITE, mark=GREEN)
    ink_text(d, (text_x, top - t1), line1, f1, SOFT_WHITE, 1)
    ink_text(d, (text_x, top + h1 + gap - t2), line2, f2, WHITE, 1)

    if top + block_h > H - 12:
        WARN.append(f"{out_name}: bar text overflows bottom ({top + block_h})")
    if w1 > maxw or w2 > maxw:
        WARN.append(f"{out_name}: bar text wider than max ({w1},{w2})")

    out_path = os.path.join(OUT, out_name)
    base.convert("RGB").save(out_path, optimize=True)
    print(f"saved {out_name} {base.size} photo={pw}x{ph} at ({px},{py}) "
          f"badge_font={f_badge.size} bar_fonts={s1}/{s2} text_bottom={top + block_h}")
    return out_path


ITEMS = [
    dict(
        key="apple-pear",
        base_path=BASE["apple-pear"],
        badge="사과·배 5kg · 2027 설 선물",
        bar_line1="안동·청송 사과 & 나주 배 · 산지 직배송",
        bar_line2="파손 시 100% 재발송/환불",
        out="jecheolmarket-final-card-apple-pear.png",
    ),
    dict(
        key="apple-busa",
        base_path=BASE["apple-busa"],
        badge="부사 사과 · 2027 설 선물",
        bar_line1="산지 직배송 부사 사과 · 농가 직출고",
        bar_line2="파손 시 100% 보장",
        out="jecheolmarket-final-card-apple-busa.png",
    ),
    dict(
        key="shine-muscat",
        base_path=BASE["shine-muscat"],
        badge="샤인머스켓 · 2027 설 선물",
        bar_line1="산지 직배송 샤인머스켓 · 완충 개별 포장",
        bar_line2="파손 시 100% 보장",
        out="jecheolmarket-final-card-shine-muscat.png",
    ),
]

BANNED = ["친환경", "무농약", "유기농", "오가닉", "무공해", "당도선별", "당도 선별",
          "최저가", "1위", "명품", "특급", "보자기", "리본", "선물상자", "후기", "재구매"]

if __name__ == "__main__":
    for it in ITEMS:
        txt = " ".join([it["badge"], it["bar_line1"], it["bar_line2"]])
        hits = [b for b in BANNED if b in txt]
        if hits:
            WARN.append(f"{it['out']}: banned words {hits}")
        build(it, it["out"])
    print("WARN:" if WARN else "no warnings")
    for w in WARN:
        print(" -", w)
