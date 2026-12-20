#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 B2B 카드뉴스 9·10종 (1080×1080) — 2026-12-19 마스터 기준.

- 카드 9: vv-sales-card-9-inspection-qa.png
  「매년 2·8월 지도 점검, 원장님들이 가장 많이 묻는 4가지」
  Q1 데이터 분리 · Q2 사유서·서명 원칙 · Q3 일시불·구독 없음 · Q4 현직 원장 제작
- 카드 10: vv-sales-card-10-referral-reward.png
  「현직 원장 제작 · 추천 — 원장 추천 리워드 안내」
  동료 원장 1:1 소개 · 소개하신 원장님과 새로 도입하신 원장님 모두에게 혜택
- 공개 카드에 구체 금액 숫자 0건 · 실제 센터명 0건 · 동료 원장 1:1 소개 톤 유지
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, arrow, bg, brand_row,
                       card_rect, footer, pill, save, sans, serif, tlen,
                       txt, wrap)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080
M = 88
CW = W - 2 * M  # 904


def fit_txt(d, xy, s, path_fn, size, max_w, **kw):
    sz = size
    while sz > 12 and tlen(d, s, path_fn(sz)) > max_w:
        sz -= 1
    return txt(d, xy, s, path_fn(sz), **kw)


# ------------------------------------------------------------------ 9. 지도 점검 Q&A 4선
QA = [
    ("Q1", "센터 자료가 다른 곳과 섞이지 않나요?", "데이터 분리",
     "센터별 DB · 원장님 구글 계정 기반으로 완전 분리 운영합니다. 다른 센터 자료와 섞이지 않습니다."),
    ("Q2", "사유서나 서명도 자동으로 대신 채워주나요?", "사유서·서명",
     "아니요. 이상결제 대상만 자동 탐지해 빈 사유서 양식을 산출하며, 사유·일시는 센터가 직접 작성합니다.\n"
     "서명은 핸드폰·웹에서 각자가 직접 사인합니다."),
    ("Q3", "매달 구독료가 계속 나가나요?", "도입 방식",
     "아니요. 단일 패키지 일시불 도입형으로 월 구독이 없습니다. 도입 조건은 상담 후 안내드립니다."),
    ("Q4", "실제 센터 운영에 맞는지 믿을 수 있나요?", "제작자",
     "15년 경력 · 현재도 4개 센터를 운영 중인 원장이 직접 설계하고 현장에서 사용 중입니다."),
]


def card9():
    img = bg(W, H, [(1044, 56, 330, 250, APRI, 15), (16, 1060, 340, 270, SAGE, 12)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 09 / 10")

    pill(d, (M, 144), "매년 2·8월 지도 점검 · 원장님 질문 4가지", sans(21))

    # 헤드라인 2줄
    y1 = 202
    fit_txt(d, (M, y1), "매년 2·8월 지도 점검,", serif, 46, CW, fill=CHAR, bold=1)
    y2 = y1 + 56
    pre = "원장님들이 가장 많이 묻는 "
    x = txt(d, (M, y2), pre, serif(46), CHAR, bold=1)
    w = txt(d, (M + x, y2), "4가지", serif(46), APRI_D, bold=1)
    d.rectangle([M + x, y2 + 54, M + x + w, y2 + 60], fill=APRI)

    txt(d, (M, 326), "지도 점검을 앞두고 상담에서 가장 많이 나온 질문을 모았습니다.",
        sans(18), SOFT)

    # Q&A 4행
    qy0 = 362
    qh = 124
    qgap = 14
    for i, (tag, q, cat, a) in enumerate(QA):
        y = qy0 + i * (qh + qgap)
        card_rect(d, [M, y, W - M, y + qh], 20, WHITE, LINE, 2)

        # Q 배지
        cx, cy = M + 52, y + 40
        d.ellipse([cx - 25, cy - 25, cx + 25, cy + 25], fill=SAGE)
        qw = tlen(d, tag, sans(17))
        txt(d, (cx - qw / 2, cy - 11), tag, sans(17), WHITE, bold=1)

        fit_txt(d, (M + 92, y + 22), q, sans, 22, CW - 92 - 96, fill=CHAR, bold=1)
        txt(d, (W - M - 24, y + 27), cat, sans(14), APRI_D, anchor="ra", bold=1)

        ay = y + 62
        for ln in wrap(d, a, sans(16), CW - 92 - 24):
            fit_txt(d, (M + 92, ay), ln, sans, 16, CW - 92 - 24, fill=SOFT)
            ay += 24
        if ay > y + qh - 6:
            print("WARN card9 row overflow", i + 1, ay, y + qh)

    txt(d, (M, 916), "※ 더 궁금한 점은 상담에서 그대로 답해 드립니다. 구체 금액은 상담 후 안내합니다.",
        sans(13), MUTED)
    footer(d, W, "무료 체험 · 샘플 결제 엑셀 1건 → 3일 내 한 달치 완성본", "09 / 10")
    save(img, os.path.join(OUT, "vv-sales-card-9-inspection-qa.png"))


# ------------------------------------------------------------------ 10. 원장 추천 리워드
def card10():
    img = bg(W, H, [(1050, 70, 350, 280, SAGE, 14), (16, 1066, 350, 290, APRI, 15)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 10 / 10")

    pill(d, (M, 144), "현직 원장 제작 · 추천 — 원장 추천 리워드", sans(21))

    # 헤드라인
    y1 = 202
    fit_txt(d, (M, y1), "동료 원장님께 소개해 주시면,", serif, 46, CW, fill=CHAR, bold=1)
    y2 = y1 + 56
    x = txt(d, (M, y2), "두 분 모두에게 ", serif(46), CHAR, bold=1)
    w = txt(d, (M + x, y2), "원장 추천 리워드", serif(46), APRI_D, bold=1)
    d.rectangle([M + x, y2 + 54, M + x + w, y2 + 60], fill=APRI)

    lead = ("먼저 도입해 쓰시는 원장님이 동료 원장님께 소개해 주시면, "
            "소개하신 원장님과 새로 도입하신 원장님 모두에게 혜택을 드립니다.")
    ly = 330
    for ln in wrap(d, lead, sans(18), CW):
        fit_txt(d, (M, ly), ln, sans, 18, CW, fill=SOFT)
        ly += 26

    # 소개하신 원장님 / 새로 도입하신 원장님 2카드
    by, bh = 398, 202
    gap = 16
    bw = (CW - gap) // 2
    boxes = [
        ("소개하신 원장님", SAGE, SAGE_T,
         "먼저 도입해 쓰시는 원장님",
         ["원장 추천 리워드로 혜택을 드립니다.",
          "직접 소개해 주신 원장님 기준으로 안내합니다.",
          "구체적인 조건은 상담 시 안내드립니다."]),
        ("새로 도입하신 원장님", APRI_D, APRI_T,
         "소개받고 새로 도입하시는 원장님",
         ["도입하신 원장님께도 혜택을 드립니다.",
          "샘플 결제 엑셀 1건 무료 체험부터 시작합니다.",
          "구체적인 조건은 상담 시 안내드립니다."]),
    ]
    for i, (label, col, tint, title, items) in enumerate(boxes):
        bx = M + i * (bw + gap)
        card_rect(d, [bx, by, bx + bw, by + bh], 22, WHITE, LINE, 2)
        d.rounded_rectangle([bx, by + 18, bx + 6, by + 58], 3, fill=col)
        # 상단 라벨 pill
        lw = tlen(d, label, sans(17)) + 28
        d.rounded_rectangle([bx + 22, by + 18, bx + 22 + lw, by + 52], 17, fill=tint)
        txt(d, (bx + 36, by + 25), label, sans(17), col, bold=1)
        fit_txt(d, (bx + 22, by + 66), title, sans, 20, bw - 44, fill=CHAR, bold=1)
        iy = by + 106
        for it in items:
            d.ellipse([bx + 24, iy + 8, bx + 31, iy + 15], fill=col)
            fit_txt(d, (bx + 42, iy), it, sans, 15, bw - 62, fill=SOFT)
            iy += 29

    # 진행 순서 3단계
    txt(d, (M, 628), "이렇게 진행됩니다", sans(19), CHAR, bold=1)
    sy, sh = 664, 126
    sgap = 12
    sw = (CW - sgap * 2) // 3
    steps = [
        ("01", "동료 원장님께 소개", "원장님 성함과 연락처를\n전해 주시면 됩니다."),
        ("02", "상담 · 조건 안내", "지원사업·서식 범위를 확인하고\n조건과 혜택을 안내드립니다."),
        ("03", "도입 후 리워드 안내", "도입이 끝나면 두 원장님께\n리워드 혜택을 안내합니다."),
    ]
    for i, (no, title, desc) in enumerate(steps):
        sx = M + i * (sw + sgap)
        card_rect(d, [sx, sy, sx + sw, sy + sh], 20, WHITE, LINE, 2)
        cx, cy = sx + 42, sy + 40
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=SAGE_T)
        nw = tlen(d, no, sans(16))
        txt(d, (cx - nw / 2, cy - 10), no, sans(16), SAGE_D, bold=1)
        fit_txt(d, (sx + 74, sy + 28), title, sans, 18, sw - 92, fill=CHAR, bold=1)
        dy = sy + 74
        for ln in desc.split("\n"):
            fit_txt(d, (sx + 20, dy), ln, sans, 14, sw - 36, fill=SOFT)
            dy += 21
        if i < 2:
            arrow(d, sx + sw + 1, sx + sw + sgap + 1, sy + sh / 2, APRI_D, 2)

    # 하단 안내 밴드
    ry, rh = 810, 104
    d.rounded_rectangle([M, ry, W - M, ry + rh], 22, fill=CHAR)
    fit_txt(d, (M + 28, ry + 18),
            "원장 추천 리워드는 동료 원장님 1:1 소개 혜택입니다 · 구체적인 조건은 상담 시 안내",
            sans, 19, CW - 56, fill=WHITE, bold=1)
    fit_txt(d, (M + 28, ry + 50),
            "15년 경력 · 현재도 4개 센터를 운영 중인 원장이 직접 만들고 현장에서 씁니다.",
            sans, 15, CW - 56, fill=(255, 217, 198))
    fit_txt(d, (M + 28, ry + 74),
            "일시불 단일 패키지 · 월 구독 없음 · 도입 조건은 상담 후 안내",
            sans, 15, CW - 56, fill=(214, 228, 222))

    footer(d, W, "보이스바우처 · 매년 받는 지도 점검과 월말 서류를 한 흐름으로", "10 / 10")
    save(img, os.path.join(OUT, "vv-sales-card-10-referral-reward.png"))


if __name__ == "__main__":
    card9()
    card10()
