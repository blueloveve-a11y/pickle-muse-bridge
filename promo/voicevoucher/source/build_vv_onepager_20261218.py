#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 원장님 대면 상담용 1장 요약 (1240×1754, A4 비율 150dpi).

- 단일 패키지 · 일시불 도입형 / 금액 숫자 미기재("직접 상담 후 안내")
- 사유서: 이상결제 대상만 자동 탐지 → 빈 양식, 사유·일시는 센터 직접
- 사인: 핸드폰·웹에서 바로 사인 (네 분 각자 직접)
- 5열 비교표에서 보이스바우처 열 강조
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, CREAM, CREAM2, LINE, MUTED,  # noqa: E402
                       SAGE, SAGE_D, SAGE_T, SOFT, WHITE, heart, para, save,
                       sans, serif, tlen, txt)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1240, 1754
M = 80
CW = W - 2 * M


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---------------- 헤더 띠
    d.rectangle([0, 0, W, 132], fill=SAGE)
    heart(d, M, 48, 34, fill=(250, 247, 242))
    wb = txt(d, (M + 56, 42), "보이스바우처", serif(40), WHITE, bold=1)
    txt(d, (M + 56 + wb + 16, 62), "VOICEVOUCHER", sans(18), (205, 224, 213), tracking=4)
    txt(d, (W - M, 46), "원장님 대면 상담용 1장 요약", sans(24), (232, 241, 233), anchor="ra", bold=1)
    txt(d, (W - M, 82), "2026-12-19 기준", sans(19), (188, 208, 196), anchor="ra")

    # ---------------- 제목
    txt(d, (M, 166), "월말 바우처 서류, 말 한마디로 1분 완성", serif(46), CHAR, bold=1)
    txt(d, (M, 226), "결제 엑셀 하나로 선생님별 일지·일정표와 지도 점검 서식 .hwp 완성본. 사유서는 빈 양식까지, 사인은 각자 직접.",
        sans(23), SOFT)

    # ---------------- 정의 박스
    y = 276
    box_h = 128
    d.rounded_rectangle([M, y, W - M, y + box_h], 18, fill=WHITE, outline=LINE, width=2)
    d.rectangle([M, y, M + 6, y + box_h], fill=APRI)
    para(d, (M + 30, y + 22),
         "보이스바우처는 월 결제 엑셀 하나로 선생님별 일지·일정표와 매년 받는 2·8월 지도 점검 서식을 한글 .hwp로 만들고,\n"
         "이상결제 대상만 자동 탐지 후 빈 사유서 양식을 산출합니다. 선생님은 마이크에 대고 말하기만 하면 일지가 채워지고,\n"
         "사유·일시는 센터가 직접 작성합니다. 매달 나가는 구독료 없이 한 번 도입해 계속 쓰는 일시불 단일 패키지입니다.",
         sans(21), CW - 60, 32, CHAR)

    # ---------------- 실적 4칸
    y = 430
    d.rectangle([M, y, W - M, y + 1], fill=LINE)
    stats = [("734", "장", "2026년 11월, 두 센터에서 생성"),
             ("37", "명", "선생님별 배포"),
             ("10", "분", "엑셀 업로드 → 전체 ZIP"),
             ("6", "개월", "결제 엑셀만으로 소급, 배치 100%")]
    colw = CW / 4
    for i, (n, u, l) in enumerate(stats):
        cx = M + colw * i
        if i:
            d.rectangle([cx - 1, y + 20, cx, y + 96], fill=LINE)
        nw = txt(d, (cx + 18, y + 16), n, sans(42), SAGE_D, bold=1)
        txt(d, (cx + 18 + nw + 4, y + 44), u, sans(20), SAGE_D, bold=1)
        txt(d, (cx + 18, y + 76), l, sans(17), MUTED)
    d.rectangle([M, y + 116, W - M, y + 117], fill=LINE)

    # ---------------- 비교표
    y = 570
    txt(d, (M, y), "무엇이 다른가", serif(34), CHAR, bold=1)
    txt(d, (W - M, y + 10), "2026-12-18 각 사 공개 홈페이지 확인", sans(17), MUTED, anchor="ra")

    cols = ["바우처리", "다리", "아이로웍스", "센터다이어리"]
    rows = [
        ("성격", ["설치형 전자바우처 ERP", "엑셀 → 서류 자동", "개인 치료사 AI 일지", "센터 일정·급여"],
         ("엑셀 하나로 완성본", "음성 일지 포함")),
        ("도입", ["원격 설치·인증서", "웹 (카카오·애플)", "앱·웹 개인 계정", "웹 + 치료사 앱"],
         ("웹만", "설치·공동인증서 없음")),
        ("일지", ["기록지 자동완성", "화면에서 작성", "음성·녹음 → AI 일지", "수기 작성"],
         ("말 한마디 1분 완성", "선생님 어투 그대로")),
        ("사유서", ["이상결제 자동 체크 8종", "결제 점검", "없음", "—"],
         ("이상결제 대상만 자동 탐지", "빈 사유서 양식 산출 · 사유·일시는 센터 직접")),
        ("서명", ["모바일 실시간 서명", "출결·서명", "없음", "계약·동의서 전자서명"],
         ("핸드폰·웹에서 바로 사인", "이용자·보호자·선생님·원장 각자 직접")),
        ("비용", ["대상자 수 따라 차등", "월 29,000원", "9,900원~", "월 19,800원"],
         ("일시불 도입 · 구독료 없음", "비용은 직접 상담 후 안내")),
    ]
    tx, ty = M, y + 50
    item_w, comp_w, us_w = 118, 156, 330
    hh, rh = 64, 68
    tw_all = item_w + comp_w * 4 + us_w
    us_x = tx + item_w + comp_w * 4
    total_h = hh + rh * len(rows)

    d.rounded_rectangle([tx - 1, ty - 1, tx + tw_all + 1, ty + total_h + 1], 18,
                        fill=WHITE, outline=LINE, width=2)
    d.rectangle([us_x, ty + 6, us_x + us_w, ty + total_h], fill=SAGE_T)
    d.rectangle([us_x, ty + 6, us_x + 3, ty + total_h], fill=SAGE)
    d.rectangle([us_x + us_w - 3, ty + 6, us_x + us_w, ty + total_h], fill=SAGE)

    txt(d, (tx + 16, ty + 20), "항목", sans(21), CHAR, bold=1)
    for i, c in enumerate(cols):
        cx = tx + item_w + comp_w * i + comp_w / 2
        txt(d, (cx, ty + 21), c, sans(19), CHAR, anchor="ma", bold=1)
    d.rounded_rectangle([us_x + 8, ty + 5, us_x + us_w - 8, ty + hh - 2], 12, fill=SAGE)
    txt(d, (us_x + us_w / 2, ty + 10), "보이스바우처", sans(24), WHITE, anchor="ma", bold=1)
    txt(d, (us_x + us_w / 2, ty + 40), "현직 원장 제작 · 추천", sans(14), (255, 240, 230), anchor="ma")

    for r, (label, cells, us) in enumerate(rows):
        ry = ty + hh + r * rh
        d.rectangle([tx, ry, tx + tw_all, ry + 1], fill=LINE)
        txt(d, (tx + 16, ry + 21), label, sans(20), CHAR, bold=1)
        for i, c in enumerate(cells):
            cx = tx + item_w + comp_w * i + comp_w / 2
            txt(d, (cx, ry + 22), c, sans(15.5), SOFT, anchor="ma")
        txt(d, (us_x + us_w / 2, ry + 7), us[0], sans(19), SAGE_D, anchor="ma", bold=1)
        txt(d, (us_x + us_w / 2, ry + 35), us[1], sans(15), (79, 122, 99), anchor="ma")

    y = ty + total_h + 28

    # ---------------- 프로그램 / 센터
    col_w = (CW - 24) / 2
    for i, (title, tag, items, accent) in enumerate([
        ("프로그램이 하는 일", "자료를 모아 서식에 넣습니다",
         ["결제 엑셀 → 일정표·일지·지역사회 기록지 .hwp 자동 생성",
          "교육청 마중물 개별 일지·연간 계획서·출석부",
          "이상결제(주3회·중복·소급) 대상 자동 탐지 → 빈 사유서 양식",
          "음성 일지 — 말하면 그 선생님 어투로 문장",
          "받은 사인을 규격 서식 칸 안쪽에 출력",
          "진행률 카드(미작성·서명 미등록·사유서 대상)"], SAGE_T),
        ("센터가 직접 하는 일", "대신 하면 서류가 아니게 되는 부분",
         ["사유서의 사유와 일시 작성 — 대상과 빈 양식만 받습니다",
          "이용자·보호자·선생님·원장 사인 — 각자 핸드폰·웹에서 직접",
          "일지 문장 최종 확인",
          "제출 전 원장 확인"], WHITE)]):
        x = M + (col_w + 24) * i
        d.rounded_rectangle([x, y, x + col_w, y + 272], 16, fill=accent, outline=LINE, width=2)
        txt(d, (x + 26, y + 18), title, sans(23), CHAR if i == 0 else SAGE_D, bold=1)
        txt(d, (x + 26, y + 50), tag, sans(16), MUTED)
        yy = y + 80
        for it in items:
            d.ellipse([x + 26, yy + 8, x + 34, yy + 16], fill=SAGE if i == 0 else APRI)
            yy, _ = para(d, (x + 46, yy), it, sans(16.5), col_w - 76, 23, SOFT)
            yy += 7

    y += 292

    # ---------------- 도입 안내
    d.rounded_rectangle([M, y, W - M, y + 116], 18, fill=CHAR)
    txt(d, (M + 30, y + 16), "일시불 단일 패키지 · 월 구독 없음", sans(26), WHITE, bold=1)
    txt(d, (M + 30, y + 54), "비용은 센터 규모와 필요한 서식 범위를 확인한 뒤 직접 상담해서 안내드립니다. 상담 자리에서 확정합니다.",
        sans(18), (203, 216, 208))
    txt(d, (M + 30, y + 84), "무료체험 · 11월이나 12월 결제 엑셀 1건 → 3일 내 한 달치 완성본 (체험 비용 없음)",
        sans(18), (255, 214, 194), bold=1)

    y += 138

    # ---------------- 만든 사람 / 링크
    txt(d, (M, y), "만든 사람", sans(16), MUTED)
    txt(d, (M, y + 22), "허승룡 · 15년 경력 · 현재도 4개 센터를 운영 중인 원장 · 1급 언어재활사 · 부산가톨릭대 겸임교수",
        sans(20), CHAR, bold=1)
    lbl = txt(d, (M, y + 56), "데모 체험", sans(16), MUTED)
    txt(d, (M + lbl + 14, y + 54),
        "https://blueloveve-a11y.github.io/pickle-muse-bridge/promo/voicevoucher/demo/", sans(17), SAGE_D, bold=1)

    # ---------------- 각주
    d.rectangle([M, H - 84, W - M, H - 82], fill=LINE)
    para(d, (M, H - 70),
         "비교 정보는 2026-12-18 각 사 공개 홈페이지에서 확인한 내용이며, 가격·기능은 상대가 바꿀 수 있어 확인일을 함께 적습니다. "
         "아동·보호자 개인정보가 담긴 화면은 이 자료에 넣지 않았습니다.",
         sans(14), CW, 21, MUTED)

    save(img, os.path.join(OUT, "voicevoucher_one_page_summary.png"))


if __name__ == "__main__":
    build()
