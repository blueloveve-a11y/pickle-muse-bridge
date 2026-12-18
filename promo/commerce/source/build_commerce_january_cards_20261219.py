# -*- coding: utf-8 -*-
"""1월 설·신학기 제휴·위탁 비교 카드 2장 생성 (1080x1080).
- commerce-january-gift-card.png : 설·겨울 저반품 선물/생활 TOP 4 (고단가 가전 vs 생활·효도·육아)
- commerce-channel-split-card.png: 쇼핑커넥트 vs 쿠팡파트너스 vs 위탁판매 수익 구조 한눈표
PIL 조판, 한글은 Noto Sans/Serif CJK KR. 글자 넘침은 WARN으로 출력.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080

WARN = []


def F(size, serif=False):
    return ImageFont.truetype(SERIF if serif else SANS, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if tw(draw, trial, font) <= maxw:
            cur = trial
            continue
        if cur:
            lines.append(cur)
            cur = ""
        if tw(draw, word, font) <= maxw:
            cur = word
        else:
            for ch in word:
                if tw(draw, cur + ch, font) <= maxw:
                    cur += ch
                else:
                    lines.append(cur)
                    cur = ch
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, font, fill, lh=None):
    x0, y0 = xy
    lh = lh or int(font.size * 1.38)
    for i, ln in enumerate(lines):
        draw.text((x0, y0 + i * lh), ln, font=font, fill=fill)
    return y0 + len(lines) * lh


def rounded_shadow(base, box, radius, fill, shadow_alpha=70, offset=8, outline=None, width=1):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.rounded_rectangle((x0, y0 + offset, x1, y1 + offset), radius=radius,
                        fill=(5, 12, 24, shadow_alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    base.alpha_composite(sh)

    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    base.alpha_composite(layer)
    return ImageDraw.Draw(base)


def gradient(top, bottom):
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img.convert("RGBA")


def grain(img, amount=5):
    import random
    random.seed(11)
    px = img.load()
    for _ in range(24000):
        x = random.randrange(W)
        y = random.randrange(H)
        r, g, b, a = px[x, y]
        n = random.randint(-amount, amount)
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)),
                    max(0, min(255, b + n)), a)
    return img


def ink_text(draw, xy, text, font, fill):
    """글자 잉크 상단을 y에 맞춰 그린다(폰트 상단 여백 보정)."""
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font)
    draw.text((x, y - bbox[1]), text, font=font, fill=fill)
    return y + (bbox[3] - bbox[1])


def chip(base, xy, text, font, fg, bg, pad_x=20, pad_y=10, border=None):
    d0 = ImageDraw.Draw(base)
    x, y = xy
    w = tw(d0, text, font)
    box = (x, y, x + w + pad_x * 2, y + font.size + pad_y * 2)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=bg, outline=border, width=1)
    base.alpha_composite(layer)
    ImageDraw.Draw(base).text((x + pad_x, y + pad_y - 2), text, font=font, fill=fg)
    return box


def chip_right(base, right_x, y, text, font, fg, bg, pad_x=12, pad_y=6, border=None):
    """오른쪽 끝을 right_x에 맞춰 칩을 그린다. (x0, y0, x1, y1) 반환."""
    d0 = ImageDraw.Draw(base)
    w = tw(d0, text, font)
    x1 = right_x
    x0 = x1 - (w + pad_x * 2)
    box = (x0, y, x1, y + font.size + pad_y * 2)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=bg, outline=border, width=1)
    base.alpha_composite(layer)
    ImageDraw.Draw(base).text((x0 + pad_x, y + pad_y - 1), text, font=font, fill=fg)
    return box


# ---------------------------------------------------------------- card 1
def build_card_gift(path):
    base = gradient((252, 247, 238), (238, 236, 224))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-240, -320, 580, 420), fill=(232, 190, 160, 130))
    gd.ellipse((700, 720, 1360, 1360), fill=(198, 220, 206, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    base = Image.alpha_composite(base, glow)

    INK = (30, 34, 36)
    BODY = (66, 76, 74)
    MUTED = (122, 130, 126)
    RED = (166, 58, 48)
    GREEN = (34, 104, 86)
    SLATE = (78, 88, 142)
    AMBER = (166, 110, 36)
    BLUE = (52, 106, 146)

    chip(base, (48, 40), "2027 설날 2/7(일) · 연휴 2/6~2/9 · 신학기 3/2", F(20),
         (255, 255, 255), RED)

    d = ImageDraw.Draw(base)
    title = F(46, serif=True)
    b1 = ink_text(d, (48, 88), "설·겨울, 반품 적고", title, INK)
    b2 = ink_text(d, (48, b1 + 6), "회전 빠른 선물 4가지", title, INK)
    b3 = ink_text(d, (48, b2 + 12),
                  "고단가 가전은 쇼핑커넥트 · 생활·명절 선물·육아는 쿠팡파트너스·위탁",
                  F(21), BODY)
    ink_text(d, (48, b3 + 8),
             "2027 설 선물 사전예약 12/17~1/27 · 부산 초등 개학 1/25 · 입학 3/2",
             F(16), MUTED)

    rows = [
        # (num, name, meta, badge, badge_fg, badge_bg, channel, ch_fg, ch_bg, color, bullets)
        ("01", "공기청정기", "겨울 실내 공기 · 20~90만원대(모델별) · 고단가 가전",
         "반품 낮음", (255, 255, 255), GREEN, "쇼핑커넥트", (255, 255, 255), SLATE, BLUE,
         ["필터 규격·교체 주기·권장 면적 — 본체 크기와 소음 dB 확인",
          "고단가일수록 필터값이 유지비 — '미세먼지 예방' 표현 금지"]),
        ("02", "안마기 (목·어깨·발)", "설 효도 선물 · 10~40만원대 · 고단가 가전",
         "반품 중간", (255, 255, 255), AMBER, "쇼핑커넥트", (255, 255, 255), SLATE, SLATE,
         ["무게·사용 부위·전원 방식과 A/S 기간 — 교환 정책까지 확인",
          "효도 선물은 취향·체형 — '치료·의학적 효과' 표현 금지"]),
        ("03", "설 실속 선물세트 (견과·김·홍삼)", "설 명절 선물 · 1만~5만원대 · 소모품",
         "반품 최저", (255, 255, 255), GREEN, "쿠팡파트너스·위탁", (255, 255, 255), GREEN, RED,
         ["5만원 미만이 설 사전예약 매출 67% — 실속형이 본진",
          "유통기한·개별 포장·택배 마감 — 파손·지연이 반품 사유"]),
        ("04", "신학기 실내화·보온 물병", "3/2 입학 대비 · 5천~1.5만원대 · 육아·신학기",
         "반품 중간", (255, 255, 255), AMBER, "쿠팡파트너스·위탁", (255, 255, 255), GREEN, GREEN,
         ["실내화는 내치수 mm 표기와 색상 옵션 1~2개만 노출",
          "보온 물병은 보온 시간 '조건'(95℃·6시간 뒤 68℃) 확인"]),
    ]

    def section_bar(y, text, color):
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((48, y, 1032, y + 38), radius=12, fill=color + (255,))
        base.alpha_composite(layer)
        d0 = ImageDraw.Draw(base)
        ink_text(d0, (66, y + 8), text, F(18), (255, 255, 255))
        return d0

    def draw_row(y, h, r):
        num, name, meta, badge, bfg, bbg, channel, cfg, cbg, color, bullets = r
        box = (48, y, 1032, y + h)
        rounded_shadow(base, box, 22, (255, 255, 255, 238), shadow_alpha=40, offset=6)
        d0 = ImageDraw.Draw(base)
        d0.rounded_rectangle((box[0] + 1, y + 16, box[0] + 9, y + h - 16), radius=4, fill=color)

        d0.ellipse((box[0] + 22, y + 14, box[0] + 22 + 44, y + 14 + 44), fill=color)
        nf = F(20)
        d0.text((box[0] + 22 + 22 - tw(d0, num, nf) / 2, y + 14 + 8), num, font=nf,
                fill=(255, 255, 255))

        ink_text(d0, (box[0] + 82, y + 10), name, F(27), INK)
        ink_text(d0, (box[0] + 82, y + 45), meta, F(16), MUTED)

        # top-right badges
        bb = chip_right(base, 1032 - 20, y + 14, badge, F(14), bfg, bbg, pad_x=12, pad_y=5)
        cb = chip_right(base, bb[0] - 8, y + 14, channel, F(14), cfg, cbg, pad_x=12, pad_y=5)
        # name must not run into chips
        name_w = tw(d0, name, F(27))
        if box[0] + 82 + name_w > cb[0] - 12:
            WARN.append("card1 name overlaps chips: %s (%.0f vs %.0f)" %
                        (name, box[0] + 82 + name_w, cb[0] - 12))

        bx = box[0] + 82
        by = y + 72
        bf = F(17)
        maxw = 1032 - 20 - (bx + 14)
        for b in bullets:
            lines = wrap(d0, b, bf, maxw)
            if len(lines) > 1:
                WARN.append("card1 bullet wraps: %s -> %d %s" % (name, len(lines), lines))
            d0.ellipse((bx, by + 8, bx + 7, by + 15), fill=color)
            ink_text(d0, (bx + 16, by), lines[0], bf, BODY)
            by += 25

    section_bar(286, "고단가 가전·디지털  →  네이버 쇼핑커넥트  (직접 실적 5~28%)", SLATE)
    draw_row(330, 124, rows[0])
    draw_row(462, 124, rows[1])
    section_bar(596, "생활·명절 선물·육아  →  쿠팡파트너스·위탁판매  (회전율)", GREEN)
    draw_row(640, 124, rows[2])
    draw_row(772, 124, rows[3])

    # bottom band
    band_y = 908
    band = (48, band_y, 1032, band_y + 118)
    rounded_shadow(base, band, 22, (255, 255, 255, 232), shadow_alpha=42, offset=6)
    d = ImageDraw.Draw(base)
    ink_text(d, (72, band_y + 10), "어느 채널로 보낼까 — 1건 감각으로 고르기", F(18), RED)
    picks = [
        ("쇼핑커넥트", "고단가 1건 — 50만원 × 8% ≈ 4만원 (가정)"),
        ("쿠팡파트너스", "회전 — 3만원 × 3% = 900원, 편수로 승부 (가정)"),
        ("위탁판매", "세트 마진 — 16,900 − 10,000 − 수수료·예비 ≈ 5,780원 (12/18 R&D)"),
    ]
    yy = band_y + 36
    for a, b in picks:
        d.text((72, yy), a, font=F(16), fill=(110, 90, 80))
        d.text((72 + 108, yy), "→ " + b, font=F(16), fill=BODY)
        yy += 23

    foot = F(15)
    text_block(d, (48, band_y + 130), [
        "가격대·요율은 시점·상품별로 다릅니다 · 주류·위스키 온라인 판매·홍보 링크 없음(국세청 고시 2024-41)",
        "출처: 우주항공청 2027 월력요항(설 2/7) · 롯데마트 설 선물 사전예약(12/15) · 부산 초등 학사일정(2026학년도)",
    ], foot, (126, 132, 126), lh=22)

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


# ---------------------------------------------------------------- card 2
def build_card_channel(path):
    base = gradient((13, 24, 42), (24, 48, 70))
    arc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc)
    for i, r in enumerate((360, 320, 280)):
        ad.arc((W - 250 - r, -80 - r + 220, W - 250 + r, -80 + r + 220),
               20, 140, fill=(120, 175, 205, 34 - i * 8), width=3)
    arc = arc.filter(ImageFilter.GaussianBlur(1))
    base.alpha_composite(arc)

    ICE = (232, 241, 248)
    BODY = (196, 214, 228)
    MUTED = (146, 170, 192)
    TEAL = (112, 206, 188)
    WARM = (240, 178, 112)
    LILAC = (176, 180, 238)
    ROSE = (238, 156, 148)

    chip(base, (48, 40), "제휴 3채널 수익 구조 · 2027 설·신학기 트랙", F(20), ICE,
         (255, 255, 255, 26), border=(255, 255, 255, 80))

    d = ImageDraw.Draw(base)
    title = F(44, serif=True)
    b1 = ink_text(d, (48, 86), "설·신학기, 어디로 보낼까", title, ICE)
    b2 = ink_text(d, (48, b1 + 10),
                  "쇼핑커넥트(고단가) vs 쿠팡파트너스(회전율) vs 위탁판매(마진)",
                  F(20), BODY)
    ink_text(d, (48, b2 + 7),
             "2027 설 2/7 · 신학기 3/2 · 요율·정산은 콘솔에서 최종 확인", F(15), MUTED)

    # table geometry
    label_x0, label_x1 = 48, 154
    col_x = [(162, 448), (456, 742), (750, 1032)]
    cols = [
        ("쇼핑커넥트", "네이버 · 고단가", TEAL),
        ("쿠팡파트너스", "쿠팡 · 회전율", WARM),
        ("위탁판매", "스마트스토어 · 마진", LILAC),
    ]

    head_y = 226
    head_h = 62
    for i, (name, tag, color) in enumerate(cols):
        x0, x1 = col_x[i]
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((x0, head_y, x1, head_y + head_h), radius=16,
                             fill=color + (46,), outline=color + (150,), width=2)
        base.alpha_composite(layer)
        d = ImageDraw.Draw(base)
        ink_text(d, (x0 + 16, head_y + 8), name, F(22), color)
        ink_text(d, (x0 + 16, head_y + 36), tag, F(14), MUTED)

    rows = [
        ("맞는 상품", [
            "가전·디지털\n10만원 이상 고단가",
            "생활·육아·식품\n2~3만원대 회전",
            "책상·생활 소모품\n세트로 묶어 마진",
        ]),
        ("수익 구조", [
            "직접 실적 5~28%\n판매자 설정 · 간접 1.8%",
            "카테고리 최대 3%\n육아·패션 3% · 생활 2%\n가전·디지털 1%",
            "판매가 − 공급가·배송\n− 마켓 수수료\n− 반품 예비 3%",
        ]),
        ("실적 인정", [
            "유입 24시간 · 집계 7일\n해당 상품 기준",
            "링크 후 24시간 내\n모든 구매 인정",
            "내가 판매·발주\n재고 부담 없음",
        ]),
        ("정산", [
            "구매확정 후 정산\n정산기준금액 × 요율",
            "익익월 15일\n최소 1만원",
            "마켓 정산 주기\n스마트스토어 3.63% 가정",
        ]),
        ("1건 예시\n(가정)", [
            "50만원 × 8%\n≈ 40,000원",
            "3만원 × 3%\n= 900원",
            "16,900 − 10,000\n− 613 − 507 ≈ 5,780\n(34.2%, 12/18 R&D)",
        ]),
        ("주의점", [
            "요율 매월 변동\n콘솔에서 재확인",
            "반품·취소 시 차감\n본인 구매 제외",
            "반품 왕복 −5,000원\n하루 20건 상한",
        ]),
    ]

    top = 298
    row_h = 96
    gap = 6
    for ri, (label, cells) in enumerate(rows):
        y = top + ri * (row_h + gap)
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        # full-row translucent card
        ld.rounded_rectangle((label_x0, y, 1032, y + row_h), radius=18,
                             fill=(255, 255, 255, 16), outline=(255, 255, 255, 26), width=1)
        # label pill
        ld.rounded_rectangle((label_x0, y, label_x1, y + row_h), radius=18,
                             fill=(255, 255, 255, 28))
        base.alpha_composite(layer)
        d = ImageDraw.Draw(base)

        lf = F(16)
        ll = label.split("\n")
        ly = y + (row_h - (len(ll) * 22)) // 2 + 2
        for ln in ll:
            ink_text(d, (label_x0 + 14, ly), ln, lf, BODY)
            ly += 22

        cf = F(15)
        for ci, text in enumerate(cells):
            x0, x1 = col_x[ci]
            cy = y + 12
            for ln in text.split("\n"):
                if tw(d, ln, cf) > (x1 - x0 - 26):
                    WARN.append("card2 cell overflows col %d row %d: %s (%.0f > %.0f)" %
                                (ci, ri, ln, tw(d, ln, cf), x1 - x0 - 26))
                ink_text(d, (x0 + 13, cy), ln, cf, ICE)
                cy += 22
            if cy > y + row_h - 4:
                WARN.append("card2 cell height overflow col %d row %d: %d > %d" %
                            (ci, ri, cy, y + row_h))

    # footer band
    band_y = 916
    band = (48, band_y, 1032, band_y + 112)
    rounded_shadow(base, band, 22, (9, 20, 34, 215), shadow_alpha=55, offset=6)
    d = ImageDraw.Draw(base)
    ink_text(d, (72, band_y + 9), "읽는 법 — 같은 1건도 채널 따라 수익이 다릅니다", F(17), TEAL)
    notes = [
        "쇼핑커넥트 1건(4만원) ≈ 쿠팡파트너스 3만원 상품 44건 (가정 계산)",
        "위탁은 반품 1건에 왕복 5,000원 — 반품률 3% 예비비를 넣어야 마진이 남습니다",
        "요율·정산은 상품마다 다릅니다 — 발행 전 콘솔에서 실제 요율 확인",
    ]
    yy = band_y + 33
    for n in notes:
        ink_text(d, (72, yy), "· " + n, F(15), BODY)
        yy += 22

    foot = F(14)
    text_block(d, (48, band_y + 122), [
        "주류·위스키 온라인 판매·홍보 링크 없음(국세청 고시 2024-41) · 대가 표시 필수 · 수익 보장 아님",
        "출처: 네이버 브랜드커넥트 고객센터 · 쿠팡파트너스 FAQ/운영정책 · 도매꾹 위탁 R&D(2026-12-18)",
    ], foot, (124, 146, 166), lh=20)

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


if __name__ == "__main__":
    build_card_gift(os.path.join(OUT, "commerce-january-gift-card.png"))
    build_card_channel(os.path.join(OUT, "commerce-channel-split-card.png"))
    print("WARN:", WARN if WARN else "none")
