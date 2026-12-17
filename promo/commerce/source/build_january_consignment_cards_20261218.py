# -*- coding: utf-8 -*-
"""1월 위탁판매(새학기·외풍) 비교 카드 2장 생성 (1080x1080).
이미지 생성 크레딧 없이 PIL 조판. 한글은 Noto Sans/Serif CJK KR.
검수 포인트: 각 불릿이 1줄에 들어가는지(wrap), 행 높이를 넘지 않는지 콘솔 경고.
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


# ---------------------------------------------------------------- card 1
def build_card_newterm(path):
    base = gradient((250, 247, 240), (236, 238, 229))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-220, -320, 560, 420), fill=(226, 214, 190, 140))
    gd.ellipse((700, 700, 1340, 1340), fill=(206, 222, 214, 130))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    base = Image.alpha_composite(base, glow)

    INK = (30, 38, 36)
    BODY = (66, 78, 74)
    MUTED = (124, 134, 128)
    GREEN = (34, 104, 86)
    CLAY = (176, 100, 62)
    SLATE = (86, 90, 138)

    chip(base, (48, 42), "1월 · 새학기·겨울방학 · 책상 트랙", F(21), (255, 255, 255), GREEN)

    d = ImageDraw.Draw(base)
    title = F(50, serif=True)
    b1 = ink_text(d, (48, 98), "겨울방학 책상,", title, INK)
    b2 = ink_text(d, (48, b1 + 6), "1월 25일 전에 3개만", title, INK)
    b3 = ink_text(d, (48, b2 + 14),
                  "독서대 · 문구 정리함 · 집중 타이머 — 값보다 먼저 볼 것.", F(22), BODY)
    ink_text(d, (48, b3 + 11),
             "부산 초등 겨울방학 1/24까지 · 개학 1/25 · 입학 3/2", F(17), MUTED)

    items = [
        ("01", "각도·높이조절 독서대", "사기 전 볼 것: 책과 눈 사이 거리", CLAY,
         ["각도만 vs 높이+각도 — 초3 넘어가면 높이가 필요합니다",
          "접었을 때 두께·펼친 높이·최대 하중을 숫자로 확인",
          "A4 교과서가 걸치는 패널 폭인지 — 미끄럼 패드도 확인"]),
        ("02", "책상 서랍형 정리함", "사기 전 볼 것: 책상 아래 간섭", GREEN,
         ["외부 치수 가로·세로·높이 3개를 먼저 재기",
          "서랍이 완전히 빠지지 않는 구조인지 확인",
          "캐릭터·로고 없는 무지 — 색상은 1~2개만 노출"]),
        ("03", "집중(뽀모도로) 타이머", "사기 전 볼 것: 배터리 포함 여부", SLATE,
         ["배터리 미포함이 1순위 클레임 — 표기 확인",
          "알람 소리 크기와 무음 모드가 있는지",
          "다이얼 조작감 — 뻑뻑하다는 후기가 있으면 교체"]),
    ]

    top = 296
    ch = 180
    for i, (num, name, pre, color, bullets) in enumerate(items):
        cy = top + i * (ch + 8)
        box = (48, cy, 1032, cy + ch)
        rounded_shadow(base, box, 24, (255, 255, 255, 236), shadow_alpha=42, offset=6)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((box[0] + 1, box[1] + 20, box[0] + 9, box[3] - 20), radius=4, fill=color)

        d.ellipse((box[0] + 24, cy + 16, box[0] + 24 + 48, cy + 16 + 48), fill=color)
        nf = F(21)
        d.text((box[0] + 24 + 24 - tw(d, num, nf) / 2, cy + 16 + 10), num, font=nf,
               fill=(255, 255, 255))

        ink_text(d, (box[0] + 90, cy + 14), name, F(30), INK)
        ink_text(d, (box[0] + 90, cy + 52), pre, F(18), MUTED)

        bx = box[0] + 90
        by = cy + 84
        bf = F(19)
        for b in bullets:
            lines = wrap(d, b, bf, W - 48 - bx - 44)
            if len(lines) > 1:
                WARN.append("card1 bullet wraps: %s -> %d %s" % (name, len(lines), lines))
            d.ellipse((bx, by + 8, bx + 7, by + 15), fill=color)
            ink_text(d, (bx + 18, by), lines[0], bf, BODY)
            by += 30

    # bottom band
    band_y = 864
    band = (48, band_y, 1032, band_y + 140)
    rounded_shadow(base, band, 22, (255, 255, 255, 228), shadow_alpha=45, offset=6)
    d = ImageDraw.Draw(base)
    ink_text(d, (72, band_y + 11), "1월 판매 달력 — 사는 날이 마진을 가릅니다", F(20), GREEN)
    picks = [
        ("1/11~1/20", "개학 대비 정점 — 독서대·정리함"),
        ("1/25 개학", "숙제 루틴 각도로 2차 — 타이머"),
        ("2월 초", "예비초등 각도로 3차 — 입학 3/2"),
    ]
    yy = band_y + 32
    for a, b in picks:
        d.text((72, yy), a, font=F(19), fill=(96, 106, 100))
        d.text((72 + 116, yy), "→ " + b, font=F(19), fill=BODY)
        yy += 23

    foot = F(17)
    text_block(d, (48, band_y + 152), [
        "가격·모델은 본문 [상품 링크] · KC·인증 표시는 상세페이지에서 확인",
        "겨울방학·개학일은 부산 초등 학사일정(2026학년도) 기준 · 단위 학교에 따라 다를 수 있습니다",
    ], foot, (128, 136, 130), lh=24)

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


# ---------------------------------------------------------------- card 2
def build_card_winterhome(path):
    base = gradient((13, 24, 42), (24, 48, 70))
    arc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc)
    for i, r in enumerate((360, 320, 280)):
        ad.arc((W - 250 - r, -80 - r + 220, W - 250 + r, -80 + r + 220),
               20, 140, fill=(120, 175, 205, 34 - i * 8), width=3)
    arc = arc.filter(ImageFilter.GaussianBlur(1))
    base.alpha_composite(arc)

    ICE = (232, 241, 248)
    MUTED = (152, 176, 198)
    ACCENT = (112, 206, 188)
    WARM = (240, 178, 112)

    chip(base, (48, 42), "1월 · 외풍차단·생활관리 · 리빙 트랙", F(21), ICE,
         (255, 255, 255, 26), border=(255, 255, 255, 80))

    d = ImageDraw.Draw(base)
    title = F(50, serif=True)
    b1 = ink_text(d, (48, 98), "1월 방한용품,", title, ICE)
    b2 = ink_text(d, (48, b1 + 6), "한파 예보 보고 사는 3가지", title, ICE)
    b3 = ink_text(d, (48, b2 + 14),
                  "문풍지 · 차량 성에·김서림 · 계획 보드 — 사기 전 체크.", F(22), (198, 214, 228))
    ink_text(d, (48, b3 + 11), "1월 기온: 평년보다 높을 확률 40% · 낮을 확률 20%", F(17), MUTED)

    items = [
        ("01", "창문·문틀 틈새막이", "사기 전 볼 것: 부위와 폭", (96, 168, 206),
         ["창틀용·문틀용 폭이 다릅니다 — 문틀에 두꺼운 건 문이 안 닫힘",
          "시공 온도 5℃ 이하 접착력 저하 — 붙인 뒤 24시간 압착",
          "효과는 '추산' — 에너지공단 월 5,227원(조건부)"]),
        ("02", "차량 성에·김서림 키트", "사기 전 알 것: 수요는 2~3일", (208, 124, 96),
         ["정찰가 3,600~5,600원 — 가격으로만 승부하는 상품",
          "액체 누유·분사 불량 반품 — 겨울 배송 동결 주의",
          "성에 커버(비액체)가 반품은 더 적습니다"]),
        ("03", "주간·월간 계획 보드", "사기 전 볼 것: 붙일 면", (146, 178, 148),
         ["스테인리스 일부는 자석이 안 붙습니다 — 면 재질 확인",
          "보드마카·지우개 포함 여부와 자석 세기",
          "A4 여백에 들어가는 크기인지 — 방학 생활계획표용"]),
    ]

    top = 296
    ch = 180
    for i, (num, name, pre, color, bullets) in enumerate(items):
        cy = top + i * (ch + 8)
        box = (48, cy, 1032, cy + ch)
        rounded_shadow(base, box, 24, (255, 255, 255, 18), shadow_alpha=48, offset=6,
                       outline=(255, 255, 255, 24))
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((box[0] + 1, box[1] + 20, box[0] + 9, box[3] - 20), radius=4, fill=color)

        d.ellipse((box[0] + 24, cy + 16, box[0] + 24 + 48, cy + 16 + 48), fill=color)
        nf = F(21)
        d.text((box[0] + 24 + 24 - tw(d, num, nf) / 2, cy + 16 + 10), num, font=nf,
               fill=(12, 22, 36))

        ink_text(d, (box[0] + 90, cy + 14), name, F(30), ICE)
        ink_text(d, (box[0] + 90, cy + 52), pre, F(18), (158, 182, 202))

        bx = box[0] + 90
        by = cy + 84
        bf = F(19)
        for b in bullets:
            lines = wrap(d, b, bf, W - 48 - bx - 44)
            if len(lines) > 1:
                WARN.append("card2 bullet wraps: %s -> %d %s" % (name, len(lines), lines))
            d.ellipse((bx, by + 8, bx + 7, by + 15), fill=color)
            ink_text(d, (bx + 18, by), lines[0], bf, (206, 220, 232))
            by += 30

    band_y = 864
    band = (48, band_y, 1032, band_y + 140)
    rounded_shadow(base, band, 22, (9, 20, 34, 210), shadow_alpha=55, offset=6)
    d = ImageDraw.Draw(base)
    ink_text(d, (72, band_y + 11), "1월 운영 — 한파는 짧게 옵니다", F(20), WARM)
    picks = [
        ("한파 D-1", "노출 ON·가격 유지"),
        ("풀리는 날", "노출 OFF — 반품·문의만 남습니다"),
        ("비 온 다음 날", "성에·김서림 아침 수요"),
    ]
    yy = band_y + 32
    for a, b in picks:
        d.text((72, yy), a, font=F(19), fill=(196, 212, 226))
        d.text((72 + 126, yy), "→ " + b, font=F(19), fill=ACCENT)
        yy += 23

    foot = F(17)
    text_block(d, (48, band_y + 152), [
        "자료: 기상청 3개월 전망(2026-11-23)·1개월 전망(2026-12-10) · 이마트 2026년 1월 방한 보수용품 +64.2%(1/1~22), 한파 주 +108%",
        "가격·모델은 본문 [상품 링크] · 절감 수치는 조건부 추산이며 보장이 아닙니다",
    ], foot, (124, 146, 166), lh=24)

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


if __name__ == "__main__":
    build_card_newterm(os.path.join(OUT, "january_consignment_card_1_newterm.png"))
    build_card_winterhome(os.path.join(OUT, "january_consignment_card_2_winterhome.png"))
    print("WARN:", WARN if WARN else "none")
