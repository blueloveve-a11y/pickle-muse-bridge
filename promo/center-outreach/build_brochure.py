#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A4 1장 기관 홈티(방문) 치료 안내문 생성 스크립트.
실행: python3 promo/center-outreach/build_brochure.py
결과: promo/center-outreach/hometi_facility_brochure.png (2480x3508, 300dpi)
"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

W, H = 2480, 3508
M = 160
CW = W - M * 2

CREAM = (253, 250, 244)
INK = (56, 50, 46)
SUB = (108, 96, 88)
GREEN = (44, 96, 82)
GREEN_SOFT = (232, 240, 234)
CORAL = (198, 116, 88)
CORAL_SOFT = (250, 235, 226)
BAND = (247, 240, 231)
LINE = (231, 220, 208)
WHITE = (255, 255, 255)

_fonts = {}
def F(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]

def sans(size): return F(SANS, size)
def serif(size): return F(SERIF, size)

NO_START = set(".,!?、。·)]}」』’”%")
NO_END = set("([{「『‘“")

def wrap(text, font, max_w):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        trial = cur + ch
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if ch in NO_START and cur:
                cur = trial
                continue
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines

def tracked(d, xy, s, font, fill, gap):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + gap
    return x

def para(d, xy, s, font, max_w, fill=SUB, lh=1.55, bold=0):
    x, y = xy
    for ln in wrap(s, font, max_w):
        d.text((x, y), ln, font=font, fill=fill, stroke_width=bold, stroke_fill=fill)
        y += int(font.size * lh)
    return y

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---------- 배경 장식 ----------
d.ellipse([W - 520, -260, W + 260, 520], fill=(250, 243, 232))
d.ellipse([-300, H - 620, 420, H + 100], fill=(247, 240, 228))

y = 172

# ---------- 헤더 ----------
tracked(d, (M, y), "정관언어발달센터", sans(34), GREEN, 6)
tracked(d, (M + 300, y), "·", sans(34), CORAL, 0)
tracked(d, (M + 335, y), "해오름아동발달센터", sans(34), GREEN, 6)
y += 64

d.text((M, y), "아이 곁으로 찾아가는 치료", font=serif(88), fill=INK,
       stroke_width=2, stroke_fill=INK)
y += 112
d.text((M, y), "홈티(기관 방문) 치료 안내", font=serif(56), fill=GREEN,
       stroke_width=1, stroke_fill=GREEN)
y += 102

y = para(d, (M, y), "이동이 어려운 아이들을 위해, 치료사가 직접 기관으로 찾아갑니다.",
         sans(40), 1950, fill=SUB, lh=1.5)

# ---------- 표지 일러스트 ----------
y += 28
BAN_H = 490
src = Image.open(os.path.join(BASE, "hometi-cover-illus.png")).convert("RGB")
sw, sh = src.size
crop_h = int(sw / (CW / BAN_H))
top = 186
crop = src.crop((0, top, sw, min(sh, top + crop_h)))
crop = crop.resize((CW, BAN_H), Image.LANCZOS)

r = 34
mask = Image.new("L", (CW, BAN_H), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW, BAN_H], radius=r, fill=255)
img.paste(crop, (M, y), mask)
d.rounded_rectangle([M, y, M + CW, y + BAN_H], radius=r, outline=(226, 214, 200), width=3)
y += BAN_H + 46

# ---------- 핵심 안내 박스 ----------
BOX_H = 366
d.rounded_rectangle([M, y, M + CW, y + BOX_H], radius=26, fill=BAND)
d.rounded_rectangle([M, y, M + 12, y + BOX_H], radius=6, fill=CORAL)

bx = M + 56
by = y + 44
tracked(d, (bx, by), "가장 중요한 안내", sans(28), CORAL, 4)
by += 52
d.text((bx, by), "치료사가 직접 기관으로 찾아가 수업을 실시합니다",
       font=serif(62), fill=INK, stroke_width=1, stroke_fill=INK)
by += 92
para(d, (bx, by),
     "꾸준히 치료를 받아야 하는데 움직이기 불편하거나, 시설 일정과 시간이 맞지 않아 센터 내원이 어려운 경우가 있습니다. 그런 아이들을 위해 치료사가 시설로 찾아가 아이에게 맞춘 수업을 진행합니다.",
     sans(36), CW - 130, fill=(92, 80, 72), lh=1.52)
y += BOX_H + 34

# ---------- 센터 치료 영역 ----------
d.text((M, y), "센터에서 진행하는 치료", font=serif(50), fill=GREEN,
       stroke_width=1, stroke_fill=GREEN)
y += 78

CARDS = [
    ("언어치료", "발음·어휘·문장, 대화 주고받기", "speech"),
    ("놀이치료", "놀이로 마음 표현, 관계와 정서", "blocks"),
    ("감각통합", "감각 조절, 신체 협응과 집중", "venn"),
    ("인지·발달", "주의집중·기억·문제해결", "bulb"),
]
gap = 24
cw = (CW - gap * 3) // 4
ch = 300

def icon(kind, cx, cy, color, soft):
    lw = 6
    if kind == "speech":
        d.rounded_rectangle([cx - 40, cy - 34, cx + 40, cy + 16], radius=14, fill=color)
        d.polygon([(cx - 16, cy + 10), (cx + 4, cy + 10), (cx - 18, cy + 36)], fill=color)
        d.line([cx - 20, cy - 14, cx + 20, cy - 14], fill=soft, width=6)
        d.line([cx - 20, cy - 2, cx + 6, cy - 2], fill=soft, width=6)
    elif kind == "blocks":
        d.rounded_rectangle([cx - 40, cy + 0, cx - 4, cy + 36], radius=8, fill=color)
        d.rounded_rectangle([cx + 4, cy + 0, cx + 40, cy + 36], radius=8, outline=color, width=lw)
        d.rounded_rectangle([cx - 18, cy - 40, cx + 18, cy - 4], radius=8, outline=color, width=lw)
        d.ellipse([cx - 8, cy - 30, cx + 8, cy - 14], fill=soft)
    elif kind == "venn":
        r_ = 30
        for dx in (-18, 18):
            d.ellipse([cx + dx - r_, cy + 2 - r_, cx + dx + r_, cy + 2 + r_], outline=color, width=lw)
        d.ellipse([cx - r_, cy - 30 - r_ + 2, cx + r_, cy - 30 + r_ + 2], outline=color, width=lw)
    elif kind == "art":
        d.rounded_rectangle([cx - 42, cy - 32, cx + 42, cy + 32], radius=8, outline=color, width=lw)
        d.ellipse([cx + 14, cy - 22, cx + 30, cy - 6], fill=color)
        d.polygon([(cx - 34, cy + 28), (cx - 6, cy - 8), (cx + 14, cy + 28)], fill=color)
        d.polygon([(cx + 2, cy + 28), (cx + 18, cy + 10), (cx + 34, cy + 28)], fill=color)
    elif kind == "bulb":
        d.ellipse([cx - 26, cy - 44, cx + 26, cy + 8], outline=color, width=lw)
        d.rounded_rectangle([cx - 12, cy + 12, cx + 12, cy + 22], radius=4, fill=color)
        d.rounded_rectangle([cx - 9, cy + 26, cx + 9, cy + 34], radius=4, fill=color)
        for (ax, ay, bx2, by2) in ((-44, -22, -56, -28), (44, -22, 56, -28), (0, -58, 0, -70)):
            d.line([cx + ax, cy + ay, cx + bx2, cy + by2], fill=color, width=5)

for i, (title, body, ic) in enumerate(CARDS):
    x = M + i * (cw + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=22, fill=WHITE, outline=LINE, width=3)
    col = GREEN if i % 2 == 0 else CORAL
    bg = GREEN_SOFT if i % 2 == 0 else CORAL_SOFT
    d.ellipse([x + 40, y + 32, x + 40 + 104, y + 32 + 104], fill=bg)
    icon(ic, x + 92, y + 84, col, bg)
    d.text((x + 40, y + 164), title, font=sans(42), fill=INK, stroke_width=1, stroke_fill=INK)
    para(d, (x + 40, y + 220), body, sans(31), cw - 76, fill=SUB, lh=1.45)

y += ch + 44

# ---------- 홈티치료 영역 (신설) ----------
d.rounded_rectangle([M, y, M + CW, y + 290], radius=26, fill=GREEN_SOFT)
d.text((M + 42, y + 26), "홈티치료 영역", font=serif(50), fill=GREEN,
       stroke_width=1, stroke_fill=GREEN)
d.text((M + 42 + serif(50).getlength("홈티치료 영역") + 34, y + 40),
       "기관으로 찾아가 진행하는 두 영역", font=sans(28), fill=(88, 118, 104))
y += 104

HOMETI = [
    ("언어치료", "아이의 생활 공간에서 언어 자극과 상호작용", "speech"),
    ("미술심리치료", "그림·만들기로 마음 표현, 정서 안정", "art"),
]
hgap = 24
hw = (CW - hgap - 84) // 2
hh = 160
for i, (title, body, ic) in enumerate(HOMETI):
    x = M + 42 + i * (hw + hgap)
    col = GREEN if i == 0 else CORAL
    bg = GREEN_SOFT if i == 0 else CORAL_SOFT
    d.rounded_rectangle([x, y, x + hw, y + hh], radius=22, fill=WHITE, outline=(214, 226, 216), width=3)
    d.ellipse([x + 34, y + 34, x + 34 + 96, y + 34 + 96], fill=bg)
    icon(ic, x + 82, y + 82, col, bg)
    d.text((x + 148, y + 32), title, font=sans(42), fill=INK, stroke_width=1, stroke_fill=INK)
    para(d, (x + 148, y + 92), body, sans(29), hw - 190, fill=SUB, lh=1.4)
y += hh + 60
d.text((M, y), "치료 목표는 보호자와 시설 담당자께 함께 공유드리고, 아이의 변화도 나눕니다.",
       font=sans(30), fill=SUB)
y += 72

# ---------- 지원 서비스 ----------
d.text((M, y), "이용하실 수 있는 지원", font=serif(50), fill=GREEN,
       stroke_width=1, stroke_fill=GREEN)
y += 78

ROWS = [
    ("부산광역시교육청 치료지원(마중물카드)",
     "유치원·학교에 다니는 특수교육대상자 중 치료지원이 필요한 아이 · 월 최대 16만 원 범위(기관이용형·가정방문형)"),
    ("발달재활서비스",
     "장애아동, 그리고 발달지연이 있는 영유아 · 소득 기준에 따라 지원"),
    ("그 밖의 지원",
     "지역사회서비스투자사업 등 아이에게 맞는 지원을 함께 확인해 드립니다"),
]
row_h = 102
for i, (t, b) in enumerate(ROWS):
    ry = y + i * row_h
    d.ellipse([M + 2, ry + 28, M + 18, ry + 44], fill=CORAL)
    d.text((M + 46, ry + 12), t, font=sans(36), fill=INK, stroke_width=1, stroke_fill=INK)
    para(d, (M + 46, ry + 62), b, sans(29), CW - 60, fill=SUB, lh=1.4)
y += row_h * len(ROWS) + 34
y = para(d, (M, y), "지원 대상과 금액은 해마다 기준이 달라질 수 있습니다. 장애 등록 여부와 관계없이 상담은 가능하며, 아이에게 맞는 방법을 함께 찾아드립니다.",
         sans(27), CW, fill=(134, 122, 112), lh=1.4)
y += 30

# ---------- 진행 절차 ----------
steps = ["전화 상담", "아이 상태·일정 확인", "지원 서비스 확인", "기관 방문 수업 시작"]
strip_h = 108
d.rounded_rectangle([M, y, M + CW, y + strip_h], radius=20, fill=GREEN_SOFT)
n = len(steps)
seg = (CW - 80) // n
for i, s in enumerate(steps):
    cx = M + 40 + seg * i + 24
    d.ellipse([cx, y + 24, cx + 44, y + 68], fill=GREEN)
    d.text((cx + 22, y + 32), str(i + 1), font=sans(28), fill=WHITE, anchor="ma")
    d.text((cx + 60, y + 30), s, font=sans(30), fill=(40, 72, 62))
    if i < n - 1:
        ax = cx + 60 + sans(30).getlength(s) + 18
        d.line([ax, y + 46, ax + 24, y + 46], fill=(150, 178, 166), width=4)
        d.polygon([(ax + 24, y + 40), (ax + 24, y + 52), (ax + 34, y + 46)], fill=(150, 178, 166))
y += strip_h + 30

d.text((M, y), "부산 기장·반송 지역 장애인거주시설 · 아동보호시설과 함께 방문 치료를 진행하고 있습니다.",
       font=sans(29), fill=(124, 112, 102))

# ---------- 푸터: 기관 연락처 카드 + 원장 프로필 카드 ----------
FH = 330
fy = H - M - FH
GAP = 30
LW = 1234                      # 왼쪽 기관 카드 폭
RW = CW - LW - GAP             # 오른쪽 원장 프로필 카드 폭
LX, RX = M, M + LW + GAP

# 왼쪽: 기관 연락처 (짙은 초록)
d.rounded_rectangle([LX, fy, LX + LW, fy + FH], radius=26, fill=(44, 90, 78))
pad = 46
col_w = (LW - pad * 2 - 62) // 2
for i, (nm, tel, addr) in enumerate((
        ("정관언어발달센터", "051-727-2088", "부산 기장군 정관읍 정관로 391, 5층"),
        ("해오름아동발달센터", "051-724-7942", "부산 기장군 기장읍 읍내로 92, 6층"))):
    cx = LX + pad + i * (col_w + 62)
    d.text((cx, fy + 50), nm, font=serif(34), fill=(255, 251, 244),
           stroke_width=1, stroke_fill=(255, 251, 244))
    d.text((cx, fy + 100), tel, font=sans(32), fill=(255, 251, 244))
    d.text((cx, fy + 146), addr, font=sans(23), fill=(206, 224, 215))

d.line([LX + pad, fy + 208, LX + LW - pad, fy + 208], fill=(78, 120, 108), width=2)
d.text((LX + pad, fy + 226), "요청하시면 직접 찾아뵙고 인사드리며 자세히 설명드리겠습니다.",
       font=serif(30), fill=(255, 251, 244))
d.text((LX + pad, fy + 276), "공식 블로그  blog.naver.com/sunbeamforyou",
       font=sans(23), fill=(190, 212, 202))

# 오른쪽: 원장 프로필 (명함형 흰 카드)
d.rounded_rectangle([RX, fy, RX + RW, fy + FH], radius=26, fill=WHITE,
                    outline=(226, 214, 200), width=3)
d.rounded_rectangle([RX + 44, fy + 46, RX + 50, fy + 132], radius=3, fill=CORAL)
wx = RX + 70
tracked(d, (wx, fy + 44), "원 장", sans(21), CORAL, 8)
d.text((wx, fy + 78), "허승룡", font=serif(56), fill=INK, stroke_width=1, stroke_fill=INK)
d.text((wx, fy + 164), "정관언어발달센터 · 해오름아동발달센터 원장", font=sans(25), fill=SUB)
d.text((wx, fy + 204), "1급 언어재활사 · 부산가톨릭대학교 언어청각치료학과 겸임교수", font=sans(24), fill=GREEN)
d.line([wx, fy + 256, RX + RW - 44, fy + 256], fill=LINE, width=2)
d.text((wx, fy + 270), "정관 051-727-2088 · 해오름 051-724-7942", font=sans(22),
       fill=(92, 80, 72))

png_path = os.path.join(BASE, "hometi_facility_brochure.png")
img.save(png_path, dpi=(300, 300))
img.convert("RGB").save(os.path.join(BASE, "hometi_facility_brochure.pdf"), "PDF",
                        resolution=300, quality=95)
print("saved png+pdf; content_end_y=", y, "footer_y=", fy, "gap=", fy - y - 40)
