# -*- coding: utf-8 -*-
"""우리동네제철마켓 2027 설날 명절 선물세트 v2 이미지 3종 (1000x1000 PNG).

2026-12-21 긴급 방향 수정 반영:
- 포장 연출(포장재·상자·보호재·포장지) 전면 제외. 순수 과일 스튜디오 실사만 사용.
- 밝고 깨끗한 중성 주광(노란 기·칙칙한 갈변 없음), 껍질 윤기 + 미세 물방울.
- 사과 단면 과육은 하얗고 투명하게 아삭한 느낌(화이트밸런스 보정).
- 카피에서도 특정 포장재 약속 표현 제외: 산지 직배송 · 실속 구성 · 파손 100% 책임보장 중심.

원본 배경 (images CLI 생성, 텍스트·로고 없음, 1024x1024):
- source/gift-apple-pear-v2-bg.png   : 붉은 부사 사과 + 깨끗한 나주 배 (순수 과일)
- source/gift-apple-busa-v2-bg.png   : 붉은 부사 사과 + 하얀 과육 사과 단면 (순수 과일)
- source/gift-shine-muscat-v2-bg.png : 연두빛 샤인머스켓 송이 (순수 과일)

출력 (promo/jecheolmarket/):
- jecheolmarket-gift-apple-pear-v2.png   : 사과·배 혼합 명절 선물세트
- jecheolmarket-gift-apple-busa-v2.png   : 부사 사과 단품 명절 선물세트 (철아농수산 취급)
- jecheolmarket-gift-shine-muscat-v2.png : 샤인머스켓 명절 선물세트 (철아농수산 취급)

표기 금지: 무인증 인증성 문구, 미확인 당도 관련 표현, 허위 후기·과장 수치,
상세 주소·개인 휴대폰 번호·입금 정보.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BG_PEAR = os.path.join(HERE, "gift-apple-pear-v2-bg.png")
BG_BUSA = os.path.join(HERE, "gift-apple-busa-v2-bg.png")
BG_MUSCAT = os.path.join(HERE, "gift-shine-muscat-v2-bg.png")

W = H = 1000
BAND_Y = 880

# palette — v1 브랜드 계열 유지 + v2 프리미엄 톤
INK = (40, 33, 28)
BODY = (92, 78, 66)
MUTED = (146, 130, 114)
APPLE = (176, 46, 44)       # 사과 붉은색 강조
APPLE_D = (146, 36, 36)
GREEN = (44, 92, 68)        # 브랜드 딥그린
GREEN_D = (30, 72, 52)      # 밴드 그라데이션 하단
GREEN_T = (30, 78, 56)      # 샤인머스켓 헤드라인 강조
GOLD = (182, 142, 76)
GOLD_L = (224, 196, 138)
WHITE = (255, 253, 248)
SOFT_WHITE = (226, 236, 226)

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


def fit_size(draw, text, size, maxw, serif=False):
    while size > 12 and tw(draw, text, F(size, serif)) > maxw:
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


def pill(base, xy, text, font, fg, bg, pad_x=22, pad_y=12, outline=None,
         stroke=0, outline_w=2):
    d0 = ImageDraw.Draw(base)
    w = tw(d0, text, font) + stroke * 2
    x, y = xy
    box = (x, y, x + w + pad_x * 2, y + font.size + pad_y * 2 + 4)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(
        box, radius=(box[3] - box[1]) // 2, fill=bg, outline=outline,
        width=outline_w if outline else 0)
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    ink_text(d, (x + pad_x, y + pad_y), text, font, fg, stroke)
    return box


def pill_right(base, right_x, y, text, font, fg, bg, pad_x=20, pad_y=11,
               stroke=0, outline=None):
    d0 = ImageDraw.Draw(base)
    w = tw(d0, text, font) + stroke * 2
    x0 = right_x - (w + pad_x * 2)
    return pill(base, (x0, y), text, font, fg, bg, pad_x=pad_x, pad_y=pad_y,
                outline=outline, stroke=stroke)


def fruit_mark(base, cx, cy, r):
    """브랜드 마크: 강조색 열매 + 위쪽 초록 잎 두 장 (v1과 동일)."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r * 0.05, cy - r * 1.55, cx + r * 0.95, cy - r * 0.85),
              fill=GREEN + (255,))
    d.ellipse((cx - r * 1.0, cy - r * 1.45, cx - r * 0.05, cy - r * 0.8),
              fill=(74, 122, 90, 255))
    d.ellipse((cx - r, cy - r * 0.9, cx + r, cy + r * 1.1),
              fill=(214, 92, 28, 255))
    d.ellipse((cx - r * 0.62, cy - r * 0.7, cx - r * 0.12, cy - r * 0.2),
              fill=(255, 190, 120, 110))
    base.alpha_composite(layer)


def check_icon(draw, cx, cy, r, fill, mark=WHITE):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
           (cx + r * 0.5, cy - r * 0.36)]
    draw.line(pts, fill=mark, width=max(3, int(r * 0.26)), joint="curve")


def whiten_apple_wedge(im):
    """사과 단면 과육(하얗고 투명한 아삭한 느낌) 화이트밸런스 보정.

    AI 원본(1024x1024)의 사과 단면 과육 영역만 골라 노란/크림 기를 줄이고
    중성에 가까운 밝은 흰색으로 올린다. 붉은 껍질과 그림자는 건드리지 않는다.
    """
    w0, h0 = im.size
    poly = [(250, 730), (272, 700), (330, 696), (400, 714), (460, 740),
            (520, 776), (562, 820), (544, 850), (482, 877), (421, 907),
            (350, 916), (283, 897), (240, 842), (233, 782)]
    m = Image.new("L", (w0, h0), 0)
    ImageDraw.Draw(m).polygon(poly, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(5))
    mask = np.array(m).astype(np.float32) / 255.0

    a = np.array(im).astype(np.float32)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    L = 0.299 * R + 0.587 * G + 0.114 * B
    skin = (R - G) > 42           # 붉은 껍질 제외
    dark = L < 95                   # 그림자·씨방 어두운 부분 제외
    sel = mask * (~skin).astype(np.float32) * (~dark).astype(np.float32)

    strength = 0.55
    Lt = np.clip(L * 1.055 + 3, 0, 255)
    target = np.stack([Lt, Lt, np.clip(Lt * 1.005 + 2, 0, 255)], axis=-1)
    new = a * (1 - sel[..., None] * strength) + target * (sel[..., None] * strength)
    return Image.fromarray(np.clip(new, 0, 255).astype(np.uint8))


def load_bg(path, shift_y=0):
    """배경 로드 → 1000x1000 RGBA. shift_y>0이면 상단을 이어 붙여 피사체를 아래로 내림."""
    im = Image.open(path).convert("RGB")
    if path == BG_BUSA:
        im = whiten_apple_wedge(im)
    im = im.resize((W, H), Image.LANCZOS).convert("RGBA")
    if shift_y > 0:
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        top_strip = im.crop((0, 0, W, 1)).resize((W, shift_y), Image.BILINEAR)
        canvas.paste(top_strip, (0, 0))
        canvas.paste(im.crop((0, 0, W, H - shift_y)), (0, shift_y))
        return canvas
    return im


def bottom_band(base, band_y, title, sub, right_top=None, right_bottom=None):
    Wb, Hb = base.size
    band = Image.new("RGBA", (Wb, Hb), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    for y in range(band_y, Hb):
        t = (y - band_y) / max(1, Hb - band_y - 1)
        c = tuple(int(GREEN[i] * (1 - t) + GREEN_D[i] * t) for i in range(3))
        bd.line([(0, y), (Wb, y)], fill=c + (250,))
    bd.rectangle((0, band_y, Wb, band_y + 5), fill=GOLD + (255,))
    bd.rectangle((0, band_y + 5, Wb, band_y + 6), fill=GOLD_L + (170,))
    base.alpha_composite(band)
    d = ImageDraw.Draw(base)

    right_w = 188
    f_title = fit_font(d, title, 35, Wb - 100 - right_w, serif=False)
    check_icon(d, 60, band_y + 57, 23, WHITE, mark=GREEN)
    ink_text(d, (98, band_y + 21), title, f_title, WHITE, 1)
    f_sub = fit_font(d, sub, 21, Wb - 100 - right_w, serif=False)
    ink_text(d, (100, band_y + 68), sub, f_sub, SOFT_WHITE, 0)

    if right_top:
        w, _, _ = ink_size(d, right_top, F(23), 1)
        ink_text(d, (Wb - 46 - w, band_y + 22), right_top, F(23), (255, 236, 200), 1)
    if right_bottom:
        w, _, _ = ink_size(d, right_bottom, F(20), 0)
        ink_text(d, (Wb - 46 - w, band_y + 68), right_bottom, F(20), SOFT_WHITE, 0)


def build_gift(item, out_name):
    base = load_bg(item["bg"], shift_y=item.get("shift", 0))
    d = ImageDraw.Draw(base)
    accent = item["accent"]
    accent_d = item["accent_dark"]

    # ---------- 상단: 브랜드 + 날짜 ----------
    fruit_mark(base, 64, 68, 15)
    d = ImageDraw.Draw(base)
    ink_text(d, (94, 48), "우리동네제철마켓", F(32), INK, 1)
    pill_right(base, 956, 42, "2027 설날 2월 7일(일)", F(22), WHITE, GREEN,
               pad_x=20, pad_y=11, stroke=1, outline=GOLD_L)
    d = ImageDraw.Draw(base)

    # ---------- 아이브로우 ----------
    eyebrow = item["eyebrow"]
    f_eye = F(27)
    ew, eh, _ = ink_size(d, eyebrow, f_eye, 1)
    ey = 110
    d.rounded_rectangle((46, ey + eh // 2 - 2, 46 + 44, ey + eh // 2 + 2),
                        radius=2, fill=GOLD)
    ink_text(d, (46 + 44 + 14, ey), eyebrow, f_eye, accent_d, 1)

    # ---------- 헤드라인 (세리프 2줄) ----------
    maxw = 720
    size = min(fit_size(d, item["h1"], 78, maxw, serif=True),
               fit_size(d, item["h2"], 78, maxw, serif=True))
    fh = F(size, serif=True)
    b1 = ink_text(d, (42, 150), item["h1"], fh, INK, 1)
    b2 = ink_text(d, (42, b1 + 12), item["h2"], fh, accent, 1)

    # ---------- 서브 + 디테일 ----------
    f_sub = fit_font(d, item["sub"], 30, 680, serif=False)
    sub_bottom = ink_text(d, (46, b2 + 24), item["sub"], f_sub, INK, 1)
    f_det = fit_font(d, item["detail"], 21, 620, serif=False)
    det_bottom = ink_text(d, (48, sub_bottom + 9), item["detail"], f_det, BODY, 0)

    # 오버플로 점검 (텍스트 블록이 하단 밴드와 겹치지 않아야 함)
    if det_bottom > BAND_Y - 20:
        WARN.append(f"{out_name}: text block bottom {det_bottom} too close to band")

    # ---------- 하단 보장 밴드 ----------
    bottom_band(base, BAND_Y, item["band_title"], item["band_sub"],
                right_top=item["right_top"], right_bottom=item["right_bottom"])

    assert base.size == (1000, 1000)
    out_path = os.path.join(OUT, out_name)
    base.convert("RGB").save(out_path, optimize=True)
    print("saved", out_path, base.size, "headline px", size,
          "sub_bottom", sub_bottom, "det_bottom", det_bottom)
    return out_path


ITEMS = [
    dict(
        key="apple-pear",
        bg=BG_PEAR,
        shift=0,
        accent=APPLE,
        accent_dark=APPLE_D,
        eyebrow="2027 설날 명절 선물세트",
        h1="안동·청송 부사 사과",
        h2="나주 배 5kg 혼합",
        sub="산지 직배송 · 5kg 혼합 실속 구성",
        detail="붉은 부사 사과와 깨끗한 나주 배, 산지에서 바로 보냅니다",
        band_title="산지 직배송 · 파손 100% 책임보장",
        band_sub="출고·배송 중 파손 시 사진 1장으로 즉시 재발송·환불",
        right_top="5kg 혼합",
        right_bottom="실속 구성",
        out="jecheolmarket-gift-apple-pear-v2.png",
    ),
    dict(
        key="apple-busa",
        bg=BG_BUSA,
        shift=0,
        accent=APPLE,
        accent_dark=APPLE_D,
        eyebrow="2027 설날 명절 선물세트",
        h1="산지 직송",
        h2="부사 사과 선물세트",
        sub="6~9과 실속 구성 · 산지 직배송",
        detail="윤기 흐르는 붉은 부사 사과, 산지에서 바로 보냅니다",
        band_title="산지 직배송 · 파손 100% 책임보장",
        band_sub="아삭한 식감과 산지 신선도 그대로",
        right_top="6~9과",
        right_bottom="실속 구성",
        out="jecheolmarket-gift-apple-busa-v2.png",
    ),
    dict(
        key="shine-muscat",
        bg=BG_MUSCAT,
        shift=130,
        accent=GREEN_T,
        accent_dark=GREEN_T,
        eyebrow="2027 설날 명절 선물세트",
        h1="프리미엄",
        h2="샤인머스켓 선물세트",
        sub="산지 직배송 · 실속 구성",
        detail="탱글하고 윤기 흐르는 연두빛 샤인머스켓",
        band_title="산지 직배송 · 파손 100% 책임보장",
        band_sub="출고·배송 중 파손 시 사진 1장으로 즉시 재발송·환불",
        right_top="샤인머스켓",
        right_bottom="실속 구성",
        out="jecheolmarket-gift-shine-muscat-v2.png",
    ),
]


if __name__ == "__main__":
    for it in ITEMS:
        build_gift(it, it["out"])
    if WARN:
        print("WARN:")
        for w in WARN:
            print(" -", w)
    else:
        print("no overflow warnings")
