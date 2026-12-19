#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 5열 비교표 카드 (1080×1080) — 2026-12-19 마스터 기준.

- 열 구성: 항목 | 기존 수작업 | 일반 ERP | 범용 폼/시트 | 보이스바우처
- 보이스바우처 열: 세이지그린 배경 + '현직 원장 제작 · 추천' 배지 강조
- '매년 받는 지도 점검' 용어 통일, 구체 금액 숫자 0건
- 사유서: 이상결제 대상만 자동 탐지 후 빈 사유서 양식 산출 — 사유·일시는 센터가 직접 작성
- 서명: 핸드폰·웹에서 바로 사인 가능(각자 직접 사인)
"""
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, CREAM2, LINE, MUTED, SAGE,  # noqa: E402
                       SAGE_D, SAGE_T, SOFT, WHITE, bg, brand_row, footer,
                       para, pill, save, sans, serif, tlen, txt, wrap)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080
M = 36
LABEL_W = 150
GAP = 6
COL_W = (W - 2 * M - LABEL_W - GAP * 4) // 4  # 208
X0 = M
X_COLS = [X0 + LABEL_W + GAP + i * (COL_W + GAP) for i in range(4)]

HEAD_TOP = 240
HEAD_H = 98
ROW_TOP = HEAD_TOP + HEAD_H + 6
ROW_H = 110
ROW_GAP = 6

COLS = ["기존 수작업", "일반 ERP", "범용 폼/시트", "보이스바우처"]

ROWS = [
    ("도입 방식 ·\n월 구독 여부", [
        [("n", "매달 사람이 반복 정리"), ("n", "별도 프로그램 없음")],
        [("n", "구축·설정이 필요한 경우 많음"), ("n", "제품마다 월 구독 구조")],
        [("n", "양식을 직접 만들어 사용"), ("n", "월 사용료가 붙는 경우 많음")],
        [("m", "일시불 단일 패키지"), ("s", "월 구독 없음 · 도입 조건은 상담 후 안내")],
    ]),
    ("매년 받는\n2월·8월\n지도 점검 서류", [
        [("n", "서식마다 손으로 옮겨 적고 취합")],
        [("n", "센터 서식·점검 양식은 별도 준비")],
        [("n", "양식을 직접 설계해 취합")],
        [("m", "일지·일정표부터 제공계획서·중간보고서·설문지·종결 보고서까지"),
         ("s", "한 흐름으로 빈 양식 준비")],
    ]),
    ("이상결제 탐지 및\n빈 사유서 양식 산출", [
        [("n", "하나씩 눈으로 찾아 직접 작성")],
        [("n", "탐지 기능은 제품마다 다름")],
        [("n", "탐지 없이 양식만 관리")],
        [("m", "이상결제 대상만 자동 탐지 후 빈 사유서 양식 산출"),
         ("s", "사유·일시는 센터가 직접 작성")],
    ]),
    ("핸드폰·웹\n각자 직접 사인", [
        [("n", "종이로 인쇄해 돌려 받기")],
        [("n", "앱·단말 등 제품마다 다름")],
        [("n", "서명 칸을 직접 설계")],
        [("m", "핸드폰·웹에서 바로 사인"),
         ("s", "이용자·보호자·선생님·원장 각자 직접 사인")],
    ]),
    ("AI 일지 ·\n센터별 독립 운영", [
        [("n", "AI 도움 없이 손으로 작성")],
        [("n", "기능·요금은 제품마다 다름")],
        [("n", "AI 연동을 직접 구성")],
        [("m", "말로 남기면 회기별 일지 문장으로"),
         ("s", "센터별 독립 웹 주소 · 독립 DB · 본인 AI 키 연동")],
    ]),
]


def soft_shadow(img, box, r=14, off=3, alpha=34):
    from PIL import Image, ImageFilter
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([box[0] + off, box[1] + off + 2, box[2] + off, box[3] + off + 2],
                         r, fill=(58, 96, 86, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    img.paste(sh, (0, 0), sh)


def wrap_hard(d, s, f, max_w):
    """공백이 없어도 max_w를 넘는 단어는 '·' 뒤 우선, 다음 글자 단위로 강제 줄바꿈."""
    def tokens(w):
        # '·' 뒤에서 끊을 수 있게 토큰화
        parts, buf = [], ""
        for ch in w:
            buf += ch
            if ch == "·":
                parts.append(buf)
                buf = ""
        if buf:
            parts.append(buf)
        out = []
        for p in parts:
            if tlen(d, p, f) <= max_w:
                out.append(p)
            else:
                piece = ""
                for ch in p:
                    if piece and tlen(d, piece + ch, f) > max_w:
                        out.append(piece)
                        piece = ch
                    else:
                        piece += ch
                out.append(piece)
        return out

    lines = []
    for para_txt in s.split("\n"):
        cur = ""
        for w in para_txt.split(" "):
            for ti, tk in enumerate(tokens(w)):
                sep = " " if (ti == 0 and cur) else ""
                cand = cur + sep + tk
                if tlen(d, cand.rstrip(), f) <= max_w:
                    cur = cand
                else:
                    if cur:
                        lines.append(cur.rstrip())
                    cur = tk
        lines.append(cur.rstrip())
    return lines


def draw_lines(d, x, y, lines, max_w, lh, check_box=None):
    """lines: list of (style, text). style m=강조, s=보조, n=일반."""
    cy = y
    for style, s in lines:
        if style == "m":
            f, col, bold, stp = sans(15), WHITE, 1, 3
        elif style == "s":
            f, col, bold, stp = sans(13), (214, 232, 224), 0, 6
        else:
            f, col, bold, stp = sans(14), SOFT, 0, 2
        for ln in wrap_hard(d, s, f, max_w):
            txt(d, (x, cy), ln, f, col, bold=bold)
            cy += lh
        cy += stp
    if check_box and cy > check_box[3] - 4:
        print("WARN overflow", check_box, "bottom", cy)
    return cy


def build():
    img = bg(W, H, [(1044, 40, 320, 240, APRI, 14), (10, 1070, 320, 250, SAGE, 12)])
    d = ImageDraw.Draw(img)
    brand_row(d, W, "원장님 직통 안내 07 / 07", left=M + 16, y=62)

    pill(d, (M + 16, 112), "5열 비교표 · 한눈에 비교", sans(20))
    txt(d, (M + 16, 166), "기존 방식과 나란히 놓고 비교했습니다", serif(42), CHAR, bold=1)

    # ---- 헤더 행
    d.rounded_rectangle([X0, HEAD_TOP, X0 + LABEL_W, HEAD_TOP + HEAD_H], 14,
                        fill=CREAM2, outline=LINE, width=2)
    txt(d, (X0 + LABEL_W / 2, HEAD_TOP + 38), "항목", sans(18), SOFT, anchor="ma", bold=1)

    for i, name in enumerate(COLS[:3]):
        cx = X_COLS[i]
        d.rounded_rectangle([cx, HEAD_TOP, cx + COL_W, HEAD_TOP + HEAD_H], 14,
                            fill=WHITE, outline=LINE, width=2)
        txt(d, (cx + COL_W / 2, HEAD_TOP + 38), name, sans(19), CHAR, anchor="ma", bold=1)

    # 보이스바우처 헤더 — 위로 살짝 솟은 세이지그린 카드 + 배지
    hx = X_COLS[3]
    hbox = [hx, HEAD_TOP - 18, hx + COL_W, HEAD_TOP + HEAD_H]
    soft_shadow(img, hbox, 16, off=4, alpha=60)
    d.rounded_rectangle(hbox, 16, fill=SAGE, outline=SAGE_D, width=2)
    bw = tlen(d, "현직 원장 제작 · 추천", sans(13)) + 22
    bx = hx + (COL_W - bw) / 2
    d.rounded_rectangle([bx, hbox[1] + 12, bx + bw, hbox[1] + 40], 14, fill=APRI_T)
    txt(d, (bx + 11, hbox[1] + 17), "현직 원장 제작 · 추천", sans(13), APRI_D, bold=1)
    txt(d, (hx + COL_W / 2, hbox[1] + 56), "보이스바우처", serif(23), WHITE, anchor="ma", bold=1)

    # ---- 본문 행
    for r, (label, cells) in enumerate(ROWS):
        y = ROW_TOP + r * (ROW_H + ROW_GAP)
        # 항목 칸
        d.rounded_rectangle([X0, y, X0 + LABEL_W, y + ROW_H], 14, fill=CREAM2,
                            outline=LINE, width=2)
        llines = label.split("\n")
        lsz = 16
        while lsz > 11 and max(tlen(d, ln, sans(lsz)) for ln in llines) > LABEL_W - 18:
            lsz -= 1
        lf = sans(lsz)
        lh = 22
        ty = y + (ROW_H - lh * len(llines)) / 2 - 2
        for ln in llines:
            txt(d, (X0 + LABEL_W / 2, ty), ln, lf, CHAR, anchor="ma", bold=1)
            ty += lh

        # 기존 수작업·ERP·폼/시트
        for ci in range(3):
            cx = X_COLS[ci]
            d.rounded_rectangle([cx, y, cx + COL_W, y + ROW_H], 14, fill=WHITE,
                                outline=LINE, width=1)
            draw_lines(d, cx + 12, y + 14, cells[ci], COL_W - 24, 19,
                       check_box=(cx, y, cx + COL_W, y + ROW_H))

        # 보이스바우처 강조 열
        cx = X_COLS[3]
        soft_shadow(img, [cx, y, cx + COL_W, y + ROW_H], 14, off=2, alpha=40)
        d.rounded_rectangle([cx, y, cx + COL_W, y + ROW_H], 14, fill=SAGE,
                            outline=SAGE_D, width=2)
        draw_lines(d, cx + 13, y + 14, cells[3], COL_W - 26, 20,
                   check_box=(cx, y, cx + COL_W, y + ROW_H))

    # ---- 각주·푸터
    txt(d, (X0, 922), "※ 제품마다 다른 항목은 '제품마다 다름'으로 표기했습니다. 구체 금액은 상담 후 안내합니다.",
        sans(13), MUTED)
    footer(d, W, "무료 체험 · 샘플 결제 엑셀 1건 → 3일 내 한 달치 완성본", "07 / 07", y=1008, left=X0)
    save(img, os.path.join(OUT, "vv-sales-card-7-compare5col.png"))


if __name__ == "__main__":
    build()
