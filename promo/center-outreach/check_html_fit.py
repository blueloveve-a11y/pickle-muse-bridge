#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hometi_facility_brochure.html 의 A4 인쇄 레이아웃 높이를 근사 계산해 1장에 들어오는지 검사.
(PIL 로 같은 폰트·같은 글자폭을 측정해 CSS 박스 높이를 추정한다)
"""
from PIL import ImageFont
import sys

SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
PT2PX = 96 / 72
MM2PX = 96 / 25.4

_f = {}
def font(pt):
    px = round(pt * PT2PX)
    if px not in _f:
        _f[px] = ImageFont.truetype(SANS, px)
    return _f[px]

NO_START = set(".,!?、。·)]}」』’”%")

def lines(text, pt, width_mm):
    f = font(pt)
    maxw = width_mm * MM2PX
    out, cur = 0, ""
    for ch in text:
        if f.getlength(cur + ch) <= maxw:
            cur += ch
        else:
            if ch in NO_START:
                cur += ch
                continue
            out += 1
            cur = ch
    return out + (1 if cur else 0)

def th(text, pt, lh, width_mm):
    return lines(text, pt, width_mm) * pt * PT2PX * lh / MM2PX

PAGE_H = 297.0
PAD_T, PAD_B = 15.0, 13.0
CONTENT_W = 210.0 - 32.0
AVAIL = PAGE_H - PAD_T - PAD_B

S = dict(  # 사이즈 표 (build_html.py 와 동일하게 유지)
    brand=8.4, h1=19.0, sub=12.2, lead=9.0,
    kicker=6.8, hh=14.2, hp=8.6,
    sec=12.2, card_h3=10.4, card_p=7.8, cap=7.6,
    h_h3=10.0, h_p=7.4, h_sub=7.4,
    sh4=9.0, sp=7.5, note=6.9, step=7.8,
    partner=7.6, f_h5=9.4, f_tel=8.6, f_addr=6.2, f_ask=7.8, f_blog=6.2,
    w_k=5.2, w_n=12.8, w_r=6.1, w_c=6.2, w_t=5.8,
)
TXT = dict(
    lead="이동이 어려운 아이들을 위해, 치료사가 직접 기관으로 찾아갑니다.",
    hh="치료사가 직접 기관으로 찾아가 수업을 실시합니다",
    hp="꾸준히 치료를 받아야 하는데 움직이기 불편하거나, 시설 일정과 시간이 맞지 않아 센터 내원이 어려운 경우가 있습니다. 그런 아이들을 위해 치료사가 시설로 찾아가 아이에게 맞춘 수업을 진행합니다.",
    cap="치료 목표는 보호자와 시설 담당자께 함께 공유드리고, 아이의 변화도 나눕니다.",
    note="지원 대상과 금액은 해마다 기준이 달라질 수 있습니다. 장애 등록 여부와 관계없이 상담은 가능하며, 아이에게 맞는 방법을 함께 찾아드립니다.",
    partner="부산 기장·반송 지역 장애인거주시설 · 아동보호시설과 함께 방문 치료를 진행하고 있습니다.",
    s1="유치원·학교에 다니는 특수교육대상자 중 치료지원이 필요한 아이 · 월 최대 16만 원 범위(기관이용형·가정방문형)",
    s2="장애아동, 그리고 발달지연이 있는 영유아 · 소득 기준에 따라 지원",
    s3="지역사회서비스투자사업 등 아이에게 맞는 지원을 함께 확인해 드립니다",
    card_p=["발음·어휘·문장, 대화 주고받기", "놀이로 마음 표현, 관계와 정서",
            "감각 조절, 신체 협응과 집중", "주의집중·기억·문제해결"],
    h_p=["아이의 생활 공간에서 언어 자극과 상호작용", "그림·만들기로 마음 표현, 정서 안정"],
)

h = 0.0
log = []
def add(name, v):
    global h
    h += v
    log.append((name, round(v, 1), round(h, 1)))

# brand / title / lead
add("brand", S["brand"] * PT2PX * 1.2 / MM2PX + 2.6)
add("h1", th("아이 곁으로 찾아가는 치료", S["h1"], 1.2, CONTENT_W) + 1.4)
add("sub", th("홈티(기관 방문) 치료 안내", S["sub"], 1.3, CONTENT_W) + 1.8)
add("rule", 1.2 + 3.4)
add("lead", th(TXT["lead"], S["lead"], 1.55, CONTENT_W) + 4.0)

# banner
add("banner", 29.0 + 0.5)

# highlight box (padding 3 / 3.2, margin 4 / 4)
hw = CONTENT_W - 8.8
hh_ = (3.0 + S["kicker"] * PT2PX * 1.2 / MM2PX + 1.8
       + th(TXT["hh"], S["hh"], 1.3, hw) + 2.0
       + th(TXT["hp"], S["hp"], 1.6, hw))
add("highlight", hh_ + 3.2 + 3.8 + 3.8)
add("sec1", S["sec"] * PT2PX * 1.25 / MM2PX + 3.0)

# cards (padding 2.5 / 2.6, ico 7.2 + 2.5, h3 10.4 + 1.6, p)
card_inner_w = (CONTENT_W - 6.6) / 4 - 6.4
card_p_lines = max(lines(t, S["card_p"], card_inner_w) for t in TXT["card_p"])
card_h = (2.5 + 7.2 + 2.5 + S["card_h3"] * PT2PX * 1.2 / MM2PX + 1.6
          + card_p_lines * S["card_p"] * PT2PX * 1.5 / MM2PX + 2.6)
add("cards", card_h)

# hometi panel (padding 2.2 / 2.4, h2 12.2pt + 2.2, hcard, margin 4.4)
hcard_inner = (CONTENT_W - 8.0 - 2.2) / 2 - 6.0 - 8.0 - 2.8   # 2 cols, panel pad, card pad, ico, gap
h_p_lines = max(lines(t, S["h_p"], hcard_inner) for t in TXT["h_p"])
hcard_h = max(8.0, S["h_h3"] * PT2PX * 1.2 / MM2PX + 0.9
                    + h_p_lines * S["h_p"] * PT2PX * 1.4 / MM2PX) + 2.2 * 2
hometi_h = (1.8 + S["sec"] * PT2PX * 1.25 / MM2PX + 2.2 + hcard_h + 2.0 + 4.4)
add("hometi", hometi_h)
add("caption", th(TXT["cap"], S["cap"], 1.4, CONTENT_W) + 1.6 + 3.0)

# support section
add("sec2", S["sec"] * PT2PX * 1.25 / MM2PX + 3.0)
rows = 0.0
for t in ("s1", "s2", "s3"):
    rows += S["sh4"] * PT2PX * 1.2 / MM2PX + 0.5 + th(TXT[t], S["sp"], 1.5, CONTENT_W - 5.0)
rows += 1.6 * 2
add("support", rows)
add("note", th(TXT["note"], S["note"], 1.5, CONTENT_W) + 2.0 + 2.2)
add("steps", 2.4 * 2 + max(S["step"] * PT2PX / MM2PX, 3.8))
add("partner", th(TXT["partner"], S["partner"], 1.4, CONTENT_W) + 2.4)

# footer band = 두 카드 중 높은 쪽 (기관 카드 / 원장 카드)
foot = (2.8 + S["f_h5"] * PT2PX * 1.2 / MM2PX + 1.6 + S["f_tel"] * PT2PX * 1.2 / MM2PX + 1.0
        + th("부산 기장군 정관읍 정관로 391, 5층", S["f_addr"], 1.3, 46) * 1.0
        + 2.8 + 2.4 + th("요청하시면 직접 찾아뵙고 인사드리며 자세히 설명드리겠습니다.", S["f_ask"], 1.4, CONTENT_W - 72)
        + 1.8 + S["f_blog"] * PT2PX * 1.2 / MM2PX + 3.0)
who = (3.4 + S["w_k"] * PT2PX * 1.2 / MM2PX + 1.4
       + S["w_n"] * PT2PX * 1.15 / MM2PX + 2.2
       + th("정관언어발달센터 · 해오름아동발달센터 원장", S["w_r"], 1.4, 60)
       + 1.0 + th("1급 언어재활사 · 부산가톨릭대학교 언어청각치료학과 겸임교수", S["w_c"], 1.35, 60)
       + 2.2 + 2.0 + S["w_t"] * PT2PX * 1.4 / MM2PX + 3.0)
add("foot", max(foot, who))

for n, v, c in log:
    print(f"{n:10s} {v:7.1f}mm  cum {c:7.1f}mm")
print(f"\ncontent total = {h:.1f}mm / available {AVAIL:.1f}mm  → slack {AVAIL - h:+.1f}mm")
sys.exit(0 if h <= AVAIL else 1)
