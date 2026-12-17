#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 B2B 원장님 직통 실전 영업 카드뉴스 2종 (1080×1080) — 2026-12-18.

- 단일 패키지 · 일시불 도입형 (월 구독료 없음)
- 공개 카드에 구체 금액 숫자 미기재 ("직접 상담 후 안내")
- 사유서: 이상결제 대상만 자동 탐지 → 빈 사유서 양식 산출, 사유·일시는 센터 직접 작성
- 사인: 핸드폰·웹에서 바로 사인 가능 (각자 직접 사인)
- 카드 1: vv-sales-card-1-painpoint.png — 월말 사유서·일지 수작업 고통 + 핵심 3포인트
- 카드 2: vv-sales-card-2-no-sub.png — 월 구독 vs 일시불 단일 패키지 비교 + 독립 운영·무료 AI
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, bg, brand_row, card_rect,
                       footer, para, pill, save, sans, serif, tlen, txt)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080
M = 88


def fit_txt(d, xy, s, path_fn, size, max_w, **kw):
    """max_w에 맞을 때까지 폰트 크기를 줄여 한 줄로 그린다."""
    sz = size
    while sz > 12 and tlen(d, s, path_fn(sz)) > max_w:
        sz -= 1
    return txt(d, xy, s, path_fn(sz), **kw)


# ------------------------------------------------------------------ 1. 페인포인트
def card1():
    img = bg(W, H, [(1040, 70, 340, 300, APRI, 20), (20, 1050, 360, 300, SAGE, 14)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 01 / 02")

    pill(d, (M, 152), "현직 언어재활사 · 센터를 운영하는 원장이 직접 만들었습니다", sans(21))

    # 헤드라인 (필수 문구)
    y1 = 222
    fit_txt(d, (M, y1), "월말 바우처 사유서·일지,", serif, 58, 904, fill=CHAR, bold=1)
    x2 = txt(d, (M, y1 + 74), "아직도 ", serif(58), CHAR, bold=1)
    w2 = txt(d, (M + x2, y1 + 74), "밤새 수작업하세요?", serif(58), APRI_D, bold=1)
    d.rectangle([M + x2, y1 + 74 + 72, M + x2 + w2, y1 + 74 + 78], fill=APRI)

    # 서브 카피
    y = para(d, (M, 386),
             "결제 엑셀은 이미 있는데, 사유서와 일지 칸에 다시 옮겨 적는 일은 매달 반복됩니다.\n"
             "보이스바우처는 이상결제 대상만 찾아 빈 양식을 뽑아주고, 사유·일시·사인은 센터가 직접 합니다.",
             sans(21), 904, 32, SOFT)[0]
    d.rectangle([M, 464, W - M, 466], fill=LINE)

    # 핵심 3포인트
    rows = [
        ("01", "이상결제 자동 탐지 → 빈 사유서 양식 산출",
         "겹침·주 3회 초과·일괄결제 등 이상결제 대상만 자동 탐지해 빈 사유서 양식을 뽑아줍니다."),
        ("02", "사유·일시는 센터가 직접 작성",
         "프로그램이 사유 문구를 지어내지 않습니다. 사실을 아는 센터가 사유와 일시를 직접 적습니다."),
        ("03", "핸드폰·웹에서 바로 사인 가능",
         "이용자·보호자·선생님·원장이 각자 핸드폰이나 웹에서 직접 사인합니다."),
    ]
    y = 484
    for no, title, desc in rows:
        card_rect(d, [M, y, W - M, y + 104], 20, WHITE, LINE, 2)
        d.ellipse([M + 24, y + 28, M + 72, y + 76], fill=SAGE_T if no != "01" else APRI_T)
        nw = tlen(d, no, sans(24))
        txt(d, (M + 48 - nw / 2, y + 38), no, sans(24), SAGE_D if no != "01" else APRI_D, bold=1)
        txt(d, (M + 92, y + 14), title, sans(26), CHAR, bold=1)
        fit_txt(d, (M + 92, y + 58), desc, sans, 19, 780, fill=MUTED)
        y += 116

    # 일지 한 줄 보강
    box_y = 844
    d.rounded_rectangle([M, box_y, W - M, 918], 18, fill=CHAR)
    txt(d, (M + 26, box_y + 25), "일지도 말로 씁니다", sans(20), (255, 217, 198), bold=1)
    fit_txt(d, (M + 224, box_y + 26), "선생님이 그날 수업을 말하면 회기별 일지 문장으로 정리됩니다.",
            sans, 19, 660, fill=WHITE)

    footer(d, W, "일시불 도입 · 구독료 없음 · 비용은 직접 상담 후 안내", "01 / 02")
    save(img, os.path.join(OUT, "vv-sales-card-1-painpoint.png"))


# ------------------------------------------------------------------ 2. 구독료 0원
def card2():
    img = bg(W, H, [(1060, 1040, 390, 310, SAGE, 14), (10, 70, 300, 250, APRI, 16)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 02 / 02")

    pill(d, (M, 150), "단일 패키지 · 일시불 도입형", sans(22))

    # 헤드라인 (필수 문구)
    fit_txt(d, (M, 206), "매달 나가는 구독료 0원,", serif, 58, 904, fill=CHAR, bold=1)
    x2 = txt(d, (M, 280), "한 번 도입으로 끝.", serif(58), SAGE_D, bold=1)
    d.rectangle([M, 280 + 72, M + x2, 280 + 78], fill=APRI)

    para(d, (M, 370),
         "월 구독형은 쓸수록 매달 결제가 이어집니다. 보이스바우처는 한 번 도입하면 끝나는 일시불 방식입니다.",
         sans(21), 904, 30, SOFT)

    # 비교표: 항목 / 월 구독형 / 보이스바우처
    x0, y0 = M, 420
    item_w, sub_w, us_w = 104, 330, 470
    tw_all = item_w + sub_w + us_w
    us_x = x0 + item_w + sub_w
    hh, rh = 66, 54
    rows = [
        ("비용 방식", "매달 구독료 결제", "한 번 도입 · 월 구독료 없음", ""),
        ("도입 후 비용", "쓸수록 계속 나감", "추가 구독료 없음", ""),
        ("계약 형태", "월 단위 구독", "일시불 · 단일 패키지", ""),
        ("비용 안내", "월 요금제", "직접 상담 후 안내", "센터 규모·서식 범위 확인 후"),
    ]
    table_h = hh + rh * len(rows)
    d.rounded_rectangle([x0 - 1, y0 - 1, x0 + tw_all + 1, y0 + table_h + 1], 20,
                        fill=WHITE, outline=LINE, width=2)
    d.rectangle([us_x, y0 + 8, us_x + us_w, y0 + table_h], fill=SAGE_T)
    d.rectangle([us_x, y0 + 8, us_x + 3, y0 + table_h], fill=SAGE)
    d.rectangle([us_x + us_w - 3, y0 + 8, us_x + us_w, y0 + table_h], fill=SAGE)

    txt(d, (x0 + 16, y0 + 22), "항목", sans(21), CHAR, bold=1)
    txt(d, (x0 + item_w + sub_w / 2, y0 + 23), "월 구독형 프로그램", sans(20), SOFT, anchor="ma", bold=1)
    hb = [us_x + 8, y0 + 8, us_x + us_w - 8, y0 + hh + 2]
    d.rounded_rectangle(hb, 12, fill=SAGE)
    txt(d, (us_x + us_w / 2, y0 + 8), "보이스바우처", sans(25), WHITE, anchor="ma", bold=1)
    txt(d, (us_x + us_w / 2, y0 + 39), "일시불 단일 패키지 · 현직 원장 제작", sans(14), (255, 240, 230), anchor="ma")

    for r, (label, left, right, sub) in enumerate(rows):
        y = y0 + hh + r * rh
        d.rectangle([x0, y, x0 + tw_all, y + 1], fill=LINE)
        txt(d, (x0 + 16, y + 16), label, sans(20), CHAR, bold=1)
        txt(d, (x0 + item_w + sub_w / 2, y + 17), left, sans(18), MUTED, anchor="ma")
        if sub:
            txt(d, (us_x + us_w / 2, y + 7), right, sans(19), SAGE_D, anchor="ma", bold=1)
            txt(d, (us_x + us_w / 2, y + 31), sub, sans(14), (79, 122, 99), anchor="ma")
        else:
            txt(d, (us_x + us_w / 2, y + 15), right, sans(19), SAGE_D, anchor="ma", bold=1)

    # 하단 2박스: 센터별 독립 운영 / 무료 AI 연동 구조
    by = y0 + table_h + 18
    bw = (904 - 20) / 2
    boxes = [
        ("센터별 독립 운영",
         "원장님 구글 아이디로 DB를 분리해 센터마다 따로 운영합니다.\n선생님은 센터 계정·PIN으로 자기 아이만 봅니다."),
        ("무료 AI 연동 구조",
         "무료 AI API를 연결해 음성·메모를 회기별 일지 문장으로 정리합니다.\n소스코드는 비공개로 유지합니다."),
    ]
    for i, (t, body) in enumerate(boxes):
        bx = M + (bw + 20) * i
        card_rect(d, [bx, by, bx + bw, 896], 20, WHITE, LINE, 2)
        d.rectangle([bx, by + 18, bx + 5, by + 46], fill=SAGE if i == 0 else APRI)
        txt(d, (bx + 22, by + 16), t, sans(23), CHAR, bold=1)
        para(d, (bx + 22, by + 58), body, sans(18), bw - 44, 26, SOFT)

    footer(d, W, "무료체험 · 결제 엑셀 1건 → 3일 내 한 달치 완성본", "02 / 02")
    save(img, os.path.join(OUT, "vv-sales-card-2-no-sub.png"))


if __name__ == "__main__":
    card1()
    card2()
