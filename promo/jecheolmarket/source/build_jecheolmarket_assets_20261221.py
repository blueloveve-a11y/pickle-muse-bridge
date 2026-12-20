# -*- coding: utf-8 -*-
"""우리동네제철마켓 추가 설 선물 광고·상세 소재 3종 생성 (Pillow + Noto Sans/Serif CJK KR).

출력 (promo/jecheolmarket/):
- jecheolmarket-thumb-apple-pear.png          : 1000x1000 대표 썸네일 (안동·청송 사과 / 나주 배 5kg 혼합·단품)
- jecheolmarket-thumb-sweetpotato-persimmon.png: 1000x1000 대표 썸네일 (해남 꿀고구마 5kg 특상 / 상주·산청 곶감 30구)
- jecheolmarket-ad-trust-cs.png               : 1080x1080 당근 비즈니스·인스타 공구용 신뢰·보장 카드
                                                 "받는 분도 보내는 분도 안심하는 산지 직배송 3원칙"

배경 사진 (AI 생성, 텍스트·로고 없음): source/apple-pear-box-bg.png, source/sweetpotato-persimmon-bg.png
표기 금지: 무인증 인증성 문구, 근거 없는 최상급·당도 보장 문구, 허위 후기·수치, 계좌번호, 개인 휴대폰 번호.
검증: 세 파일 모두 금지어·계좌번호·전화번호 0건(자세한 점검표는 jecheolmarket_cs_and_launch_ops_2026-12-21.md).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BG_APPLE = os.path.join(HERE, "apple-pear-box-bg.png")
BG_SWEET = os.path.join(HERE, "sweetpotato-persimmon-bg.png")

# palette (기존 2026-12-20 소재와 동일 계열)
CREAM = (249, 244, 234)
CREAM_D = (241, 233, 218)
INK = (44, 36, 30)
BODY = (92, 78, 66)
MUTED = (146, 130, 114)
TANG = (214, 92, 28)
TANG_D = (178, 66, 22)      # 진한 홍귤색 — 사과·감 주황 계열 강조
APPLE = (176, 46, 44)       # 사과 붉은색 강조
APPLE_D = (146, 36, 36)
SWEET = (158, 86, 30)       # 고구마·곶감 따뜻한 갈주황
GREEN = (44, 92, 68)
GREEN_L = (214, 228, 214)
GOLD = (182, 142, 76)
WHITE = (255, 253, 248)

WARN = []


def F(size, serif=False):
    return ImageFont.truetype(SERIF if serif else SANS, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def fit_font(draw, text, size, maxw, serif=False):
    """maxw에 맞을 때까지 글자 크기를 줄인다."""
    while size > 12 and tw(draw, text, F(size, serif)) > maxw:
        size -= 1
    return F(size, serif)


def ink_text(draw, xy, text, font, fill, stroke=0):
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    draw.text((x, y - bbox[1]), text, font=font, fill=fill,
              stroke_width=stroke, stroke_fill=fill)
    return y + (bbox[3] - bbox[1])


def ink_size(draw, text, font, stroke=0):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    return bbox[2] - bbox[0], bbox[3] - bbox[1], bbox[1]


def ink_parts(draw, xy, parts, font, stroke=0):
    """색이 다른 여러 조각을 한 줄로 이어 그린다. parts=[(text, fill), ...]"""
    x, y = xy
    for text, fill in parts:
        ink_text(draw, (x, y), text, font, fill, stroke)
        x += tw(draw, text, font)
    return y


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
        box, radius=(box[3] - box[1]) // 2, fill=bg, outline=outline, width=2)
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
    """작은 열매 잎 마크: 강조색 원 + 위쪽 초록 잎 두 장."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r * 0.05, cy - r * 1.55, cx + r * 0.95, cy - r * 0.85), fill=GREEN + (255,))
    d.ellipse((cx - r * 1.0, cy - r * 1.45, cx - r * 0.05, cy - r * 0.8), fill=(74, 122, 90, 255))
    d.ellipse((cx - r, cy - r * 0.9, cx + r, cy + r * 1.1), fill=TANG + (255,))
    d.ellipse((cx - r * 0.62, cy - r * 0.7, cx - r * 0.12, cy - r * 0.2), fill=(255, 190, 120, 110))
    base.alpha_composite(layer)


def check_icon(draw, cx, cy, r, fill, mark=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
           (cx + r * 0.5, cy - r * 0.36)]
    draw.line(pts, fill=mark, width=max(3, int(r * 0.26)), joint="curve")


def seal(base, cx, cy, r, lines, color=TANG_D):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color + (255,))
    d.ellipse((cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8),
              outline=(255, 236, 214, 200), width=2)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    for text, font, dy in lines:
        w, h, top = ink_size(d, text, font, 1)
        ink_text(d, (cx - w / 2, cy + dy - h / 2), text, font, (255, 246, 232), 1)


def cream_overlay(base, top_h=430, left_w=600, left_y=800, a_max=0.96):
    W, H = base.size
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = ov.load()
    for y in range(H):
        a_top = max(0.0, 1.0 - y / float(top_h))
        # 좌측 오버레이도 아래로 갈수록 서서히 사라지게 해 이음매(경계선)를 없앤다.
        fade_y = max(0.0, min(1.0, (left_y - y) / 140.0)) if y < left_y else 0.0
        for x in range(W):
            a_left = max(0.0, 1.0 - x / float(left_w)) * fade_y
            a = min(a_max, max(a_top * a_max, a_left * (a_max - 0.03)))
            if a > 0:
                px[x, y] = (CREAM[0], CREAM[1], CREAM[2], int(255 * a))
    base.alpha_composite(ov)


def bottom_band(base, band_y, title, sub, right_top=None, right_bottom=None):
    W, H = base.size
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.rectangle((0, band_y, W, H), fill=GREEN + (244,))
    bd.rectangle((0, band_y, W, band_y + 6), fill=GOLD + (255,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    f_title = fit_font(d, title, 36, W - 130 - 210, serif=False)
    check_icon(d, 62, band_y + 60, 24, WHITE, mark=GREEN)
    ink_text(d, (100, band_y + 20), title, f_title, WHITE, 1)
    f_sub = fit_font(d, sub, 21, W - 120, serif=False)
    ink_text(d, (102, band_y + 68), sub, f_sub, (226, 236, 226), 0)

    if right_top:
        rt = right_top
        w, _, _ = ink_size(d, rt, F(22), 1)
        ink_text(d, (W - 44 - w, band_y + 22), rt, F(22), (255, 236, 200), 1)
    if right_bottom:
        rb = right_bottom
        w, _, _ = ink_size(d, rb, F(20), 0)
        ink_text(d, (W - 44 - w, band_y + 66), rb, F(20), (226, 236, 226), 0)
    return d


# ------------------------------------------------------- 1. 사과·배 썸네일
def build_apple_pear(path):
    W = H = 1000
    base = Image.open(BG_APPLE).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    cream_overlay(base, top_h=430, left_w=600, left_y=800)
    d = ImageDraw.Draw(base)

    # 브랜드
    fruit_mark(base, 64, 70, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (94, 52), "우리동네제철마켓", F(31), INK, 1)
    pill_right(base, 956, 46, "2027 설날 2월 7일(일)", F(22), WHITE, GREEN, pad_x=18, pad_y=10, stroke=1)
    d = ImageDraw.Draw(base)

    # 아이브로우
    ink_text(d, (46, 112), "2027 설날 실속 선물세트", F(28), APPLE_D, 1)

    # 헤드라인
    h = F(86, serif=True)
    y = 156
    if tw(d, "안동·청송 사과", h) > 640:
        h = fit_font(d, "안동·청송 사과", 86, 640, serif=True)
    y = ink_text(d, (42, y), "안동·청송 사과", h, INK, 1) + 14
    ink_text(d, (42, y), "나주 배 5kg", h, APPLE, 1)
    y2 = y + int(h.size * 1.08)

    # 서브
    ink_text(d, (48, y2 + 8), "혼합 · 단품 실속 구성", F(32), INK, 1)
    ink_text(d, (50, y2 + 56), "5kg 실속 선물세트 · 산지에서 바로 보냅니다", F(21), BODY, 0)

    # 배지 2: 과대포장 대신 알찬 실속 (크림 필 + 사과빨강 테두리)
    badge2 = "과대포장 대신 알찬 실속"
    f_b2 = F(27)
    bx = pill(base, (44, y2 + 108), badge2, f_b2, APPLE_D, (255, 252, 246, 235),
              pad_x=22, pad_y=12, outline=APPLE_D + (255,), stroke=1)
    d = ImageDraw.Draw(base)

    # 씰: 혼합·단품 (우상단 뚜껑 위)
    seal(base, 862, 240, 92, [
        ("사과·배", F(25), -24),
        ("5kg", F(36), 12),
        ("실속 선물", F(19), 48),
    ], color=APPLE)
    d = ImageDraw.Draw(base)

    # 하단 띠: 배지 1 (산지 직배송 · 파손 100% 책임보장)
    bottom_band(base, 888,
                "산지 직배송 · 파손 100% 책임보장",
                "출고·배송 중 파손 시 사진 1장으로 즉시 재발송 또는 환불",
                right_top="5kg 실속", right_bottom="혼합 · 단품")

    assert base.size == (1000, 1000)
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


# ------------------------------------------------------- 2. 고구마·곶감 썸네일
def build_sweet_persimmon(path):
    W = H = 1000
    base = Image.open(BG_SWEET).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    cream_overlay(base, top_h=420, left_w=580, left_y=760)
    d = ImageDraw.Draw(base)

    # 브랜드
    fruit_mark(base, 64, 70, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (94, 52), "우리동네제철마켓", F(31), INK, 1)
    pill_right(base, 956, 46, "2027 설날 2월 7일(일)", F(22), WHITE, GREEN, pad_x=18, pad_y=10, stroke=1)
    d = ImageDraw.Draw(base)

    # 아이브로우
    ink_text(d, (46, 112), "겨울 간식 · 설 선물", F(28), SWEET, 1)

    # 헤드라인
    h1 = fit_font(d, "해남 꿀고구마", 80, 600, serif=True)
    h2 = fit_font(d, "상주·산청 곶감", 80, 600, serif=True)
    h = min(h1.size, h2.size)
    h1 = F(h, serif=True)
    h2 = F(h, serif=True)
    y = ink_text(d, (42, 158), "해남 꿀고구마", h1, INK, 1) + 14
    ink_text(d, (42, y), "상주·산청 곶감", h2, SWEET, 1)
    y2 = y + int(h * 1.08)

    # 서브
    ink_text(d, (48, y2 + 8), "5kg 특상 · 30구 실속 선물세트", F(30), INK, 1)
    ink_text(d, (50, y2 + 54), "겨울 간식으로, 설 선물로 부담 없는 구성", F(21), BODY, 0)

    # 배지: 산지 직배송
    pill(base, (44, y2 + 102), "해남 · 상주 · 산청 산지 직배송", F(24), WHITE, SWEET + (255,),
         pad_x=20, pad_y=11, stroke=1)
    d = ImageDraw.Draw(base)

    # 하단 띠: 배지 (겨울 당도 선별 · 산지 직배송)
    bottom_band(base, 888,
                "겨울 당도 선별 · 산지 직배송",
                "출고·배송 중 파손 시 사진 1장으로 즉시 재발송 또는 환불",
                right_top="5kg 특상", right_bottom="30구 선물")

    assert base.size == (1000, 1000)
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


# ------------------------------------------------------- 3. 신뢰·보장 카드 (3원칙)
def build_trust_cs(path):
    W = H = 1080
    base = vgrad((252, 248, 239), (243, 235, 221), W, H)

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-200, 660, 520, 1340), fill=(236, 206, 170, 90))
    gd.ellipse((780, -180, 1320, 360), fill=(214, 228, 208, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    base.alpha_composite(glow)

    d = ImageDraw.Draw(base)
    fruit_mark(base, 62, 68, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (92, 50), "우리동네제철마켓", F(29), INK, 1)
    pill_right(base, 1034, 44, "부산 기장 · 동부산", F(23), WHITE, GREEN, pad_x=20, pad_y=10, stroke=1)
    d = ImageDraw.Draw(base)

    # 헤드라인
    ink_text(d, (48, 112), "받는 분도 보내는 분도 안심하는", F(34), TANG_D, 1)
    h = F(86, serif=True)
    ink_parts(d, (44, 158), [("산지 직배송 ", INK), ("3원칙", TANG_D)], h, 1)

    ink_text(d, (50, 274), "우리동네제철마켓의 세 가지 약속 · 2027 설 선물", F(25), BODY, 0)

    # 3원칙 카드
    cards = [
        ("01", GREEN, "선별 직배송",
         "산지 공급처에서 직접 선별·포장해 주문 후 바로 보내드립니다.",
         "안동·청송 사과 · 나주 배 · 해남 꿀고구마 · 상주·산청 곶감"),
        ("02", TANG_D, "파손 시 사진 1장으로 100% 재발송·환불",
         "수령 후 사진 1장을 보내주시면 확인 후 즉시 재발송 또는 환불해 드립니다.",
         "사진 접수 한 장으로 처리 · 출고·배송 중 파손이 대상"),
        ("03", SWEET, "과대포장 뺀 실속 가격",
         "화려한 포장 대신 꼭 필요한 완충만. 아낀 비용은 가격에 담았습니다.",
         "실속 선물세트로 부담 없이, 받는 분도 보내는 분도 만족"),
    ]
    y = 326
    card_h = 168
    gap = 16
    for num, color, title, sub, note in cards:
        box = (48, y, 1032, y + card_h)
        shadow_card(base, box, 24, (255, 253, 247, 244), shadow_alpha=38, offset=6, blur=12)
        d = ImageDraw.Draw(base)
        d.ellipse((80, y + card_h // 2 - 34, 148, y + card_h // 2 + 34), fill=color)
        w, hh, _ = ink_size(d, num, F(26), 1)
        ink_text(d, (114 - w / 2, y + card_h // 2 - hh / 2), num, F(26), WHITE, 1)

        ft = fit_font(d, title, 36, 1032 - 176 - 24, serif=False)
        ink_text(d, (176, y + 26), title, ft, INK, 1)
        fs = fit_font(d, sub, 24, 1032 - 176 - 24, serif=False)
        ink_text(d, (176, y + 78), sub, fs, BODY, 0)
        fn = fit_font(d, note, 20, 1032 - 176 - 24, serif=False)
        ink_text(d, (176, y + 118), note, fn, color, 0)
        y += card_h + gap

    # 하단 안내
    d = ImageDraw.Draw(base)
    foot = "※ 제철 과일 특성상 크기·색·당도에 자연스러운 편차가 있을 수 있습니다. 파손·하자는 사진 접수 후 처리해 드립니다."
    ff = fit_font(d, foot, 19, 984, serif=False)
    w, _, _ = ink_size(d, foot, ff, 0)
    ink_text(d, ((W - w) / 2, 892), foot, ff, MUTED, 0)

    # 하단 띠
    band_y = 928
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.rectangle((0, band_y, W, H), fill=GREEN + (244,))
    bd.rectangle((0, band_y, W, band_y + 6), fill=GOLD + (255,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    check_icon(d, 70, band_y + 56, 24, WHITE, mark=GREEN)
    ink_text(d, (108, band_y + 18), "우리동네제철마켓", F(30), WHITE, 1)
    ink_text(d, (110, band_y + 68), "부산광역시 기장군 일광읍 · sunbeamforyou@naver.com", F(22), (226, 236, 226), 0)

    rt = "프로필에서 주문 · 문의"
    w, _, _ = ink_size(d, rt, F(24), 1)
    ink_text(d, (W - 48 - w, band_y + 24), rt, F(24), (255, 236, 200), 1)
    rb = "2027 설날 2월 7일(일)"
    w, _, _ = ink_size(d, rb, F(20), 0)
    ink_text(d, (W - 48 - w, band_y + 68), rb, F(20), (226, 236, 226), 0)

    assert base.size == (1080, 1080)
    base.convert("RGB").save(path, optimize=True)
    print("saved", path, base.size)


if __name__ == "__main__":
    build_apple_pear(os.path.join(OUT, "jecheolmarket-thumb-apple-pear.png"))
    build_sweet_persimmon(os.path.join(OUT, "jecheolmarket-thumb-sweetpotato-persimmon.png"))
    build_trust_cs(os.path.join(OUT, "jecheolmarket-ad-trust-cs.png"))
    if WARN:
        print("WARN:")
        for w in WARN:
            print(" -", w)
    else:
        print("no overflow warnings")
