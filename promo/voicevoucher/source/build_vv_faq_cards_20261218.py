#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 B2B 카드뉴스 3·4종 (1080×1080) — 2026-12-18.

- 단일 패키지 · 일시불 도입형 (월 구독료 0원) / 공개 카드에 구체 금액 숫자 미기재
- 사유서: 이상결제 대상만 자동 탐지 → 빈 사유서 양식 산출, 사유·일시는 센터가 직접 작성
- 서명: 핸드폰·웹에서 바로 사인 가능 (각자 직접 사인)
- 카드 3: vv-sales-card-3-before-after.png — 월말 행정 도입 전 vs 도입 후 1분 비교
- 카드 4: vv-sales-card-4-faq.png — 원장님들이 가장 많이 묻는 질문 TOP 4
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, arrow, bg, brand_row,
                       card_rect, footer, para, pill, save, sans, serif, tlen,
                       txt, wrap)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080
M = 88


def fit_txt(d, xy, s, path_fn, size, max_w, **kw):
    """max_w에 맞을 때까지 폰트 크기를 줄여 한 줄로 그린다."""
    sz = size
    while sz > 12 and tlen(d, s, path_fn(sz)) > max_w:
        sz -= 1
    return txt(d, xy, s, path_fn(sz), **kw)


# ------------------------------------------------------------------ 3. 도입 전/후 1분 비교
def card3():
    img = bg(W, H, [(1040, 64, 330, 260, APRI, 16), (26, 1058, 350, 280, SAGE, 12)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 03 / 04")

    pill(d, (M, 148), "도입 전 vs 도입 후 · 1분 비교", sans(21))

    # 헤드라인
    y1 = 210
    x = txt(d, (M, y1), "도입 전엔 ", serif(54), CHAR, bold=1)
    w = txt(d, (M + x, y1), "손으로,", serif(54), APRI_D, bold=1)
    d.rectangle([M + x, y1 + 68, M + x + w, y1 + 74], fill=APRI)

    y2 = y1 + 72
    x = txt(d, (M, y2), "도입 후엔 ", serif(54), CHAR, bold=1)
    w = txt(d, (M + x, y2), "흐름대로.", serif(54), SAGE_D, bold=1)
    d.rectangle([M + x, y2 + 68, M + x + w, y2 + 74], fill=APRI)

    # 서브 카피
    fit_txt(d, (M, 372),
            "결제 엑셀은 그대로, 사람이 손대는 칸만 바뀝니다.",
            sans, 21, 904, fill=SOFT)

    # 비교 헤더
    hy, hh = 410, 42
    left_r = 462
    right_l = 510
    d.rounded_rectangle([M, hy, left_r, hy + hh], 12, fill=(240, 235, 224), outline=LINE, width=2)
    txt(d, ((M + left_r) / 2, hy + hh / 2 - 1), "도입 전 · 기존 수작업", sans(19), SOFT, anchor="mm", bold=1)
    d.rounded_rectangle([right_l, hy, W - M, hy + hh], 12, fill=SAGE)
    txt(d, (right_l + 20, hy + hh / 2 - 1), "도입 후 · 보이스바우처", sans(20), WHITE, anchor="lm", bold=1)
    txt(d, (W - M - 18, hy + hh / 2 - 1), "일시불 단일 패키지", sans(14), (255, 240, 230), anchor="rm")

    rows = [
        ("결제 내역을 한 줄씩 눈으로 대조", "이상결제 대상만 자동 탐지", "겹침·주 3회 초과·일괄결제 등"),
        ("서식마다 사유·일시를 손으로 정리", "빈 사유서 양식 산출", "사유·일시는 센터가 직접 작성"),
        ("수업 끝나고 일지 칸에 손으로 정리", "말로 남기면 회기별 일지 문장", "한글(hwp) 원본 서식 그대로"),
        ("종이 서명지를 돌려 모아 취합", "핸드폰·웹에서 각자 직접 사인", "이용자·보호자·선생님·원장 각자"),
        ("매달 이어지는 월 구독료 결제", "월 구독료 0원 · 일시불 단일 패키지", "도입 비용은 직접 상담 후 안내"),
    ]

    ry, rh, gap = 462, 82, 6
    for i, (before, after, sub) in enumerate(rows):
        y = ry + i * (rh + gap)
        # 도입 전
        card_rect(d, [M, y, left_r, y + rh], 14, WHITE, LINE, 2, shadow=(238, 234, 226), off=3)
        f_l = sans(18)
        lines = wrap(d, before, f_l, left_r - M - 36)
        ty = y + (rh - len(lines) * 24) / 2 - 2
        for ln in lines:
            txt(d, (M + 18, ty), ln, f_l, SOFT)
            ty += 24
        # 화살표
        arrow(d, 468, 504, y + rh / 2, APRI_D, 3)
        # 도입 후
        card_rect(d, [right_l, y, W - M, y + rh], 14, SAGE_T, (206, 222, 214), 2,
                  shadow=(224, 232, 227), off=3)
        d.rounded_rectangle([right_l + 12, y + 16, right_l + 17, y + rh - 16], 2, fill=SAGE)
        fit_txt(d, (right_l + 32, y + 13), after, sans, 20, W - M - right_l - 50, fill=SAGE_D, bold=1)
        txt(d, (right_l + 32, y + 47), sub, sans(15), (79, 122, 99))

    footer(d, W, "무료체험 · 결제 엑셀 1건 → 3일 내 한 달치 완성본", "03 / 04")
    save(img, os.path.join(OUT, "vv-sales-card-3-before-after.png"))


# ------------------------------------------------------------------ 4. FAQ TOP 4
def card4():
    img = bg(W, H, [(1052, 66, 340, 260, SAGE, 14), (18, 1062, 340, 280, APRI, 14)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 04 / 04")

    pill(d, (M, 148), "도입 전에 가장 많이 묻는 질문 TOP 4", sans(21))

    # 헤드라인
    y1 = 210
    fit_txt(d, (M, y1), "원장님들이 가장 많이 묻는", serif, 50, 904, fill=CHAR, bold=1)
    y2 = y1 + 64
    x = txt(d, (M, y2), "질문 ", serif(50), CHAR, bold=1)
    w = txt(d, (M + x, y2), "TOP 4", serif(50), APRI_D, bold=1)
    d.rectangle([M + x, y2 + 64, M + x + w, y2 + 70], fill=APRI)

    fit_txt(d, (M, 356),
            "짧게 정리한 네 가지. 더 궁금한 점은 상담에서 그대로 답해 드립니다.",
            sans, 20, 904, fill=SOFT)

    faqs = [
        ("정말 월 구독료가 없나요?", "비용",
         "네. 월 구독료 없는 일시불 단일 패키지입니다. 도입 비용은 센터 규모와 필요한 서식 범위를 확인한 뒤 "
         "직접 상담에서 안내드립니다."),
        ("우리 센터 데이터가 섞이지 않나요?", "데이터 분리",
         "아니요. 원장님 구글 아이디로 DB를 분리해 센터별 독립 운영합니다. 선생님은 센터 계정과 PIN으로 "
         "자기 아이만 봅니다. 소스코드는 비공개로 유지합니다."),
        ("AI 사용료가 매달 나오나요?", "AI 사용료",
         "아니요. 원장님 구글 계정에 연동하는 무료 AI 등급 구조입니다. AI 사용료를 따로 매달 결제하지 않고, "
         "음성·메모는 회기별 일지 문장으로 정리됩니다."),
        ("사유서·서명도 대신 써 주나요?", "사유서·서명",
         "아니요. 이상결제 대상만 자동 탐지해 빈 사유서 양식만 산출하고, 사유·일시는 센터가 직접 작성합니다. "
         "서명도 핸드폰·웹에서 바로 각자 직접 사인합니다."),
    ]

    y0, ch, gap = 398, 119, 11
    for i, (q, tag, ans) in enumerate(faqs):
        y = y0 + i * (ch + gap)
        card_rect(d, [M, y, W - M, y + ch], 20, WHITE, LINE, 2)
        d.ellipse([M + 20, y + 16, M + 68, y + 64], fill=SAGE)
        txt(d, (M + 44, y + 39), f"Q{i + 1}", sans(18), WHITE, anchor="mm", bold=1)
        fit_txt(d, (M + 84, y + 17), q, sans, 23, 640, fill=CHAR, bold=1)
        txt(d, (W - M - 22, y + 22), tag, sans(15), APRI_D, anchor="ra", bold=1)
        lines = wrap(d, ans, sans(17), W - M - (M + 84) - 22)
        assert len(lines) <= 2, (q, len(lines))
        ty = y + 57
        for ln in lines:
            txt(d, (M + 84, ty), ln, sans(17), SOFT)
            ty += 25

    footer(d, W, "무료체험 · 결제 엑셀 1건 → 3일 내 한 달치 완성본", "04 / 04")
    save(img, os.path.join(OUT, "vv-sales-card-4-faq.png"))


if __name__ == "__main__":
    card3()
    card4()
