# -*- coding: utf-8 -*-
"""우리동네제철마켓 홈페이지(jecheolmarket/index.html)용 순수 과일 사진 최적화 + OG 이미지 생성.

입력 (2026-12-21 대표님 최종 확정 뮤즈(똑똑이) 제작 1600x1600 순수 과일 원본 3종):
- promo/jecheolmarket/jecheolmarket-base-apple-pear.png
- promo/jecheolmarket/jecheolmarket-base-apple-busa.png
- promo/jecheolmarket/jecheolmarket-base-shine-muscat.png

출력 (jecheolmarket/images/):
- jecheolmarket-hero-apple-pear.webp / .jpg   (1000x1000, 히어로 대표 사진)
- jecheolmarket-item-apple-pear.webp / .jpg    (800x800, 품목 섹션 사과·배)
- jecheolmarket-item-apple-busa.webp / .jpg    (800x800, 품목 섹션 부사 사과)
- jecheolmarket-item-shine-muscat.webp / .jpg  (800x800, 품목 섹션 샤인머스켓)
- jecheolmarket-og.jpg                        (1200x630, OG/Twitter/JSON-LD 대표 이미지)

원칙: 원본에 글자·로고·포장재가 없으므로 그대로 유지하고(순수 과일), 리사이즈·포맷 변환만 한다.
OG 이미지만 브랜드 문구를 얹은 대표 카드로 조판한다(금지어·미확정 스펙 문구 없음).
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROMO = os.path.dirname(HERE)                      # .../promo/jecheolmarket
REPO = os.path.dirname(os.path.dirname(PROMO))    # .../hub-clone
SITE_IMG = os.path.join(REPO, "jecheolmarket", "images")
os.makedirs(SITE_IMG, exist_ok=True)

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")

BASE = {
    "apple-pear": os.path.join(PROMO, "jecheolmarket-base-apple-pear.png"),
    "apple-busa": os.path.join(PROMO, "jecheolmarket-base-apple-busa.png"),
    "shine-muscat": os.path.join(PROMO, "jecheolmarket-base-shine-muscat.png"),
}


def save_variants(src, name, size):
    im = Image.open(src).convert("RGB")
    im = im.resize((size, size), Image.LANCZOS)
    webp = os.path.join(SITE_IMG, name + ".webp")
    jpg = os.path.join(SITE_IMG, name + ".jpg")
    im.save(webp, "WEBP", quality=82, method=6)
    im.save(jpg, "JPEG", quality=86, optimize=True, progressive=True)
    print(f"{name}: webp {os.path.getsize(webp)//1024}KB, jpg {os.path.getsize(jpg)//1024}KB")


# ---------- 1) 사이트용 경량 이미지 ----------
save_variants(BASE["apple-pear"], "jecheolmarket-hero-apple-pear", 1000)
save_variants(BASE["apple-pear"], "jecheolmarket-item-apple-pear", 800)
save_variants(BASE["apple-busa"], "jecheolmarket-item-apple-busa", 800)
save_variants(BASE["shine-muscat"], "jecheolmarket-item-shine-muscat", 800)


# ---------- 2) OG 대표 이미지 (1200x630) ----------
W, H = 1200, 630
PAPER = (250, 250, 252)       # 원본 사진 흰 배경과 같은 계열
INK = (43, 33, 24)
INK2 = (90, 75, 60)
MUTED = (123, 107, 90)
CITRUS = (222, 122, 43)
CITRUS_D = (181, 84, 20)
LEAF = (62, 94, 72)
WOOD = (138, 90, 54)


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_ink(draw, xy, text, fnt, fill, stroke=0, anchor="la"):
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    if anchor == "ma":
        x -= w / 2
    elif anchor == "ra":
        x -= w
    draw.text((x - bbox[0], y - bbox[1]), text, font=fnt, fill=fill,
              stroke_width=stroke, stroke_fill=fill)
    return w, h


canvas = Image.new("RGB", (W, H), PAPER)
draw = ImageDraw.Draw(canvas)

# 오른쪽: 순수 과일 대표 사진(사과·배) 600x600 — 원본 사진 흰 배경 그대로
photo = Image.open(BASE["apple-pear"]).convert("RGB").resize((600, 600), Image.LANCZOS)
canvas.paste(photo, (600, 15))

# 왼쪽: 브랜드 마크 + 문구
# 브랜드 과일 마크 (히어로/파비콘과 같은 계열의 작은 열매 심볼)
mx, my, r = 86, 96, 15
draw.ellipse((mx - r * 0.2, my - r * 1.75, mx + r * 0.85, my - r * 0.95), fill=LEAF)
draw.ellipse((mx - r * 1.0, my - r * 1.0, mx + r * 1.0, my + r * 1.0), fill=CITRUS)
draw.ellipse((mx - r * 0.55, my - r * 0.55, mx - r * 0.05, my - r * 0.05), fill=(248, 192, 139))

f_brand = font(SERIF, 36)
draw_ink(draw, (120, 76), "우리동네제철마켓", f_brand, INK, stroke=1)
draw_ink(draw, (121, 124), "부산 기장 · 산지 직송 제철 농산물", font(SANS, 21), MUTED)

# 메인 문구 (히어로 제목과 동일한 메시지)
f_h1 = font(SERIF, 50)
draw_ink(draw, (64, 238), "좋은 제철은,", f_h1, INK, stroke=1)
draw_ink(draw, (64, 312), "산지에서 바로", f_h1, CITRUS_D, stroke=1)
draw_ink(draw, (64 + draw.textlength("산지에서 바로", font=f_h1), 312), " 옵니다.", f_h1, INK, stroke=1)

# 설명
f_sub = font(SANS, 22)
draw_ink(draw, (64, 412), "2027 설 시즌을 함께할 농가·영농조합 제휴 문의", f_sub, INK2)

# 하단 구분선 + 문의처
draw.line((64, 512, 540, 512), fill=(233, 222, 203), width=2)
draw_ink(draw, (64, 536), "sunbeamforyou@naver.com", font(SANS, 22), WOOD, stroke=0)

# 가장자리 아주 은은한 테두리 (밝은 배경 위에서 카드 경계)
draw.rectangle((0, 0, W - 1, H - 1), outline=(233, 222, 203), width=2)

og_path = os.path.join(SITE_IMG, "jecheolmarket-og.jpg")
canvas.save(og_path, "JPEG", quality=90, optimize=True, progressive=True)
print(f"jecheolmarket-og.jpg: {os.path.getsize(og_path)//1024}KB ({W}x{H})")

# PNG 원본도 함께 보관(소스 검수용)
og_png = os.path.join(PROMO, "jecheolmarket-og-1200x630-20261221.png")
canvas.save(og_png, "PNG")
print("saved", og_png)
