#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 런칭 홍보 카드뉴스 4컷 (1080×1080) — 2026-12-18 확정 기준.

- 단일 패키지 · 일시불 도입형 (구독형·트랙 분리 없음)
- 공개 카드에 구체 금액 숫자 미기재 ("직접 상담 후 안내")
- 사유서: 이상결제 대상만 자동 탐지 → 빈 사유서 양식, 사유·일시는 센터 직접
- 사인: 핸드폰·웹에서 바로 사인 (이용자·보호자·선생님·원장 각자 직접)
- 4컷: ① 후크·실적 ② 문제 ③ 해결 3단계+경계 ④ 5열 비교표+도입
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, CREAM, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, arrow, bg, brand_row, card_rect,
                       check, footer, heart, para, pill, save, sans, serif, tlen, txt)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080
M = 88


# ------------------------------------------------------------------ 1. 후크
def card1():
    img = bg(W, H, [(1030, 84, 340, 320, APRI, 22), (30, 1040, 380, 320, SAGE, 16)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "발달재활센터 전용 웹 프로그램")

    pill(d, (M, 158), "현직 언어재활사 · 센터 4곳을 운영하는 원장이 직접 만들었습니다", sans(22))

    txt(d, (M, 236), "월말 바우처 서류,", serif(64), CHAR, bold=1)
    x = txt(d, (M, 316), "말 한마디로 ", serif(64), CHAR, bold=1)
    wl = txt(d, (M + x, 316), "1분 완성.", serif(64), SAGE_D, bold=1)
    d.rectangle([M, 316 + 78, M + x + wl, 316 + 84], fill=APRI)

    para(d, (M, 424), "결제 엑셀 하나 올리면 선생님별 일지·일정표가 한글(hwp) 원본 서식 그대로 나옵니다.\n"
                      "선생님은 그날 수업을 말로 하면 됩니다.",
         sans(25), 904, 40, SOFT)

    # 실적 4칸
    d.rectangle([M, 536, W - M, 538], fill=LINE)
    stats = [("734", "장", "2026년 11월 두 센터"),
             ("37", "명", "선생님별 배포"),
             ("10", "분", "엑셀 → 전체 ZIP"),
             ("6", "개월", "결제 엑셀만으로 소급")]
    colw = 904 / 4
    for i, (num, unit, label) in enumerate(stats):
        cx = M + colw * i
        if i:
            d.rectangle([cx - 1, 566, cx, 640], fill=LINE)
        nw = txt(d, (cx + 18, 562), num, sans(48), SAGE_D, bold=1)
        txt(d, (cx + 18 + nw + 4, 596), unit, sans(22), SAGE_D, bold=1)
        txt(d, (cx + 18, 630), label, sans(18), MUTED)
    d.rectangle([M, 676, W - M, 678], fill=LINE)

    # 3칸 요약
    feats = [("말로 쓰는 일지", "선생님이 수업을 말하면\n그 선생님 어투로 문장이"),
             ("사유서 대상·빈 양식", "이상결제만 자동 탐지,\n사유·일시는 센터가 직접"),
             ("핸드폰·웹 사인", "네 분이 각자 직접 사인,\n서식 칸 안에 그대로")]
    bw, gap = 288, 20
    for i, (t, body) in enumerate(feats):
        x = M + (bw + gap) * i
        card_rect(d, [x, 710, x + bw, 906], 22, WHITE, LINE, 2)
        d.ellipse([x + 24, 734, x + 60, 770], fill=SAGE_T if i != 1 else APRI_T)
        txt(d, (x + 24, 786), t, sans(24), CHAR, bold=1)
        para(d, (x + 24, 824), body, sans(19), bw - 48, 28, SOFT)

    footer(d, W, "일시불 도입 · 구독료 없음 · 직접 상담 후 안내", "01 / 04")
    save(img, os.path.join(OUT, "vv-launch-card-1.png"))


# ------------------------------------------------------------------ 2. 문제
def card2():
    img = bg(W, H, [(1070, 990, 380, 320, SAGE, 16), (10, 90, 300, 260, APRI, 16)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "02 / 04")

    txt(d, (M, 176), "734장을,", serif(70), CHAR, bold=1)
    txt(d, (M, 264), "손으로 옮겨 적고", serif(70), CHAR, bold=1)
    txt(d, (M, 352), "있었습니다.", serif(70), APRI_D, bold=1)
    para(d, (M, 462), "2026년 11월, 두 센터에서 만든 서류 숫자입니다. 결제 엑셀은 이미 있는데,\n"
                      "그걸 다시 표 칸에 적는 일이 매달 반복됐습니다.",
         sans(24), 904, 38, SOFT)

    rows = [("01", "일정표·일지 칸에 다시 옮겨 적기",
             "날짜와 승인번호를 선생님별 표 칸에 손으로 옮겼습니다."),
            ("02", "주 3회·중복·소급 결제 찾기",
             "사유서 대상 아이를 표에서 하나씩 훑어 찾았습니다."),
            ("03", "서명란 맞추러 다시 인쇄",
             "사인이 칸을 넘으면 다시 뽑아 다시 받으러 다녔습니다.")]
    y = 536
    for no, title, desc in rows:
        card_rect(d, [M, y, W - M, y + 114], 22, WHITE, LINE, 2)
        d.ellipse([M + 28, y + 20, M + 80, y + 72], fill=APRI_T)
        nw = tlen(d, no, sans(26))
        txt(d, (M + 54 - nw / 2, y + 30), no, sans(26), APRI_D, bold=1)
        txt(d, (M + 106, y + 18), title, sans(29), CHAR, bold=1)
        para(d, (M + 106, y + 64), desc, sans(22), 700, 31, MUTED)
        y += 128

    footer(d, W, "A4로 쌓으면 7cm가 넘습니다", "02 / 04")
    save(img, os.path.join(OUT, "vv-launch-card-2.png"))


# ------------------------------------------------------------------ 3. 해결
def card3():
    img = bg(W, H, [(1020, 30, 320, 280, SAGE, 16), (20, 1060, 300, 240, APRI, 14)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "03 / 04")

    pill(d, (M, 156), "새로 배우실 프로그램은 없습니다", sans(21))
    txt(d, (M, 224), "세 단계면 끝납니다.", serif(64), CHAR, bold=1)

    steps = [("1", "결제 엑셀 올리기", "전자바우처 결제 엑셀을 그대로 올립니다", "업로드 → 인식 30초"),
             ("2", "선생님이 말로 일지", "폰으로 내 아이만 보고, 수업을 말합니다", "한 아이 1분"),
             ("3", "완성본 내려받기", "사인이 칸 안에 들어간 한글 파일을 ZIP으로", "전체 734장 → 10분")]
    y = 336
    for no, title, desc, meta in steps:
        card_rect(d, [M, y, W - M, y + 128], 22, WHITE, LINE, 2)
        d.ellipse([M + 26, y + 28, M + 74, y + 76], fill=SAGE)
        nw = tlen(d, no, sans(28))
        txt(d, (M + 50 - nw / 2, y + 34), no, sans(28), WHITE, bold=1)
        txt(d, (M + 96, y + 22), title, sans(30), CHAR, bold=1)
        para(d, (M + 96, y + 70), desc, sans(21), 560, 30, MUTED)
        txt(d, (W - M - 26, y + 30), meta, sans(19), APRI_D, anchor="ra", bold=1)
        y += 142

    # 경계 박스
    box = [M, 782, W - M, 906]
    d.rounded_rectangle(box, 18, fill=SAGE_T)
    d.rectangle([M, 782, M + 6, 906], fill=SAGE)
    txt(d, (M + 30, 800), "프로그램이 대신 쓰지도, 대신 사인하지도 않습니다", sans(24), SAGE_D, bold=1)
    para(d, (M + 30, 842), "사유서는 이상결제 대상 아이와 빈 양식까지 · 사유·일시는 센터가 직접 적습니다.\n"
                           "사인은 이용자·보호자·선생님·원장이 각자 핸드폰이나 웹에서 직접 합니다.",
         sans(21), 830, 30, SOFT)

    footer(d, W, "발달재활 · 지역사회서비스 · 교육청 마중물", "03 / 04")
    save(img, os.path.join(OUT, "vv-launch-card-3.png"))


# ------------------------------------------------------------------ 4. 비교표
def card4():
    img = bg(W, H, [(1060, 1050, 400, 320, APRI, 18), (10, 60, 280, 240, SAGE, 14)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "04 / 04")

    txt(d, (M, 160), "일정표까지는 다들 만듭니다.", serif(48), CHAR, bold=1)
    txt(d, (M, 218), "사인까지 끝난 완성본은 여기서.", serif(48), SAGE_D, bold=1)

    cols = ["바우처리", "다리", "아이로웍스", "센터다이어리"]
    rows = [("일지", ["기록지 자동완성", "화면에서 작성", "음성 → AI 일지", "수기 작성"], ("말 한마디 1분", "선생님 어투 그대로")),
            ("사유서", ["이상결제 체크", "결제 점검", "없음", "—"], ("대상·빈 양식 산출", "사유·일시는 센터 직접")),
            ("서명", ["모바일 서명", "출결·서명", "없음", "계약·동의서"], ("핸드폰·웹 바로 사인", "네 분 각자 직접")),
            ("비용", ["대상자 수 차등", "월 29,000원", "9,900원~", "월 19,800원"], ("일시불 도입", "구독료 없음"))]

    x0, y0 = M, 300
    item_w = 96
    comp_w = 138
    us_w = 268
    hh = 78
    rh = 84
    tw_all = item_w + comp_w * 4 + us_w
    us_x = x0 + item_w + comp_w * 4

    # 표 테두리
    d.rounded_rectangle([x0 - 1, y0 - 1, x0 + tw_all + 1, y0 + hh + 4 * rh + 1], 20,
                        fill=WHITE, outline=LINE, width=2)
    # 우리 열 강조 띠
    d.rectangle([us_x, y0 + 8, us_x + us_w, y0 + hh + 4 * rh], fill=SAGE_T)
    d.rectangle([us_x, y0 + 8, us_x + 3, y0 + hh + 4 * rh], fill=SAGE)
    d.rectangle([us_x + us_w - 3, y0 + 8, us_x + us_w, y0 + hh + 4 * rh], fill=SAGE)

    # 헤더
    txt(d, (x0 + 16, y0 + 30), "항목", sans(22), CHAR, bold=1)
    for i, c in enumerate(cols):
        cx = x0 + item_w + comp_w * i + comp_w / 2
        txt(d, (cx, y0 + 31), c, sans(20), CHAR, anchor="ma", bold=1)
    # 우리 헤더 박스
    hb = [us_x + 8, y0 + 8, us_x + us_w - 8, y0 + hh + 2]
    d.rounded_rectangle(hb, 14, fill=SAGE)
    txt(d, (us_x + us_w / 2, y0 + 15), "보이스바우처", sans(27), WHITE, anchor="ma", bold=1)
    txt(d, (us_x + us_w / 2, y0 + 50), "현직 원장 제작 · 추천", sans(16), (255, 240, 230), anchor="ma", bold=1)

    # 행
    for r, (label, cells, us) in enumerate(rows):
        y = y0 + hh + r * rh
        d.rectangle([x0, y, x0 + tw_all, y + 1], fill=LINE)
        txt(d, (x0 + 16, y + 28), label, sans(21), CHAR, bold=1)
        for i, c in enumerate(cells):
            cx = x0 + item_w + comp_w * i + comp_w / 2
            txt(d, (cx, y + 28), c, sans(18), SOFT, anchor="ma")
        txt(d, (us_x + us_w / 2, y + 12), us[0], sans(21), SAGE_D, anchor="ma", bold=1)
        txt(d, (us_x + us_w / 2, y + 46), us[1], sans(17), (79, 122, 99), anchor="ma")

    para(d, (M, 728), "2026-12-18 각 사 공개 홈페이지에서 확인한 내용입니다. 가격·기능은 상대가 바꿀 수 있어 확인일을 함께 적습니다.",
         sans(18), 904, 26, MUTED)

    # 도입 안내
    box = [M, 768, W - M, 906]
    d.rounded_rectangle(box, 20, fill=CHAR)
    txt(d, (M + 30, 796), "일시불 도입 · 구독료 없음", sans(27), WHITE, bold=1)
    txt(d, (M + 30, 838), "비용은 센터 규모와 서식 범위를 확인한 뒤 직접 상담해서 안내드립니다.", sans(20), (198, 212, 204))
    txt(d, (M + 30, 866), "무료체험 · 결제 엑셀 1건 → 3일 내 한 달치 완성본", sans(20), (255, 217, 198), bold=1)

    footer(d, W, "바우처리·다리·아이로웍스·센터다이어리는 각 사의 좋은 프로그램입니다", "04 / 04")
    save(img, os.path.join(OUT, "vv-launch-card-4.png"))


if __name__ == "__main__":
    card1()
    card2()
    card3()
    card4()
