#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 B2B 카드뉴스 5·6종 (1080×1080) — 2026-12-19 마스터 기준.

- 지도 점검 표기는 '매년 받는 지도 점검'으로 통일
- 제작자 소개: '15년 경력 · 현재도 4개 센터를 운영 중인 원장' (실제 센터명 미노출)
- 공개 카드에 구체 금액 숫자 미기재 (일시불 단일 패키지 · 구독료 없음 · 구체 조건은 상담 후 안내)
- '원장 추천 리워드' (금액 숫자 미기재, 조건은 상담 시 안내)
- 사유서: 이상결제 대상만 자동 탐지 후 빈 사유서 양식 산출 — 사유·일시는 센터가 직접 작성
- 서명: 핸드폰·웹에서 이용자·보호자·선생님·원장이 각자 직접 서명
- 카드 5: vv-sales-card-5-audit-prep.png — 매년 받는 2월·8월 지도 점검 + 지원 사업 3종 한눈표
- 카드 6: vv-sales-card-6-referral-reward.png — 4개 센터 운영 원장 제작 실전 행정툴 + 원장 추천 리워드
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
CW = W - 2 * M  # 904


def fit_txt(d, xy, s, path_fn, size, max_w, **kw):
    """max_w에 맞을 때까지 폰트 크기를 줄여 한 줄로 그린다."""
    sz = size
    while sz > 12 and tlen(d, s, path_fn(sz)) > max_w:
        sz -= 1
    return txt(d, xy, s, path_fn(sz), **kw)


# ------------------------------------------------------------------ 5. 지도 점검 대비
def card5():
    img = bg(W, H, [(1044, 56, 330, 250, APRI, 16), (16, 1060, 340, 270, SAGE, 12)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 05 / 06")

    pill(d, (M, 144), "매년 받는 지도 점검 대비 · 2월 · 8월", sans(21))

    # 헤드라인
    y1 = 202
    fit_txt(d, (M, y1), "매년 받는 2월·8월 지도 점검,", serif, 46, CW, fill=CHAR, bold=1)
    y2 = y1 + 56
    x = txt(d, (M, y2), "아직도 ", serif(46), CHAR, bold=1)
    w = txt(d, (M + x, y2), "막판에 몰아치시나요?", serif(46), APRI_D, bold=1)
    d.rectangle([M + x, y2 + 54, M + x + w, y2 + 60], fill=APRI)

    para(d, (M, 326),
         "지도 점검 서식은 매년 같은 시기에 돌아옵니다. 결제 엑셀 1건에서 일지·일정표·보고서·사유서·서명까지 "
         "한 흐름으로 이어지면, 막판에 몰아치지 않아도 됩니다.",
         sans(19), CW, 27, SOFT)

    # 한 흐름 스트립
    steps = ["결제 엑셀 1건", "일지·일정표", "지도 점검 서식", "사유서 빈 양식", "각자 직접 서명"]
    sx, sy = M, 392
    for i, s in enumerate(steps):
        f = sans(16)
        tw = tlen(d, s, f) + 24
        d.rounded_rectangle([sx, sy, sx + tw, sy + 34], 17, fill=SAGE_T,
                            outline=(206, 222, 214), width=2)
        txt(d, (sx + 12, sy + 7), s, f, SAGE_D, bold=1)
        sx += tw
        if i < len(steps) - 1:
            arrow(d, sx + 4, sx + 28, sy + 17, APRI_D, 3)
            sx += 32
    assert sx <= W - M + 2, sx

    # 지도 점검 서식 3카드
    ay, ah, gap = 440, 158, 12
    cw = (CW - gap * 2) // 3
    cards = [
        ("2월 지도 점검", "2월", [["일지·일정표", "제공계획서"], ["중간보고서", "설문지"]],
         ["4종 서식 한 번에 준비"]),
        ("8월 지도 점검", "8월", [["일지·일정표", "중간보고서"], ["설문지"]],
         ["3종 서식 한 번에 준비"]),
        ("그 밖의 서류", "상시", [["사유서"], ["종결 보고서"]],
         ["사유·일시는 센터가 직접 작성", "종결 보고서는 2개월 연속 공백 시 자동 생성"]),
    ]
    for ci, (title, tag, chip_rows, notes) in enumerate(cards):
        cx = M + ci * (cw + gap)
        card_rect(d, [cx, ay, cx + cw, ay + ah], 20, WHITE, LINE, 2)
        d.rounded_rectangle([cx, ay, cx + 6, ay + 44], 3, fill=SAGE if ci < 2 else APRI)
        # 태그 원
        d.ellipse([cx + cw - 58, ay + 14, cx + cw - 18, ay + 54], fill=SAGE_T if ci < 2 else APRI_T)
        tsz = 16 if len(tag) == 2 else 14
        tw = tlen(d, tag, sans(tsz))
        txt(d, (cx + cw - 38 - tw / 2, ay + 25 if tsz == 16 else ay + 27), tag,
            sans(tsz), SAGE_D if ci < 2 else APRI_D, bold=1)
        fit_txt(d, (cx + 20, ay + 16), title, sans, 21, cw - 92, fill=CHAR, bold=1)

        cy = ay + 54
        for row in chip_rows:
            px = cx + 20
            for ch in row:
                f = sans(14)
                tw = tlen(d, ch, f) + 18
                if px + tw > cx + cw - 14:
                    break
                d.rounded_rectangle([px, cy, px + tw, cy + 27], 9,
                                    fill=SAGE_T, outline=(206, 222, 214), width=1)
                txt(d, (px + 9, cy + 5), ch, f, SAGE_D)
                px += tw + 6
            cy += 31

        for ni, note in enumerate(notes):
            fit_txt(d, (cx + 20, ay + 122 + ni * 17), note, sans, 13, cw - 34, fill=MUTED)

    # 지원 사업 3종 한눈표
    txt(d, (M, 612), "지원 사업 3종 한눈표", sans(22), CHAR, bold=1)
    txt(d, (W - M, 618), "한 달 결제 엑셀 1건으로 한 번에 정리", sans(15), MUTED, anchor="ra")

    by, bh = 646, 158
    progs = [
        ("발달재활서비스", SAGE, ["일지·일정표", "제공계획서·중간보고서·설문지", "사유서 빈 양식 산출"]),
        ("지역사회서비스투자사업", APRI_D, ["기록지·일정표", "가~마형 본인부담금 자동계산", "사유서 빈 양식 산출"]),
        ("교육청 마중물", SAGE, ["개별치료일지", "연간계획서 3종", "출석부"]),
    ]
    for pi, (name, col, items) in enumerate(progs):
        px = M + pi * (cw + gap)
        card_rect(d, [px, by, px + cw, by + bh], 20, WHITE, LINE, 2)
        d.rounded_rectangle([px + 10, by + 10, px + cw - 10, by + 48], 12, fill=col)
        fit_txt(d, (px + cw / 2, by + 20), name, sans, 18, cw - 36, fill=WHITE,
                anchor="ma", bold=1)
        iy = by + 62
        for it in items:
            d.ellipse([px + 22, iy + 8, px + 28, iy + 14], fill=col)
            fit_txt(d, (px + 38, iy), it, sans, 15, cw - 56, fill=SOFT)
            iy += 30

    # 사유서·서명 원칙 박스
    ry, rh = 820, 84
    d.rounded_rectangle([M, ry, W - M, ry + rh], 20, fill=CHAR)
    txt(d, (M + 24, ry + 18), "사유서·서명", sans(17), (255, 217, 198), bold=1)
    txt(d, (M + 24, ry + 44), "원칙", sans(17), (255, 217, 198), bold=1)
    d.line([(M + 130, ry + 18), (M + 130, ry + rh - 18)], fill=(78, 98, 92), width=2)
    fit_txt(d, (M + 150, ry + 18),
            "사유서는 이상결제 대상만 자동 탐지해 빈 사유서 양식 산출 — 사유·일시는 센터가 직접 작성",
            sans, 17, CW - 174, fill=WHITE)
    fit_txt(d, (M + 150, ry + 46),
            "서명은 핸드폰·웹에서 이용자·보호자·선생님·원장이 각자 직접 서명",
            sans, 17, CW - 174, fill=WHITE)

    footer(d, W, "무료 체험 · 샘플 결제 엑셀 1건 → 3일 내 한 달치 완성본", "05 / 06")
    save(img, os.path.join(OUT, "vv-sales-card-5-audit-prep.png"))


# ------------------------------------------------------------------ 6. 원장 추천 리워드
def card6():
    img = bg(W, H, [(1050, 70, 350, 280, SAGE, 14), (16, 1066, 350, 290, APRI, 16)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 06 / 06")

    pill(d, (M, 144), "만든 사람 · 원장 추천 리워드", sans(21))

    # 헤드라인 (필수 제작자 소개 문구)
    y1 = 202
    x = txt(d, (M, y1), "15년 경력 · ", serif(46), CHAR, bold=1)
    fit_txt(d, (M + x, y1), "현재도 4개 센터를", serif, 46, CW - x, fill=SAGE_D, bold=1)
    y2 = y1 + 56
    x2 = txt(d, (M, y2), "운영 중인 원장이 직접 만든 ", serif(46), CHAR, bold=1)
    w2 = txt(d, (M + x2, y2), "실전 행정툴", serif(46), APRI_D, bold=1)
    d.rectangle([M + x2, y2 + 54, M + x2 + w2, y2 + 60], fill=APRI)

    para(d, (M, 326),
         "센터를 운영하며 매달 쓰는 프로그램을, 같은 현장에서 그대로 쓸 수 있게 정리했습니다.",
         sans(19), CW, 27, SOFT)

    # 핵심 4카드 2×2
    gy, gh, ggap = 372, 116, 12
    gw = (CW - ggap) // 2
    feats = [
        ("01", "센터별 독립 웹 주소 · 독립 DB",
         "센터마다 독립 웹 주소와 독립 DB로 따로 개설합니다.\n다른 센터 자료와 섞이지 않습니다.", SAGE),
        ("02", "본인 AI 키 연동",
         "설정에서 본인 AI 키를 등록하면 음성·메모가\n회기별 일지 문장으로 정리됩니다.", SAGE),
        ("03", "월 구독료 0원 · 일시불 단일 패키지",
         "한 번 도입하면 끝, 매달 이어지는 구독료가 없습니다.\n구체 조건은 상담 후 안내드립니다.", APRI),
        ("04", "무료 체험",
         "샘플 결제 엑셀 1건으로 한 달치 완성본을\n먼저 받아보고 결정하시면 됩니다.", APRI),
    ]
    for fi, (no, title, desc, col) in enumerate(feats):
        fx = M + (fi % 2) * (gw + ggap)
        fy = gy + (fi // 2) * (gh + ggap)
        card_rect(d, [fx, fy, fx + gw, fy + gh], 20, WHITE, LINE, 2)
        d.rounded_rectangle([fx, fy + 16, fx + 6, fy + 44], 3, fill=col)
        txt(d, (fx + 22, fy + 14), no, sans(15), col, bold=1)
        fit_txt(d, (fx + 58, fy + 12), title, sans, 20, gw - 78, fill=CHAR, bold=1)
        dy = fy + 50
        for ln in desc.split("\n"):
            fit_txt(d, (fx + 22, dy), ln, sans, 15, gw - 42, fill=SOFT)
            dy += 23

    # 원장 추천 리워드 밴드
    ry, rh = 632, 168
    d.rounded_rectangle([M, ry, W - M, ry + rh], 24, fill=CHAR)
    pill(d, (M + 28, ry + 22), "원장 추천 리워드", sans(20), fg=APRI_D, bgc=APRI_T)
    fit_txt(d, (M + 28, ry + 72),
            "동료 원장님께 소개해 주시면, 원장 추천 리워드로 혜택을 드립니다.",
            sans, 24, CW - 56, fill=WHITE, bold=1)
    fit_txt(d, (M + 28, ry + 110),
            "직접 소개해 주신 원장님 기준으로 혜택을 드리며, 자세한 조건은 상담 시 안내드립니다.",
            sans, 16, CW - 56, fill=(214, 228, 222))
    fit_txt(d, (M + 28, ry + 136),
            "소개받은 원장님께는 샘플 결제 엑셀 1건 무료 체험부터 시작합니다.",
            sans, 16, CW - 56, fill=(214, 228, 222))

    # 도입 절차 스트립
    txt(d, (M, 824), "도입 절차", sans(17), MUTED, bold=1)
    steps = ["① 무료 체험", "② 상담·조건 안내", "③ 센터 전용 개설", "④ 주소·계정 전달"]
    sx, sy = M + 96, 816
    for i, s in enumerate(steps):
        f = sans(15)
        tw = tlen(d, s, f) + 22
        d.rounded_rectangle([sx, sy, sx + tw, sy + 32], 16, fill=SAGE_T,
                            outline=(206, 222, 214), width=2)
        txt(d, (sx + 11, sy + 7), s, f, SAGE_D, bold=1)
        sx += tw
        if i < len(steps) - 1:
            arrow(d, sx + 4, sx + 26, sy + 16, APRI_D, 3)
            sx += 30
    assert sx <= W - M + 2, sx

    footer(d, W, "일시불 단일 패키지 · 구독료 없음 · 구체 조건은 상담 후 안내", "06 / 06")
    save(img, os.path.join(OUT, "vv-sales-card-6-referral-reward.png"))


if __name__ == "__main__":
    card5()
    card6()
