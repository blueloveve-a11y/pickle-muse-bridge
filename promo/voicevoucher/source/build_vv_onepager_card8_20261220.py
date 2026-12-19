#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 대면 상담·공유용 1장 요약 카드 (1080×1350) — 2026-12-19 마스터 기준.

- 핵심 4블록:
  ① 매년 받는 2·8월 지도 점검 · 지원사업 3종 통합
  ② 15년 경력 · 현재도 4개 센터를 운영 중인 원장이 직접 만든 실무형
  ③ 이상결제 대상만 자동 탐지 후 빈 사유서 양식 산출 + 핸드폰·웹 각자 직접 사인
  ④ 월 구독 없는 일시불 도입 + 원장 추천 리워드 안내 · 조건은 상담 시 안내
- 공개 카드에 구체 금액 숫자 0건, '매년 받는 지도 점검' 용어 통일, 실제 센터명 0건
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, bg, brand_row, card_rect,
                       footer, pill, save, sans, serif, tlen, txt, wrap)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1080, 1350
M = 88
CW = W - 2 * M  # 904


def fit_txt(d, xy, s, path_fn, size, max_w, **kw):
    sz = size
    while sz > 12 and tlen(d, s, path_fn(sz)) > max_w:
        sz -= 1
    return txt(d, xy, s, path_fn(sz), **kw)


BLOCKS = [
    ("01", SAGE, SAGE_T,
     "매년 받는 2·8월 지도 점검 · 지원사업 3종 통합",
     ["발달재활서비스 · 지역사회서비스투자사업 · 교육청 마중물을 한곳에서 다룹니다.",
      "지도 점검은 제공계획서·중간보고서·설문지·종결 보고서까지 한 흐름으로 빈 양식 준비"]),
    ("02", SAGE, SAGE_T,
     "15년 경력 · 현재도 4개 센터를 운영 중인 원장이 직접 만든 실무형",
     ["현장에서 매달 쓰는 프로그램을 그대로 옮겼습니다. 설치·공동인증서 없이 웹에서 바로 씁니다.",
      "센터별 독립 웹 주소 · 독립 DB · 본인 AI 키 연동"]),
    ("03", APRI_D, APRI_T,
     "이상결제 대상만 자동 탐지 후 빈 사유서 양식 산출",
     ["사유·일시는 센터가 직접 작성 · 일지·종결보고서·설문까지 한 번에",
      "핸드폰·웹에서 바로 사인 가능 — 이용자·보호자·선생님·원장 각자 직접 사인"]),
    ("04", APRI_D, APRI_T,
     "월 구독 없는 일시불 도입 · 원장 추천 리워드",
     ["도입 조건은 상담 후 안내 · 원장 추천 리워드 자세한 조건도 상담 시 안내",
      "무료 체험 — 샘플 결제 엑셀 1건으로 3일 내 한 달치 완성본"]),
]


def build():
    img = bg(W, H, [(1050, 60, 360, 300, APRI, 15), (14, 1320, 380, 320, SAGE, 12)])
    d = ImageDraw.Draw(img)

    brand_row(d, W, "대면 상담용 1장 요약 · 08 / 08", left=M, y=72)

    pill(d, (M, 124), "원장님 대면 상담 · 공유용 1장 요약", sans(20))

    # 헤드라인
    y1 = 180
    txt(d, (M, y1), "매년 받는 2·8월 지도 점검,", serif(48), CHAR, bold=1)
    y2 = y1 + 58
    x2 = txt(d, (M, y2), "월말 서류까지 ", serif(48), CHAR, bold=1)
    w2 = txt(d, (M + x2, y2), "한 흐름으로", serif(48), APRI_D, bold=1)
    d.rectangle([M + x2, y2 + 56, M + x2 + w2, y2 + 62], fill=APRI)

    lead = ("보이스바우처는 센터 행정을 한 흐름으로 묶은 웹 프로그램입니다. "
            "아래 네 가지만 기억해 주세요.")
    ly = 314
    for ln in wrap(d, lead, sans(19), CW):
        fit_txt(d, (M, ly), ln, sans, 19, CW, fill=SOFT)
        ly += 28

    # 핵심 4블록
    by0 = 372
    bh = 152
    gap = 18
    for i, (no, col, tint, title, bodies) in enumerate(BLOCKS):
        y = by0 + i * (bh + gap)
        card_rect(d, [M, y, W - M, y + bh], 22, WHITE, LINE, 2)
        # 왼쪽 색 막대 + 번호 원
        d.rounded_rectangle([M, y + 20, M + 6, y + 62], 3, fill=col)
        cx, cy = M + 50, y + 44
        d.ellipse([cx - 25, cy - 25, cx + 25, cy + 25], fill=tint)
        nw = tlen(d, no, sans(18))
        txt(d, (cx - nw / 2, cy - 12), no, sans(18), col, bold=1)

        fit_txt(d, (M + 92, y + 18), title, sans, 25, CW - 116, fill=CHAR, bold=1)

        ty = y + 60
        for b in bodies:
            lines = wrap(d, b, sans(17), CW - 116)
            for ln in lines:
                fit_txt(d, (M + 92, ty), ln, sans, 17, CW - 116, fill=SOFT)
                ty += 26
        if ty > y + bh - 6:
            print("WARN block overflow", i + 1, ty, y + bh)

    # 하단 안내 밴드
    ry, rh = 1072, 126
    d.rounded_rectangle([M, ry, W - M, ry + rh], 22, fill=CHAR)
    fit_txt(d, (M + 28, ry + 18),
            "원장님, 샘플 결제 엑셀 1건으로 한 달치 완성본을 먼저 받아보세요",
            sans, 21, CW - 56, fill=WHITE, bold=1)
    fit_txt(d, (M + 28, ry + 52),
            "일시불 단일 패키지 · 월 구독 없음 · 도입 조건은 상담 후 안내",
            sans, 16, CW - 56, fill=(255, 217, 198))
    fit_txt(d, (M + 28, ry + 78),
            "무료 체험 · 샘플 결제 엑셀 1건 → 3일 내 한 달치 완성본",
            sans, 16, CW - 56, fill=(214, 228, 222))

    footer(d, W, "보이스바우처 · 매년 받는 지도 점검과 월말 서류를 한 흐름으로",
           "08 / 08", y=1272, left=M)
    save(img, os.path.join(OUT, "vv-sales-card-8-inperson-1pager.png"))


if __name__ == "__main__":
    build()
