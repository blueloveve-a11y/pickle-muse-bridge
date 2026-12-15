#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처(VoiceVoucher) B2B 영업 카드뉴스 4컷 + ROI 요약 카드.

Noto Sans / Noto Serif CJK KR 직접 조판 (한글 깨짐 0%).
팔레트: 크림 #FAF7F2 · 세이지그린 #4D7C6F · 살구 #E8997A · 딥차콜 #24322E
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

F_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
F_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

CREAM   = (250, 247, 242)
SAGE    = (77, 124, 111)
SAGE_D  = (58, 96, 86)
SAGE_T  = (231, 239, 234)
APRI    = (232, 153, 122)
APRI_D  = (203, 121, 91)
APRI_T  = (251, 233, 224)
CHAR    = (36, 50, 46)
SOFT    = (78, 94, 87)
MUTED   = (128, 141, 134)
LINE    = (227, 222, 211)
WHITE   = (255, 255, 255)

_fc = {}


def font(path, size):
    key = (path, size)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(path, size)
    return _fc[key]


def sans(size):
    return font(F_SANS, size)


def serif(size):
    return font(F_SERIF, size)


def tlen(d, s, f, tracking=0):
    if tracking:
        return sum(d.textlength(c, font=f) for c in s) + tracking * (len(s) - 1)
    return d.textlength(s, font=f)


def txt(d, xy, s, f, fill=CHAR, anchor="la", tracking=0, bold=0):
    """Draw one line. tracking = extra px between chars, bold = stroke width."""
    x, y = xy
    sw = bold
    if tracking == 0:
        d.text((x, y), s, font=f, fill=fill, anchor=anchor,
               stroke_width=sw, stroke_fill=fill)
        return tlen(d, s, f)
    total = tlen(d, s, f, tracking)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor="l" + anchor[1],
               stroke_width=sw, stroke_fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return total


def wrap(d, s, f, max_w, tracking=0):
    """Greedy Korean/word wrap. Keeps words whole; splits a word only if too wide."""
    out = []
    for para_txt in s.split("\n"):
        words = para_txt.split(" ")
        cur = ""
        for w in words:
            cand = (cur + " " + w).strip()
            if tlen(d, cand, f, tracking) <= max_w or not cur:
                if not cur and tlen(d, w, f, tracking) > max_w:
                    piece = ""
                    for ch in w:
                        if tlen(d, piece + ch, f, tracking) <= max_w:
                            piece += ch
                        else:
                            out.append(piece)
                            piece = ch
                    cur = piece
                else:
                    cur = cand
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def para(d, xy, s, f, max_w, lh, fill=CHAR, tracking=0, bold=0, anchor="la"):
    x, y = xy
    lines = wrap(d, s, f, max_w, tracking)
    for ln in lines:
        txt(d, (x, y), ln, f, fill, anchor=anchor, tracking=tracking, bold=bold)
        y += lh
    return y, len(lines)


def heart(d, x, y, w, fill=SAGE):
    """작은 새싹 하트 엠블럼."""
    r = w / 2.0
    d.ellipse([x, y, x + r * 1.06, y + r * 1.06], fill=fill)
    d.ellipse([x + r * 0.94, y, x + r * 2, y + r * 1.06], fill=fill)
    d.polygon([(x + r * 0.02, y + r * 0.62), (x + r * 1.98, y + r * 0.62),
               (x + r, y + r * 2.0)], fill=fill)


def check(d, cx, cy, r=13, color=SAGE, w=3):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)
    d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.08, cy + r * 0.40),
            (cx + r * 0.50, cy - r * 0.40)], fill=color, width=w, joint="curve")


def arrow(d, x1, x2, y, color=SAGE, w=4):
    d.line([(x1, y), (x2 - 14, y)], fill=color, width=w)
    d.polygon([(x2, y), (x2 - 18, y - 11), (x2 - 18, y + 11)], fill=color)


def bg(w, h, blobs=()):
    img = Image.new("RGB", (w, h), CREAM)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry, col, alpha) in blobs:
        dl.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (alpha,))
    return Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")


def card_rect(d, box, r=26, fill=WHITE, outline=LINE, w=2, shadow=(238, 234, 226), off=4):
    d.rounded_rectangle([box[0] + off, box[1] + off + 2, box[2] + off, box[3] + off + 2],
                        r, fill=shadow)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)


def brand_row(d, w, label=None):
    """하트 + 한글 브랜드 + 영문 워드마크. 폭을 재서 겹치지 않게 배치."""
    heart(d, 88, 86, 30)
    wb = txt(d, (140, 82), "보이스바우처", serif(35), CHAR, bold=1)
    txt(d, (140 + wb + 16, 100), "VOICEVOUCHER", sans(17), MUTED, tracking=4)
    if label:
        txt(d, (w - 88, 100), label, sans(21), MUTED, anchor="ra")


def kicker(d, w, label, num):
    heart(d, 88, 90, 24)
    txt(d, (128, 90), label, sans(23), SOFR if False else SOFT, tracking=2)
    if num:
        txt(d, (w - 88, 92), num, sans(21), MUTED, anchor="ra")


def footer(d, w, left, right="보이스바우처", y=972):
    d.rectangle([88, y - 26, w - 88, y - 24], fill=LINE)
    txt(d, (88, y), left, sans(20), MUTED)
    txt(d, (w - 88, y), right, sans(20), SAGE, anchor="ra")


def save(img, name):
    p = os.path.join(OUT, name)
    img.save(p, "PNG", optimize=True)
    print("saved", p, img.size, os.path.getsize(p) // 1024, "KB")


# ------------------------------------------------------------------ card 1
def card1():
    W = H = 1080
    img = bg(W, H, [(1010, 110, 300, 300, APRI, 20), (50, 1020, 360, 300, SAGE, 14)])
    d = ImageDraw.Draw(img)

    brand_row(d, W, "발달센터 전용 행정 자동화")

    y = 214
    txt(d, (88, y), "월말 엑셀 올리면", serif(78), CHAR, bold=1)
    txt(d, (88, y + 100), "HWP 사유서 1쪽", serif(78), CHAR, bold=1)
    wl = txt(d, (88, y + 200), "자동 완성", serif(78), SAGE, bold=1)
    d.rectangle([88, y + 296, 88 + wl, y + 304], fill=APRI)

    para(d, (88, 548), "발달재활·지역사회서비스 본인부담금부터\n교육청 마중물 서류까지 한 번에 정리합니다.",
         sans(27), 884, 44, SOFT)

    # illustration: excel -> hwp document
    tile = [88, 672, 258, 842]
    card_rect(d, tile, 22, WHITE, LINE, 3, (237, 232, 222), 4)
    gx0, gy0, gx1, gy1 = 110, 704, 236, 820
    d.rectangle([gx0, gy0, gx1, gy1], fill=SAGE_T)
    for i in range(1, 4):
        yy = gy0 + (gy1 - gy0) * i / 4
        d.line([(gx0, yy), (gx1, yy)], fill=WHITE, width=3)
    for i in range(1, 3):
        xx = gx0 + (gx1 - gx0) * i / 3
        d.line([(xx, gy0), (xx, gy1)], fill=WHITE, width=3)
    txt(d, (88, 858), "월말 엑셀 1회 업로드", sans(21), MUTED)

    arrow(d, 286, 352, 757, SAGE)

    doc = [374, 650, 582, 916]
    card_rect(d, doc, 20, WHITE, SAGE_T, 3, (236, 231, 221), 5)
    txt(d, (doc[0] + 26, doc[1] + 26), "사유서", serif(28), CHAR, bold=1)
    d.rectangle([doc[0] + 26, doc[1] + 82, doc[0] + 116, doc[1] + 85], fill=LINE)
    for i in range(6):
        yy = doc[1] + 108 + i * 28
        d.rectangle([doc[0] + 26, yy, doc[2] - 26 - (34 if i % 3 == 2 else 0), yy + 8],
                    fill=(235, 240, 235))
    # "1쪽" badge, inside the document's top-right corner
    bcx, bcy, br = doc[2] - 48, doc[1] + 48, 38
    d.ellipse([bcx - br, bcy - br, bcx + br, bcy + br], fill=APRI)
    lbl = "1쪽"
    lw = tlen(d, lbl, sans(24))
    txt(d, (bcx - lw / 2, bcy - 30), lbl, sans(24), WHITE)

    # right side checklist
    cx, cy = 636, 700
    for s in ("연속 수업은 자동 제외", "시간 겹침·보강·소급 판별", "일괄결제 사유까지 작성"):
        check(d, cx + 13, cy + 15, 13, SAGE)
        txt(d, (cx + 44, cy), s, sans(23), SOFT)
        cy += 56
    txt(d, (cx, cy + 26), "HWP 1쪽 · 인쇄 규격 그대로", sans(22), SAGE, bold=1)

    footer(d, W, "센터 맞춤 수주형 · 일시불 140만 원", "01 / 04", 972)
    save(img, "voicevoucher-card-1.png")


# ------------------------------------------------------------------ card 2
def card2():
    W = H = 1080
    img = bg(W, H, [(1070, 990, 340, 300, SAGE, 16), (20, 110, 300, 260, APRI, 16)])
    d = ImageDraw.Draw(img)

    kicker(d, W, "월말의 밤", "02 / 04")
    txt(d, (88, 194), "월말마다,", serif(74), CHAR, bold=1)
    txt(d, (88, 290), "밤을 새웁니다", serif(74), APRI_D, bold=1)
    para(d, (88, 404), "사유서와 일지가 한꺼번에 몰리는 마지막 주.", sans(26), 884, 40, SOFT)

    rows = [
        ("01", "보강·소급·일괄결제 사유서",
         "어떤 건 연속 수업이고, 어떤 건 시간이 겹친 건지 하나씩 다시 확인합니다."),
        ("02", "회기별 치료 일지",
         "밀린 일지를 몰아 쓰면 문장이 다 비슷해지고, 그걸 또 고쳐 씁니다."),
        ("03", "보호자 서명·작성 여부",
         "누가 아직 안 냈는지, 매달 처음부터 명단을 훑어야 합니다."),
    ]
    y = 470
    for no, title, desc in rows:
        card_rect(d, [88, y, W - 88, y + 142], 22, WHITE, LINE, 2, (238, 234, 226), 4)
        d.ellipse([120, y + 28, 172, y + 80], fill=APRI_T)
        nw = tlen(d, no, sans(26))
        txt(d, (146 - nw / 2, y + 38), no, sans(26), APRI_D, bold=1)
        txt(d, (196, y + 20), title, sans(31), CHAR, bold=1)
        para(d, (196, y + 72), desc, sans(23), 750, 33, MUTED)
        y += 156

    footer(d, W, "이 세 가지가 매달 반복됩니다", "보이스바우처", 972)
    save(img, "voicevoucher-card-2.png")


# ------------------------------------------------------------------ card 3
def card3():
    W = H = 1080
    img = bg(W, H, [(1030, 40, 320, 280, SAGE, 16), (20, 1060, 300, 240, APRI, 14)])
    d = ImageDraw.Draw(img)

    kicker(d, W, "그래서 만든 세 가지", "03 / 04")
    txt(d, (88, 180), "행정은 시스템이,", serif(66), CHAR, bold=1)
    txt(d, (88, 264), "치료는 원장님이.", serif(66), SAGE, bold=1)
    para(d, (88, 370), "센터에서 매달 실제로 쓰는 기능만 담았습니다.", sans(25), 884, 38, SOFT)

    blocks = [
        ("01", "월말 엑셀 → HWP 1쪽 맞춤",
         "연속 수업은 제외하고, 시간 겹침·보강·소급·일괄결제 사유를 자동으로 판별해 작성합니다."),
        ("02", "음성·단어 메모 → 2~3줄 임상 일지",
         "치료사가 폰이나 PC에 남긴 메모를 AI가 상투구 없이 회기별 문장으로 정리합니다."),
        ("03", "작성률·서명률 한눈에",
         "일지 작성률과 보호자 서명 진행률을 %로 보여주고, 미작성·미등록만 걸러 줍니다."),
    ]
    y = 430
    for no, title, desc in blocks:
        card_rect(d, [88, y, W - 88, y + 146], 22, WHITE, LINE, 2, (238, 234, 226), 4)
        d.ellipse([116, y + 26, 168, y + 78], fill=(224, 234, 228))
        nw = tlen(d, no, sans(26))
        txt(d, (142 - nw / 2, y + 36), no, sans(26), SAGE_D, bold=1)
        txt(d, (196, y + 18), title, sans(31), CHAR, bold=1)
        para(d, (196, y + 68), desc, sans(23), 744, 33, SOFT)
        y += 172

    footer(d, W, "발달재활 · 지역사회서비스 · 교육청 마중물 통합", "보이스바우처", 972)
    save(img, "voicevoucher-card-3.png")


# ------------------------------------------------------------------ card 4
def card4():
    W = H = 1080
    img = bg(W, H, [(1060, 1050, 380, 320, APRI, 20), (10, 60, 280, 240, SAGE, 14)])
    d = ImageDraw.Draw(img)

    kicker(d, W, "도입 안내", "04 / 04")
    txt(d, (88, 178), "구독료 없이", serif(66), CHAR, bold=1)
    txt(d, (88, 262), "우리 센터 전용으로", serif(66), SAGE, bold=1)

    card = [88, 380, W - 88, 716]
    card_rect(d, card, 30, WHITE, SAGE_T, 3, (237, 232, 222), 5)

    px = 136
    txt(d, (px, 410), "정가", sans(24), MUTED)
    wreg = txt(d, (px + 50, 406), "1,700,000원", sans(32), MUTED)
    d.line([(px + 50, 428), (px + 50 + wreg, 428)], fill=MUTED, width=3)

    txt(d, (px - 6, 460), "1,400,000", serif(92), SAGE, bold=1)
    wnum = tlen(d, "1,400,000", serif(92))
    txt(d, (px + wnum + 16, 486), "원", serif(38), SAGE, bold=1)

    chip = "초기 30만 원 할인"
    cw = tlen(d, chip, sans(26)) + 54
    d.rounded_rectangle([px - 2, 600, px - 2 + cw, 656], 28, fill=APRI_T, outline=APRI, width=2)
    txt(d, (px - 2 + cw / 2, 610), chip, sans(26), APRI_D, anchor="ma", bold=1)
    txt(d, (px + cw + 40, 614), "센터 맞춤 수주형 · 일시불", sans(24), SOFT)

    items = [
        "원장님 구글 아이디로 무료 AI 키 · DB 분리",
        "별도 월 고정 유지비가 없는 구조",
        "소스코드는 비공개로 유지",
        "센터 상황에 맞춰 기능을 조정해 납품",
    ]
    y = 744
    for s in items:
        check(d, 102, y + 15, 13, SAGE)
        txt(d, (132, y), s, sans(26), CHAR)
        y += 46

    footer(d, W, "문의 주시면 센터 상황에 맞춰 안내드립니다", "보이스바우처", 972)
    save(img, "voicevoucher-card-4.png")


# ------------------------------------------------------------- card 5 (ROI)
def card5():
    W, H = 1080, 1350
    img = bg(W, H, [(1085, 60, 360, 300, SAGE, 14), (-50, 1320, 360, 300, APRI, 16)])
    d = ImageDraw.Draw(img)

    heart(d, 88, 86, 28)
    txt(d, (138, 82), "보이스바우처", serif(33), CHAR, bold=1)
    txt(d, (W - 88, 92), "비교 · 요약", sans(21), MUTED, anchor="ra")

    txt(d, (88, 166), "월말 행정,", serif(60), CHAR, bold=1)
    txt(d, (88, 240), "어디서 시간이 사라지는지", serif(60), SAGE, bold=1)
    para(d, (88, 344), "같은 일을 두 번 하지 않는 구조로 바꿉니다.", sans(25), 900, 38, SOFT)

    top, bot = 404, 884

    # ---- left panel (manual work)
    L = [64, top, 526, bot]
    card_rect(d, L, 28, WHITE, LINE, 3, (238, 234, 226), 4)
    txt(d, (L[0] + 32, L[1] + 30), "지금 · 수작업", sans(26), SOFT, bold=1)
    txt(d, (L[2] - 30, L[1] + 32), "매달 반복", sans(20), MUTED, anchor="ra")
    d.rectangle([L[0] + 32, L[1] + 76, L[2] - 30, L[1] + 78], fill=LINE)
    left_steps = [
        "엑셀·출석부를 손으로 취합",
        "겹침·보강·소급 사유서를 수기 작성",
        "밀린 회기 일지를 몰아서 작성",
        "보호자 서명 여부를 다시 훑기",
        "검토·수정 반복, 마감은 늘 밤",
    ]

    # ---- right panel (voicevoucher)
    R = [554, top, W - 64, bot]
    d.rounded_rectangle([R[0], R[1], R[2], R[1] + 74], 26, fill=SAGE_T)
    d.rectangle([R[0], R[1] + 48, R[2], R[1] + 74], fill=SAGE_T)
    card_rect(d, R, 28, WHITE, SAGE, 3, (214, 228, 220), 4)
    d.rounded_rectangle([R[0] + 3, R[1] + 3, R[2] - 3, R[1] + 71], 24, fill=SAGE_T)
    d.rectangle([R[0] + 3, R[1] + 48, R[2] - 3, R[1] + 71], fill=SAGE_T)
    txt(d, (R[0] + 32, R[1] + 30), "보이스바우처", sans(26), SAGE_D, bold=1)
    txt(d, (R[2] - 30, R[1] + 32), "한 번 세팅", sans(20), SAGE, anchor="ra")
    right_steps = [
        "월말 엑셀 1회 업로드",
        "HWP 1쪽 사유서 자동 생성",
        "음성·단어 메모 → 2~3줄 일지",
        "작성률·서명률로 남은 것만 확인",
    ]

    def steps(x, y_from, y_to, items, width, bullet, fill, lh=32, fs=22):
        f = sans(fs)
        wrapped = [wrap(d, s, f, width) for s in items]
        heights = [len(ws) * lh for ws in wrapped]
        avail = y_to - y_from
        total = sum(heights)
        gap = (avail - total) / max(1, len(items))
        gap = max(14, min(38, gap))
        y = y_from
        for ws, h in zip(wrapped, heights):
            if bullet == "dot":
                d.ellipse([x, y + 10, x + 10, y + 20], fill=(203, 194, 182))
                tx = x + 28
            else:
                check(d, x + 12, y + 15, 12, SAGE)
                tx = x + 40
            for ln in ws:
                txt(d, (tx, y), ln, f, fill)
                y += lh
            y += gap
        return y

    steps(L[0] + 34, L[1] + 98, L[3] - 128, left_steps, L[2] - L[0] - 96, "dot", SOFT)
    steps(R[0] + 34, R[1] + 96, R[3] - 128, right_steps, R[2] - R[0] - 104, "check", CHAR)

    d.rectangle([L[0] + 32, L[3] - 106, L[2] - 30, L[3] - 104], fill=LINE)
    para(d, (L[0] + 34, L[3] - 90), "매달 같은 일이 반복됩니다", sans(22), L[2] - L[0] - 70, 32, SOFT, bold=1)
    d.rectangle([R[0] + 32, R[3] - 106, R[2] - 30, R[3] - 104], fill=SAGE_T)
    para(d, (R[0] + 34, R[3] - 90), "한 번 세팅하면 그대로 씁니다", sans(22), R[2] - R[0] - 76, 32, SAGE_D, bold=1)

    # ---- cost band
    band = [64, 924, W - 64, 1176]
    card_rect(d, band, 26, WHITE, APRI, 3, (240, 228, 218), 5)
    d.rounded_rectangle([band[0] + 2, band[1] + 24, band[0] + 12, band[3] - 24], 5, fill=APRI)

    txt(d, (band[0] + 40, band[1] + 22), "센터 맞춤 수주형 · 일시불", sans(23), SOFT)
    txt(d, (band[0] + 36, band[1] + 46), "140만 원", serif(60), SAGE, bold=1)

    txt(d, (band[2] - 34, band[1] + 30), "구독형처럼 매달 나가는", sans(22), SOFT, anchor="ra")
    txt(d, (band[2] - 34, band[1] + 66), "고정 유지비 없음", sans(26), SAGE, anchor="ra", bold=1)

    txt(d, (band[0] + 40, band[1] + 160), "정가 170만 원 → 초기 30만 원 할인 · 소스코드 비공개", sans(21), MUTED)
    txt(d, (band[0] + 40, band[1] + 192), "원장님 구글 아이디로 무료 AI 키 · DB 분리", sans(21), MUTED)

    footer(d, W, "발달재활 · 지역사회서비스 · 교육청 마중물 통합", "보이스바우처", 1224)
    save(img, "voicevoucher-roi-summary.png")


if __name__ == "__main__":
    card1()
    card2()
    card3()
    card4()
    card5()
