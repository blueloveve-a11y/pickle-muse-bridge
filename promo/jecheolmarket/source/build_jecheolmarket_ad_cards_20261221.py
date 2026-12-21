# -*- coding: utf-8 -*-
"""우리동네제철마켓 2027 설 — 당근 비즈니스·메타 광고 카드 3종 (1080x1080 RGB PNG).

입력: 2026-12-21 대표님 최종 확정 기본 사진 3종 (새 과일 이미지 생성 없음, 포장재 불일치 방지)
- promo/jecheolmarket/jecheolmarket-base-apple-pear.png   (사과·배 혼합)
- promo/jecheolmarket/jecheolmarket-base-apple-busa.png   (부사 사과 단독)
- promo/jecheolmarket/jecheolmarket-base-shine-muscat.png (샤인머스켓)

출력 (promo/jecheolmarket/):
- jecheolmarket-ad-carrot-apple-pear.png
- jecheolmarket-ad-carrot-apple-busa.png
- jecheolmarket-ad-carrot-shine-muscat.png

조판 원칙
- 상단 딥그린(#1E4620 계열) 헤드 밴드: 브랜드 + 크림 칩 + 큰 헤드 카피 + 서브 카피.
- 하단 딥그린 신뢰 밴드: '파손·변질 100% 사진 접수 교환·환불' 1줄 + 자연 편차 고지.
- 확정 과일 실사 영역(중앙)은 가리지 않고, 기본 사진의 흰 배경 가장자리만 크림 캔버스로 페더링.
- 금지: 무인증 인증성 문구, 미확인 당도 관련 표현, 허위 구매 평가·판매 실적·과장 수치,
  개인 휴대폰 번호·계좌번호, 보자기/리본/선물상자 포장 약속.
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

W = H = 1080
BOTTOM_Y = 884              # 하단 신뢰 밴드 시작 (높이 196)
BOTTOM_H = H - BOTTOM_Y
HL_SIZE = 84                # 헤드 카피 기본 크기
HL_TOP = 88
SUB_SIZE = 30
TRUST_SIZE = 44
NOTICE_SIZE = 26

# ---------- 팔레트 ----------
CANVAS_BG = (251, 250, 247)     # 기본 사진 흰 배경과 이어지는 깨끗한 웜 화이트
GREEN_TOP = (30, 70, 32)        # #1E4620
GREEN_MID = (38, 82, 50)
GREEN_BOT = (26, 58, 30)
GOLD = (201, 168, 96)
GOLD_L = (233, 216, 168)
CREAM = (251, 245, 231)
WHITE = (255, 253, 248)
SOFT_WHITE = (220, 234, 222)
INK_GREEN = (24, 56, 28)

WARN = []


def F(size):
    return ImageFont.truetype(SANS, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def fit_size(draw, text, size, maxw, min_size=12):
    while size > min_size and tw(draw, text, F(size)) > maxw:
        size -= 1
    return size


def ink_size(draw, text, font, stroke=0):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    return bbox[2] - bbox[0], bbox[3] - bbox[1], bbox[1]


def ink_text(draw, xy, text, font, fill, stroke=0):
    """y는 잉크 상단 기준. 잉크 하단 y를 반환."""
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    draw.text((x, y - bbox[1]), text, font=font, fill=fill,
              stroke_width=stroke, stroke_fill=fill)
    return y + (bbox[3] - bbox[1])


def lerp(c1, c2, t):
    return tuple(int(round(c1[i] * (1 - t) + c2[i] * t)) for i in range(3))


def fruit_mark(base, cx, cy, r):
    """브랜드 마크: Orange 열매 + 밝은 잎 두 장 (딥그린 위 가독성용)."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r * 0.05, cy - r * 1.55, cx + r * 0.95, cy - r * 0.85),
              fill=(108, 164, 112, 255))
    d.ellipse((cx - r * 1.0, cy - r * 1.45, cx - r * 0.05, cy - r * 0.8),
              fill=(142, 190, 138, 255))
    d.ellipse((cx - r, cy - r * 0.9, cx + r, cy + r * 1.1), fill=(232, 112, 38, 255))
    d.ellipse((cx - r * 0.62, cy - r * 0.7, cx - r * 0.12, cy - r * 0.2),
              fill=(255, 198, 138, 140))
    base.alpha_composite(layer)


def check_icon(draw, cx, cy, r, fill, mark):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
           (cx + r * 0.5, cy - r * 0.36)]
    draw.line(pts, fill=mark, width=max(3, int(r * 0.26)), joint="curve")


def content_bbox(im):
    """과일·그림자 등 배경이 아닌 영역의 bbox. 밝은 흰 배경(>=234, 저채도) 제외."""
    a = np.array(im.convert("RGB")).astype(np.int16)
    lum = a.mean(axis=2)
    sat = a.max(axis=2) - a.min(axis=2)
    mask = (lum < 234) | (sat > 26)
    ys, xs = np.where(mask)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def paste_photo_feathered(canvas, x0, y0, photo, bg_rgb, feather=44):
    """사진 사각 테두리를 캔버스로 부드럽게 페더링한다.

    과일(채도 높음·어두운 그림자)은 불투명 유지, 밝은 스튜디오 배경·연한 그림자는
    테두리에서 캔버스 색으로 자연스럽게 녹인다.
    """
    w, h = photo.size
    p = np.array(photo).astype(np.float32)
    rgb = p[..., :3]
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    # 과일 신뢰도: 채도가 있거나 어두운 부분
    fruit = np.clip((sat - 26.0) / 10.0, 0, 1)
    fruit = np.maximum(fruit, np.clip((196.0 - lum) / 20.0, 0, 1))
    bgw = 1.0 - fruit

    yy, xx = np.mgrid[0:h, 0:w]
    d_edge = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    ramp = np.clip(d_edge / float(feather), 0, 1)
    alpha = 1.0 - bgw * (1.0 - ramp)
    # 기본 사진 프레임에 걸려 잘린 과일 끝(부사 사과 좌·우 등)은 12px만 부드럽게 페이드
    edge_soft = np.clip(d_edge / 12.0, 0, 1)
    alpha = alpha * edge_soft
    mixw = bgw * (1.0 - ramp)
    for i in range(3):
        rgb[..., i] = rgb[..., i] * (1 - mixw) + bg_rgb[i] * mixw
    p[..., :3] = rgb
    p[..., 3] = (np.array(photo)[..., 3].astype(np.float32) * alpha)

    photo_f = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA")
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(photo_f, (x0, y0))
    canvas.alpha_composite(layer)


def build(item, out_name):
    # ---------- 0. 텍스트 레이아웃 측정 ----------
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    hl_size = fit_size(probe, item["headline"], HL_SIZE, W - 64 * 2)
    f_hl = F(hl_size)
    _, hl_h, _ = ink_size(probe, item["headline"], f_hl, 2)
    f_sub = F(SUB_SIZE)
    _, sub_h, _ = ink_size(probe, item["subline"], f_sub, 0)

    hl_top = HL_TOP
    hl_bottom = hl_top + hl_h
    sub_top = hl_bottom + 16
    sub_bottom = sub_top + sub_h
    TOP_H = sub_bottom + 28

    photo_h = BOTTOM_Y - TOP_H
    if photo_h < 520:
        WARN.append(f"{out_name}: photo zone short ({photo_h})")

    base = Image.new("RGBA", (W, H), CANVAS_BG + (255,))

    # ---------- 1. 확정 기본 사진: 과일 bbox 그대로 중앙 배치 ----------
    im = Image.open(item["base_path"]).convert("RGB")
    bx0, by0, bx1, by1 = content_bbox(im)
    pad = 6
    crop = im.crop((max(0, bx0 - pad), max(0, by0 - pad),
                    min(im.width, bx1 + pad), min(im.height, by1 + pad)))
    scale = min((W - 48) / crop.width, (photo_h - 18) / crop.height)
    pw = int(round(crop.width * scale))
    ph = int(round(crop.height * scale))
    photo = crop.resize((pw, ph), Image.LANCZOS).convert("RGBA")

    px = (W - pw) // 2
    py = TOP_H + (photo_h - ph) // 2
    paste_photo_feathered(base, px, py, photo, CANVAS_BG)
    if py < TOP_H - 2 or py + ph > BOTTOM_Y + 2:
        WARN.append(f"{out_name}: photo out of zone py={py} bottom={py + ph}")

    # ---------- 2. 상단 딥그린 헤드 밴드 ----------
    band = Image.new("RGBA", base.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    for y in range(TOP_H):
        t = y / max(1, TOP_H - 1)
        c = lerp(GREEN_TOP, GREEN_MID, t)
        bd.line([(0, y), (W, y)], fill=c + (255,))
    bd.rectangle((0, TOP_H - 4, W, TOP_H), fill=GOLD + (255,))
    bd.rectangle((0, TOP_H, W, TOP_H + 1), fill=GOLD_L + (120,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    # 2-1. 브랜드 행
    row_cy = 47
    fruit_mark(base, 70, row_cy, 15)
    d = ImageDraw.Draw(base)
    f_brand = F(30)
    _, bh, bt = ink_size(d, "우리동네제철마켓", f_brand, 1)
    ink_text(d, (102, row_cy - bh / 2 - bt), "우리동네제철마켓", f_brand, WHITE, 1)

    # 2-2. 우측 크림 칩
    chip = item["chip"]
    f_chip = F(27)
    cw, ch, ct = ink_size(d, chip, f_chip, 1)
    pad_x, pad_y = 24, 12
    pill_w = int(cw + pad_x * 2)
    pill_h = int(ch + pad_y * 2)
    pill_x = W - 64 - pill_w
    pill_y = row_cy - pill_h // 2
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((pill_x, pill_y, pill_x + pill_w, pill_y + pill_h),
                         radius=pill_h // 2, fill=CREAM + (255,),
                         outline=GOLD_L + (255,), width=2)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    ink_text(d, (pill_x + pad_x, pill_y + (pill_h - ch) / 2 - ct), chip, f_chip, INK_GREEN, 1)
    if pill_x < 102 + tw(d, "우리동네제철마켓", f_brand) + 16:
        WARN.append(f"{out_name}: chip overlaps brand (pill_x={pill_x})")

    # 2-3. 헤드 카피 + 서브 카피
    ink_text(d, (64, hl_top), item["headline"], f_hl, WHITE, 2)
    ink_text(d, (66, sub_top), item["subline"], f_sub, GOLD_L, 0)
    if hl_size < HL_SIZE:
        WARN.append(f"{out_name}: headline shrunk to {hl_size}")

    # ---------- 3. 하단 딥그린 신뢰 밴드 ----------
    band2 = Image.new("RGBA", base.size, (0, 0, 0, 0))
    b2 = ImageDraw.Draw(band2)
    for y in range(BOTTOM_Y, H):
        t = (y - BOTTOM_Y) / max(1, BOTTOM_H - 1)
        c = lerp(GREEN_MID, GREEN_BOT, t)
        b2.line([(0, y), (W, y)], fill=c + (255,))
    b2.rectangle((0, BOTTOM_Y, W, BOTTOM_Y + 4), fill=GOLD + (255,))
    b2.rectangle((0, BOTTOM_Y + 4, W, BOTTOM_Y + 5), fill=GOLD_L + (140,))
    base.alpha_composite(band2)
    d = ImageDraw.Draw(base)

    # 신뢰 한 줄 + 자연 편차 고지
    text_x = 148
    maxw = W - text_x - 46
    tsize = fit_size(d, item["trust"], TRUST_SIZE, maxw)
    f_tr = F(tsize)
    tw_, th_, tt_ = ink_size(d, item["trust"], f_tr, 1)
    f_no = F(NOTICE_SIZE)
    nw, nh, nt = ink_size(d, item["notice"], f_no, 0)
    gap = 16
    block_h = th_ + gap + nh
    top = BOTTOM_Y + 4 + (BOTTOM_H - 4 - block_h) // 2 - 1
    check_icon(d, 92, BOTTOM_Y + 4 + (BOTTOM_H - 4) // 2, 31, WHITE, GREEN_TOP)
    ink_text(d, (text_x, top), item["trust"], f_tr, WHITE, 1)
    ink_text(d, (text_x + 2, top + th_ + gap), item["notice"], f_no, SOFT_WHITE, 0)
    if top + block_h > H - 14:
        WARN.append(f"{out_name}: bottom text overflows ({top + block_h})")
    if tsize < TRUST_SIZE:
        WARN.append(f"{out_name}: trust shrunk to {tsize}")
    if nw > maxw:
        WARN.append(f"{out_name}: notice wider than max ({nw}>{maxw})")

    out_path = os.path.join(OUT, out_name)
    base.convert("RGB").save(out_path, optimize=True)
    print(f"saved {out_name} {base.size} top_h={TOP_H} photo={pw}x{ph} at ({px},{py}) "
          f"hl={hl_size} trust={tsize} bottom={top + block_h}")
    return out_path


ITEMS = [
    dict(
        key="apple-pear",
        base_path=BASE["apple-pear"],
        chip="2027 설 선물",
        headline="산지 직배송 설 과일",
        subline="사과·배 혼합 · 실속 선물세트",
        trust="파손·변질 100% 사진 접수 교환·환불",
        notice="제철 과일 특성상 크기·색·당도 편차가 있을 수 있습니다",
        out="jecheolmarket-ad-carrot-apple-pear.png",
    ),
    dict(
        key="apple-busa",
        base_path=BASE["apple-busa"],
        chip="2027 설 선물",
        headline="산지 직배송 부사 사과",
        subline="제철 부사 사과 · 실속 선물세트",
        trust="파손·변질 100% 사진 접수 교환·환불",
        notice="제철 과일 특성상 크기·색·당도 편차가 있을 수 있습니다",
        out="jecheolmarket-ad-carrot-apple-busa.png",
    ),
    dict(
        key="shine-muscat",
        base_path=BASE["shine-muscat"],
        chip="2027 설 선물",
        headline="산지 직배송 샤인머스켓",
        subline="제철 샤인머스켓 · 실속 선물세트",
        trust="파손·변질 100% 사진 접수 교환·환불",
        notice="제철 과일 특성상 크기·색·당도 편차가 있을 수 있습니다",
        out="jecheolmarket-ad-carrot-shine-muscat.png",
    ),
]

BANNED = ["친환경", "무농약", "유기농", "오가닉", "무공해", "당도선별", "당도 선별",
          "최저가", "1위", "명품", "특급", "보자기", "리본", "선물상자", "후기",
          "재구매", "농약"]

if __name__ == "__main__":
    for it in ITEMS:
        fields = [it["chip"], it["headline"], it["subline"], it["trust"], it["notice"]]
        txt = " ".join(fields)
        hits = [b for b in BANNED if b in txt]
        if hits:
            WARN.append(f"{it['out']}: banned words {hits}")
        # '100%'는 파손 책임 문구에만 허용
        for f in fields:
            if "100%" in f and f != it["trust"]:
                WARN.append(f"{it['out']}: 100% outside trust line: {f}")
        build(it, it["out"])
    print("WARN:" if WARN else "no warnings")
    for w in WARN:
        print(" -", w)
