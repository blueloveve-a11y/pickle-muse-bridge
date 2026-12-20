# -*- coding: utf-8 -*-
"""우리동네제철마켓 설 선물 광고 소재 3종 생성 (Pillow + Noto Sans/Serif CJK KR).

출력 (promo/jecheolmarket/):
- jecheolmarket-thumb-seol-citrus.png   : 1080x1080 대표 썸네일 (제주 레드향·한라봉 설 실속 선물)
- jecheolmarket-ad-danggeun.png         : 1080x1080 당근 비즈니스 광고 카드 (부산 기장·동부산)
- jecheolmarket-detail-template.png     : 1080x1600 상세페이지 상단 템플릿 시안

배경 사진: source/citrus-box-bg.png (1024x1024, 텍스트·로고 없음)
표기 금지: 무인증 '친환경·무농약·유기농', 근거 없는 최저가·100% 당도 보장.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BG = os.path.join(HERE, "citrus-box-bg.png")

# palette
CREAM = (249, 244, 234)
CREAM_D = (241, 233, 218)
INK = (44, 36, 30)
BODY = (92, 78, 66)
MUTED = (146, 130, 114)
TANG = (214, 92, 28)        # 제주 감귤 주황
TANG_D = (178, 66, 22)      # 진한 홍귤색
GREEN = (44, 92, 68)        # 짙은 솦잎 초록
GREEN_L = (214, 228, 214)
GOLD = (182, 142, 76)
WHITE = (255, 253, 248)

WARN = []


def F(size, serif=False):
    return ImageFont.truetype(SERIF if serif else SANS, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def ink_text(draw, xy, text, font, fill, stroke=0):
    """글자 잉크 상단을 y에 맞춰 그린다. stroke>0이면 같은 색 외곽선으로 두껍게."""
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    draw.text((x, y - bbox[1]), text, font=font, fill=fill,
              stroke_width=stroke, stroke_fill=fill)
    return y + (bbox[3] - bbox[1])


def ink_size(draw, text, font, stroke=0):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    return bbox[2] - bbox[0], bbox[3] - bbox[1], bbox[1]


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if tw(draw, trial, font) <= maxw:
            cur = trial
            continue
        if cur:
            lines.append(cur)
            cur = ""
        if tw(draw, word, font) <= maxw:
            cur = word
        else:
            for ch in word:
                if tw(draw, cur + ch, font) <= maxw:
                    cur += ch
                else:
                    lines.append(cur)
                    cur = ch
    if cur:
        lines.append(cur)
    return lines


def paragraph(draw, xy, text, font, fill, maxw, lh=None, stroke=0):
    x0, y0 = xy
    lines = wrap(draw, text, font, maxw)
    lh = lh or int(font.size * 1.36)
    y = y0
    for ln in lines:
        y = ink_text(draw, (x0, y), ln, font, fill, stroke) + (lh - font.size)
    return y


def vgrad(top, bottom, w, h):
    img = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img.convert("RGBA")


def shadow_card(base, box, radius, fill, shadow_alpha=52, offset=8, blur=14,
                outline=None, width=1):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        (x0, y0 + offset, x1, y1 + offset), radius=radius, fill=(60, 40, 20, shadow_alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(
        box, radius=radius, fill=fill, outline=outline, width=width)
    base.alpha_composite(layer)


def pill(base, xy, text, font, fg, bg, pad_x=22, pad_y=12, outline=None, stroke=0):
    d0 = ImageDraw.Draw(base)
    w = tw(d0, text, font) + stroke * 2
    x, y = xy
    box = (x, y, x + w + pad_x * 2, y + font.size + pad_y * 2 + 4)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(
        box, radius=(box[3] - box[1]) // 2, fill=bg, outline=outline, width=1)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    ink_text(d, (x + pad_x, y + pad_y), text, font, fg, stroke)
    return box


def pill_right(base, right_x, y, text, font, fg, bg, pad_x=20, pad_y=11, stroke=0):
    d0 = ImageDraw.Draw(base)
    w = tw(d0, text, font) + stroke * 2
    x0 = right_x - (w + pad_x * 2)
    return pill(base, (x0, y), text, font, fg, bg, pad_x=pad_x, pad_y=pad_y, stroke=stroke)


def fruit_mark(base, cx, cy, r):
    """작은 감귤 잎 마크: 주황 원 + 위쪽 초록 잎 두 장."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # 잎
    d.ellipse((cx - r * 0.05, cy - r * 1.55, cx + r * 0.95, cy - r * 0.85), fill=GREEN + (255,))
    d.ellipse((cx - r * 1.0, cy - r * 1.45, cx - r * 0.05, cy - r * 0.8), fill=(74, 122, 90, 255))
    # 열매
    d.ellipse((cx - r, cy - r * 0.9, cx + r, cy + r * 1.1), fill=TANG + (255,))
    d.ellipse((cx - r * 0.62, cy - r * 0.7, cx - r * 0.12, cy - r * 0.2), fill=(255, 190, 120, 110))
    base.alpha_composite(layer)


def check_icon(draw, cx, cy, r, fill, mark=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    # 체크
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
           (cx + r * 0.5, cy - r * 0.36)]
    draw.line(pts, fill=mark, width=max(3, int(r * 0.26)), joint="curve")


def seal(base, cx, cy, r, lines):
    """원형 씰 도장. lines = [(text, font, dy), ...]"""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=TANG_D + (255,))
    d.ellipse((cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8),
              outline=(255, 236, 214, 200), width=2)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    for text, font, dy in lines:
        w, h, top = ink_size(d, text, font, 1)
        ink_text(d, (cx - w / 2, cy + dy - h / 2), text, font, (255, 246, 232), 1)


# ------------------------------------------------------------------ 1. 썸네일
def build_thumbnail(path):
    W = H = 1080
    base = Image.open(BG).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")

    # 위·왼쪽 크림 그라디언트 (글자 가독성 확보, 박스는 아래·오른쪽에서 살림)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = ov.load()
    for y in range(H):
        a_top = max(0.0, 1.0 - y / 470.0)
        for x in range(W):
            a_left = max(0.0, 1.0 - x / 600.0) if y < 760 else 0.0
            a = min(0.96, max(a_top * 0.96, a_left * 0.93))
            if a > 0:
                px[x, y] = (CREAM[0], CREAM[1], CREAM[2], int(255 * a))
    base.alpha_composite(ov)

    d = ImageDraw.Draw(base)

    # 브랜드
    fruit_mark(base, 70, 76, 17)
    d = ImageDraw.Draw(base)
    ink_text(d, (102, 58), "우리동네제철마켓", F(34), INK, 1)

    # 우상단 날짜 칩
    pill_right(base, 1032, 54, "2027 설날 2월 7일(일)", F(24), WHITE, GREEN, pad_x=20, pad_y=11, stroke=1)
    d = ImageDraw.Draw(base)

    # 아이브로우
    ink_text(d, (52, 126), "제주 산지 직배송 · 설 실속 선물세트", F(30), TANG_D, 1)

    # 헤드라인 (Noto Serif CJK KR)
    h = F(94, serif=True)
    y = 176
    y = ink_text(d, (48, y), "산지 직배송", h, INK, 1) + 18
    ink_text(d, (48, y), "설 실속 선물", h, TANG_D, 1)

    # 서브
    ink_text(d, (54, 414), "제주 레드향 · 한라봉", F(48), INK, 1)
    ink_text(d, (56, 478), "5만 원 미만, 부담 없는 설 선물", F(32), BODY, 0)

    # 씰: 5만 원 미만
    seal(base, 912, 196, 100, [
        ("5만 원", F(34), -30),
        ("미만", F(40), 8),
        ("실속 선물", F(20), 48),
    ])

    # 하단 띠: 파손 걱정 없는 안심 배송
    band_y = 952
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.rectangle((0, band_y, W, H), fill=GREEN + (242,))
    bd.rectangle((0, band_y, W, band_y + 6), fill=GOLD + (255,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    check_icon(d, 86, band_y + 66, 26, WHITE, mark=GREEN)
    ink_text(d, (132, band_y + 24), "파손 걱정 없는 안심 배송", F(44), WHITE, 1)
    ink_text(d, (134, band_y + 84), "출고·배송 중 파손 시 즉시 재발송 또는 환불 책임", F(25), (226, 236, 226), 0)

    # 우측 작은 문구 (오른쪽 끝 1032에 맞춤)
    right_txts = [("오전 10시 전 주문", band_y + 26), ("당일 출고", band_y + 62)]
    for rt, ry in right_txts:
        w, _, _ = ink_size(d, rt, F(24), 1)
        ink_text(d, (1032 - w, ry), rt, F(24), (255, 236, 200), 1)

    # 파일 저장 검증
    assert base.size == (1080, 1080), base.size
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


# ------------------------------------------------------------------ 2. 당근 광고 카드
def build_danggeun(path):
    W = H = 1080
    base = vgrad((252, 248, 239), (243, 235, 221), W, H)

    # 은은한 원형 장식
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-200, 620, 520, 1300), fill=(236, 206, 170, 90))
    gd.ellipse((760, -180, 1300, 340), fill=(214, 228, 208, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    base.alpha_composite(glow)

    d = ImageDraw.Draw(base)

    # 상단: 브랜드 + 지역 칩
    fruit_mark(base, 66, 66, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (96, 48), "우리동네제철마켓", F(28), INK, 1)
    pill_right(base, 1032, 42, "부산 기장 · 동부산", F(24), WHITE, GREEN, pad_x=20, pad_y=10, stroke=1)
    d = ImageDraw.Draw(base)

    # 헤드라인
    ink_text(d, (50, 112), "기장·동부산 설 선물,", F(30), TANG_D, 1)
    h = F(80, serif=True)
    y = ink_text(d, (46, 158), "5만 원 미만", h, TANG_D, 1) + 14
    y = ink_text(d, (46, y), "산지 직배송 실속 세트", h, INK, 1) + 12
    ink_text(d, (52, y + 4), "제주 레드향·한라봉 · 사과·배 · 꿀고구마 · 곶감", F(29), BODY, 0)

    # 사진 (우하단 600x600, 라운드)
    photo = Image.open(BG).convert("RGB").resize((640, 640), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (640, 640), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 639, 639), radius=40, fill=255)
    px, py = 410, 418
    # 그림자
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((px, py + 14, px + 640, py + 640 + 14), radius=40,
                                         fill=(70, 45, 20, 60))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    base.paste(photo, (px, py), mask)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((px, py, px + 639, py + 639), radius=40, outline=(255, 250, 240, 200), width=3)

    # 좌측 안심 3줄 카드
    cw = 336
    items = [
        ("오전 10시 전 주문", "당일 출고"),
        ("파손 시 즉시", "재발송 · 환불 책임"),
        ("5만 원 미만", "실속 선물 구성"),
    ]
    cy = 462
    for i, (l1, l2) in enumerate(items):
        box = (46, cy, 46 + cw, cy + 136)
        shadow_card(base, box, 24, (255, 253, 247, 242), shadow_alpha=40, offset=6, blur=10)
        d = ImageDraw.Draw(base)
        check_icon(d, 86, cy + 68, 22, GREEN)
        ink_text(d, (124, cy + 30), l1, F(27), INK, 1)
        ink_text(d, (124, cy + 72), l2, F(25), TANG_D if i == 1 else BODY, 1 if i == 1 else 0)
        cy += 154

    # CTA 버튼 (좌하단)
    cta_box = (46, 932, 420, 1026)
    shadow_card(base, cta_box, 47, GREEN + (255,), shadow_alpha=60, offset=8, blur=12)
    d = ImageDraw.Draw(base)
    ct = "당근 프로필에서 주문·문의"
    w, h_, _ = ink_size(d, ct, F(27), 1)
    ink_text(d, (46 + (374 - w) / 2, 932 + (94 - h_) / 2), ct, F(27), WHITE, 1)

    # 하단 작은 문구
    ink_text(d, (50, 1042), "설날 2월 7일(일) · 연휴 2월 6일~9일", F(21), MUTED, 0)

    assert base.size == (1080, 1080)
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


# ------------------------------------------------------------------ 3. 상세페이지 템플릿
def build_detail(path):
    W, H = 1080, 1600
    base = vgrad((252, 248, 240), (244, 237, 224), W, H)

    # --- ① 후킹 헤더 (0~620)
    hero = Image.open(BG).convert("RGB").resize((1080, 1080), Image.LANCZOS).convert("RGBA")
    base.paste(hero.crop((0, 0, 1080, 620)), (0, 0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = ov.load()
    for y in range(620):
        a_top = max(0.0, 1.0 - y / 330.0)
        for x in range(W):
            a_left = max(0.0, 1.0 - x / 560.0)
            a = min(0.95, max(a_top * 0.95, a_left * 0.92))
            if a > 0:
                px[x, y] = (CREAM[0], CREAM[1], CREAM[2], int(255 * a))
    base.alpha_composite(ov)
    d = ImageDraw.Draw(base)

    fruit_mark(base, 66, 66, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (96, 48), "우리동네제철마켓", F(28), INK, 1)
    pill_right(base, 1032, 44, "2027 설날 2월 7일(일)", F(22), WHITE, GREEN, pad_x=18, pad_y=9, stroke=1)
    d = ImageDraw.Draw(base)

    ink_text(d, (50, 108), "산지 직배송 제철과일", F(28), TANG_D, 1)
    h = F(72, serif=True)
    y = ink_text(d, (46, 150), "설날, 산지에서", h, INK, 1) + 12
    y = ink_text(d, (46, y), "바로 오는 실속 선물", h, TANG_D, 1) + 14
    ink_text(d, (52, y), "제주 레드향·한라봉 5만 원 미만 실속 선물세트", F(27), BODY, 0)

    # 헤더 하단 경계
    d = ImageDraw.Draw(base)
    d.rectangle((0, 616, W, 624), fill=GOLD)

    # --- ② 3가지 안심 약속 (640~1076)
    sec_y = 646
    ink_text(d, (50, sec_y), "3가지 안심 약속", F(42, serif=True), INK, 1)
    d.line((50, sec_y + 64, 1032, sec_y + 64), fill=(216, 204, 186), width=2)

    promises = [
        ("01", "오전 10시 전 주문 당일 출고",
         "오전 10시 이전 주문은 그날 바로 산지에서 출고합니다."),
        ("02", "배송 중 파손 100% 책임 보장",
         "출고·배송 중 파손 시 사진 확인 후 즉시 재발송 또는 환불해 드립니다."),
        ("03", "5만 원 미만 실속 선물 구성",
         "제주 레드향·한라봉을 부담 없는 가격의 실속 세트로 구성했습니다."),
    ]
    y = 728
    for num, title, sub in promises:
        box = (50, y, 1030, y + 108)
        shadow_card(base, box, 22, (255, 253, 248, 244), shadow_alpha=34, offset=6, blur=10)
        d = ImageDraw.Draw(base)
        # 번호 원
        d.ellipse((78, y + 26, 134, y + 82), fill=(GREEN if num != "02" else TANG_D))
        w, h_, _ = ink_size(d, num, F(24), 1)
        ink_text(d, (106 - w / 2, y + 54 - h_ / 2), num, F(24), WHITE, 1)
        ink_text(d, (158, y + 16), title, F(31), INK, 1)
        ink_text(d, (158, y + 62), sub, F(21), BODY, 0)
        if tw(d, sub, F(21)) > 845:
            WARN.append("promise sub overflow: " + sub)
        y += 120

    # --- ③ 품목 스펙 표 (1094~1534)
    sec_y = 1094
    d = ImageDraw.Draw(base)
    ink_text(d, (50, sec_y), "품목 스펙", F(42, serif=True), INK, 1)
    w, _, _ = ink_size(d, "상품별 실제 정보로 교체", F(21), 0)
    ink_text(d, (1032 - w, sec_y + 22), "상품별 실제 정보로 교체", F(21), MUTED, 0)

    rows = [
        ("원산지", "제주특별자치도 (레드향 · 한라봉)"),
        ("중량 · 구성", "상품별 표기 (예: 2kg · 3kg, 과수 변동)"),
        ("보관법", "냉장 보관 5~10℃ · 개봉 후 냉장 보관"),
        ("발송 안내", "오전 10시 전 주문 당일 출고 · 택배비 포함"),
        ("파손 · 하자", "출고·배송 중 파손 시 즉시 재발송 또는 환불"),
    ]
    tx0, tx1 = 50, 1030
    ty = sec_y + 66
    hh = 54
    rh = 64
    # 헤더
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((tx0, ty, tx1, ty + hh), radius=14, fill=GREEN + (255,))
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    ink_text(d, (tx0 + 26, ty + 13), "항목", F(23), WHITE, 1)
    ink_text(d, (tx0 + 292, ty + 13), "내용", F(23), WHITE, 1)

    ty += hh
    table_top = ty
    row_h = rh
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((tx0, table_top, tx1, table_top + row_h * len(rows)), radius=18,
                         fill=(255, 253, 248, 240), outline=(224, 212, 194, 255), width=1)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    for i, (label, value) in enumerate(rows):
        ry = table_top + i * row_h
        if i % 2 == 1:
            lm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lm).rectangle((tx0 + 1, ry, tx1 - 1, ry + row_h), fill=(250, 246, 237, 255))
            base.alpha_composite(lm)
            d = ImageDraw.Draw(base)
        if i > 0:
            d.line((tx0 + 1, ry, tx1 - 1, ry), fill=(230, 220, 204), width=1)
        d.line((tx0 + 272, ry, tx0 + 272, ry + row_h), fill=(230, 220, 204), width=1)
        ink_text(d, (tx0 + 26, ry + 18), label, F(24), GREEN, 1)
        ink_text(d, (tx0 + 292, ry + 18), value, F(24), INK, 0)
        if tw(d, value, F(24)) > (tx1 - tx0 - 292 - 20):
            WARN.append("table value overflow: " + value)

    # 하단 안내
    d = ImageDraw.Draw(base)
    foot = "※ 본 이미지는 상세페이지 상단 템플릿 시안입니다. 가격·중량·구성은 상품별 실제 정보로 교체해 주세요."
    if tw(d, foot, F(19)) > 984:
        WARN.append("footer overflow")
        foot = "※ 템플릿 시안입니다. 가격·중량·구성은 상품별 실제 정보로 교체해 주세요."
    w, _, _ = ink_size(d, foot, F(19), 0)
    ink_text(d, ((W - w) / 2, 1554), foot, F(19), MUTED, 0)

    assert base.size == (1080, 1600)
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


if __name__ == "__main__":
    build_thumbnail(os.path.join(OUT, "jecheolmarket-thumb-seol-citrus.png"))
    build_danggeun(os.path.join(OUT, "jecheolmarket-ad-danggeun.png"))
    build_detail(os.path.join(OUT, "jecheolmarket-detail-template.png"))
    if WARN:
        print("WARN:")
        for w in WARN:
            print(" -", w)
    else:
        print("no overflow warnings")
