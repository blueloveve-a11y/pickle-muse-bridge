# -*- coding: utf-8 -*-
"""연말·새해 쇼핑커넥트/쿠팡파트너스 비교 카드 2장 생성 (1080x1080).
이미지 생성 API 크레딧이 없어 배경까지 PIL로 조판. 한글은 Noto Sans CJK KR 사용.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/usr/share/fonts/pickle-hwp"
SANS = os.path.join(FONT_DIR, "NotoSansCJKkr-Regular.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerifCJKkr-Regular.ttf")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = H = 1080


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


def text_block(draw, xy, lines, font, fill, lh=None, x=None):
    x0, y0 = xy
    lh = lh or int(font.size * 1.38)
    for i, ln in enumerate(lines):
        draw.text((x if x is not None else x0, y0 + i * lh), ln, font=font, fill=fill)
    return y0 + len(lines) * lh


def rounded_shadow(base, box, radius, fill, shadow_alpha=70, offset=8, outline=None, width=1):
    """반투명 rounded rect를 제대로 알파 합성해서 그린다."""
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


def gradient(top, bottom, diagonal=False):
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    if diagonal:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse((-260, -300, 620, 520), fill=(90, 150, 190, 46))
        gd.ellipse((720, 760, 1320, 1360), fill=(20, 70, 90, 40))
        glow = glow.filter(ImageFilter.GaussianBlur(90))
        img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    return img.convert("RGBA")


def grain(img, amount=6):
    import random
    random.seed(7)
    px = img.load()
    for _ in range(28000):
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


def chip(base, xy, text, font, fg, bg, pad_x=20, pad_y=10, radius=None, border=None):
    d0 = ImageDraw.Draw(base)
    x, y = xy
    w = tw(d0, text, font)
    box = (x, y, x + w + pad_x * 2, y + font.size + pad_y * 2)
    r = radius if radius is not None else (box[3] - box[1]) // 2
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=r, fill=bg, outline=border, width=1)
    base.alpha_composite(layer)
    ImageDraw.Draw(base).text((x + pad_x, y + pad_y - 2), text, font=font, fill=fg)
    return box


# ---------------------------------------------------------------- card 1
def build_card_appliances(path):
    base = gradient((14, 26, 45), (26, 54, 82), diagonal=True)
    d = ImageDraw.Draw(base)

    # decorative mist arcs
    arc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc)
    for i, r in enumerate((330, 300, 270)):
        ad.arc((W - 320 - r, H - 300 - r, W - 320 + r, H - 300 + r),
               200, 300, fill=(120, 175, 210, 40 - i * 8), width=3)
    arc = arc.filter(ImageFilter.GaussianBlur(1))
    base.alpha_composite(arc)

    ICE = (232, 241, 248)
    MUTED = (154, 178, 199)
    ACCENT = (110, 205, 190)
    WARM = (240, 176, 110)

    chip(base, (48, 52), "겨울 가전 · 쇼핑커넥트 트랙", F(21), ICE, (255, 255, 255, 30),
         border=(255, 255, 255, 85))
    d = ImageDraw.Draw(base)

    title = F(58, serif=True)
    ink_text(d, (48, 112), "가습기 4방식,", title, ICE)
    b1 = ink_text(d, (48, 178), "뭘 보고 고를까", title, ICE)

    sub = F(24)
    b2 = ink_text(d, (48, b1 + 26), "같은 방, 같은 습도라도 방식마다 전기·필터 비용이 다릅니다.", sub,
                  (198, 214, 228))
    ink_text(d, (48, b2 + 10), "한국소비자원 13종 시험값 기준", F(18), MUTED)

    rows = [
        ("초음파식", "가장 조용하고 유지비 최저", (90, 160, 200),
         ["가습량 198~267mL/h", "소음 37~43dB", "연 유지비 4,640~6,420원"],
         "매일 물 갈고 물통·진동자 씻기 · 하얀 가루 주의"),
        ("가열식", "위생적이지만 전기요금이 가장 크다", (208, 120, 96),
         ["가습량 338~499mL/h", "소음 39~43dB (끓을 때 52~55dB)", "연 유지비 72,750~91,070원"],
         "증기 99℃ — 손 닿는 자리 피하기, 세척 주 1~2회"),
        ("복합식", "가습량 넉넉, 구조는 제품마다 다르다", (146, 130, 196),
         ["가습량 182~606mL/h", "소음 38~44dB", "연 유지비 15,780~189,290원"],
         "가열이 실제로 도는지 · 공청 겸용은 면적 따로"),
        ("기화식", "뜨거운 김·하얀 가루 없음", (104, 172, 142),
         ["가습량 234~433mL/h", "소음 46~62dB (팬 소리)", "연 유지비 5,330~108,330원"],
         "필터값·교체 주기 먼저, 팬 소리까지 확인"),
    ]

    cw, ch = 486, 232
    for i, (name, tag, color, stats, check) in enumerate(rows):
        cx = 48 + (i % 2) * (cw + 12)
        cy = 344 + (i // 2) * (ch + 14)
        box = (cx, cy, cx + cw, cy + ch)
        rounded_shadow(base, box, 22, (255, 255, 255, 20), shadow_alpha=45, offset=6,
                       outline=(255, 255, 255, 26))
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((box[0] + 1, box[1] + 22, box[0] + 7, box[3] - 22), radius=3, fill=color)

        ink_text(d, (cx + 26, cy + 18), name, F(32), ICE)
        ink_text(d, (cx + 26, cy + 58), tag, F(19), (170, 194, 214))
        d.line([(cx + 26, cy + 92), (cx + cw - 26, cy + 92)], fill=(255, 255, 255, 40), width=1)

        sy = cy + 104
        for s in stats:
            d.text((cx + 26, sy), s, font=F(21), fill=(206, 220, 232))
            sy += 28

        cy_check = cy + 194
        lines = wrap(d, check, F(18), cw - 52)
        if len(lines) > 2:
            print("WARN card1 check overflow:", name, len(lines))
        for ln in lines[:2]:
            ink_text(d, (cx + 26, cy_check), ln, F(18), ACCENT)
            cy_check += 23

    # bottom band
    band = (48, 836, 1032, 978)
    rounded_shadow(base, band, 22, (9, 20, 34, 205), shadow_alpha=55, offset=6)
    d = ImageDraw.Draw(base)
    d.text((76, 846), "우리 집 기준 3줄", font=F(23), fill=WARM)
    picks = [
        ("침실에서 밤새", "초음파식", "조용하고 유지비 최저, 매일 세척이 조건"),
        ("아이·반려동물", "기화식", "뜨거운 김 없음, 필터값을 먼저 계산"),
        ("거실 넓게", "가열식·복합식", "가습량 크지만 99℃ 증기 — 자리부터 정하기"),
    ]
    yy = 886
    for a, b, c in picks:
        d.text((76, yy), a, font=F(22), fill=(196, 212, 226))
        x = 76 + tw(d, a, F(22)) + 18
        d.text((x, yy), "→ " + b, font=F(22), fill=ACCENT)
        x += tw(d, "→ " + b, F(22)) + 16
        d.text((x, yy), "· " + c, font=F(21), fill=(160, 184, 204))
        yy += 29

    foot = F(17)
    text_block(d, (48, 990), [
        "자료: 한국소비자원 가습기 13종 시험(2025) 보도값 · 시험 환경과 집 구조에 따라 체감은 달라집니다.",
        "모델·가격은 본문 [제휴 링크]에서 확인 · 제휴 활동 시 수수료 고지 문구를 캡션에 넣습니다.",
    ], foot, (128, 150, 170))

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


# ---------------------------------------------------------------- card 2
def build_card_kids(path):
    base = gradient((250, 246, 238), (238, 240, 232))
    d = ImageDraw.Draw(base)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-200, 640, 520, 1300), fill=(214, 226, 210, 120))
    gd.ellipse((700, -260, 1300, 340), fill=(238, 220, 198, 130))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    base = Image.alpha_composite(base, glow)
    d = ImageDraw.Draw(base)

    INK = (32, 44, 40)
    BODY = (68, 82, 78)
    MUTED = (126, 138, 132)
    GREEN = (40, 110, 92)
    CLAY = (184, 106, 66)

    chip(base, (48, 52), "겨울방학·새학기 · 쿠팡파트너스 트랙", F(21), (255, 255, 255),
         GREEN)
    d = ImageDraw.Draw(base)

    title = F(58, serif=True)
    b1 = ink_text(d, (48, 112), "겨울방학 육아용품,", title, INK)
    b2 = ink_text(d, (48, b1 + 6), "고를 때 체크 3", title, INK)
    b3 = ink_text(d, (48, b2 + 20), "보온 도시락 · 스텐 식판 · 층간소음 매트 — 값보다 먼저 볼 것.",
                  F(24), BODY)

    items = [
        ("01", "보온 도시락", "사기 전 정할 것: 밥만? 국까지?", CLAY,
         ["보온 표기는 조건부 — 95~96℃ 물을 채워 6시간 뒤 68℃ 이상(제조사 조건)",
          "예열하고 가득 담기 — 빈 공간이 클수록 빨리 식습니다",
          "전자레인지 가능 부위 확인 — 스텐 본체는 금지, 내부 용기만인 경우 많음"]),
        ("02", "스텐 식판", "사기 전 정할 것: 아이가 직접 들고 다니나?", GREEN,
         ["304 vs 316 — 316은 염분·산에 강해 김치·국물 반찬에 유리",
          "전자레인지 절대 금지 — 스파크 위험, 식세기 여부는 표기 확인",
          "무게·흡착·칸 깊이 — 어린이집 지정 규격이 있으면 그것부터"]),
        ("03", "층간소음 매트", "사기 전 알 것: 뛰는 소리는 다 못 막습니다", (96, 96, 140),
         ["두께 — 20~25mm는 생활용, 30~40mm는 뛰는 아이 (경량 16~17dB / 중량 1~5dB)",
          "밀도·복원력 — 눌렀다 놓았을 때 되돌아오는지, 두께만 보면 실패",
          "KC 인증·프탈레이트 시험성적서 — 개봉 후 2~3일 환기, 온돌 습기 주의"]),
    ]

    top = b3 + 26
    ch = 214
    for i, (num, name, pre, color, bullets) in enumerate(items):
        cy = top + i * (ch + 12)
        box = (48, cy, 1032, cy + ch)
        rounded_shadow(base, box, 24, (255, 255, 255, 235), shadow_alpha=45, offset=8)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((box[0] + 1, box[1] + 22, box[0] + 9, box[3] - 22), radius=4, fill=color)

        # number
        d.ellipse((box[0] + 28, cy + 24, box[0] + 28 + 58, cy + 24 + 58), fill=color)
        nf = F(24)
        d.text((box[0] + 28 + 29 - tw(d, num, nf) / 2, cy + 24 + 14), num, font=nf,
               fill=(255, 255, 255))

        ink_text(d, (box[0] + 104, cy + 22), name, F(33), INK)
        ink_text(d, (box[0] + 104, cy + 64), pre, F(20), MUTED)

        bx = box[0] + 104
        by = cy + 98
        bf = F(21)
        for b in bullets:
            lines = wrap(d, b, bf, W - 48 - bx - 44)
            if len(lines) > 1:
                print("WARN card2 bullet wraps:", name, "->", len(lines), lines[0])
            d.ellipse((bx, by + 9, bx + 7, by + 16), fill=color)
            ink_text(d, (bx + 18, by), lines[0], bf, BODY)
            by += 32

    # footer note
    ny = top + 3 * ch + 2 * 12 + 16
    note_box = (48, ny, 1032, ny + 46)
    d.rounded_rectangle(note_box, radius=14, fill=(255, 255, 255, 210))
    d.text((68, ny + 13), "가격·모델은 본문 [제휴 링크] · KC·식품용 기구 표시는 상세페이지에서 확인",
           font=F(18), fill=(108, 120, 114))
    d.text((1002 - tw(d, "12.16 기준 정리", F(17)), ny + 14), "12.16 기준 정리", font=F(17), fill=MUTED)

    grain(base).convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


if __name__ == "__main__":
    build_card_appliances(os.path.join(OUT, "affiliate_compare_card_1_appliances.png"))
    build_card_kids(os.path.join(OUT, "affiliate_compare_card_2_kids_home.png"))
