#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 홍보물 공통 조판 도구 (2026-12-18 확정 기준).

팔레트: 크림 #FAF7F2 · 세이지그린 #4D7C6F · 살구 #E8997A · 딥차콜 #24322E
폰트: Noto Sans/Serif CJK KR 직접 조판 (한글 깨짐 0)
금지: 공개 홍보물에 구체 금액 숫자, 사유서 대리 작성, 서명 대리·전월 서명 옮겨 찍기 표현
"""
import os

from PIL import Image, ImageDraw, ImageFont

F_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
F_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

CREAM = (250, 247, 242)
CREAM2 = (246, 241, 232)
SAGE = (77, 124, 111)
SAGE_D = (58, 96, 86)
SAGE_T = (231, 239, 234)
APRI = (232, 153, 122)
APRI_D = (198, 114, 82)
APRI_T = (251, 233, 224)
CHAR = (36, 50, 46)
SOFT = (78, 94, 87)
MUTED = (128, 141, 134)
LINE = (227, 222, 211)
WHITE = (255, 255, 255)

_fc = {}


def font(path, size):
    key = (path, int(size))
    if key not in _fc:
        _fc[key] = ImageFont.truetype(path, int(size))
    return _fc[key]


def sans(size):
    return font(F_SANS, size)


def serif(size):
    return font(F_SERIF, size)


def tlen(d, s, f, tracking=0):
    if tracking:
        return sum(d.textlength(c, font=f) for c in s) + tracking * (len(s) - 1)
    return d.textlength(s, font=f)


def txt(d, xy, s, f, fill=CHAR, anchor="la", tracking=0, bold=0):
    """한 줄. tracking=글자 사이 px, bold=외곽선 두께."""
    x, y = xy
    if tracking == 0:
        d.text((x, y), s, font=f, fill=fill, anchor=anchor,
               stroke_width=bold, stroke_fill=fill)
        return tlen(d, s, f)
    total = tlen(d, s, f, tracking)
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor="l" + anchor[1],
               stroke_width=bold, stroke_fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return total


def wrap(d, s, f, max_w, tracking=0):
    out = []
    for para_txt in s.split("\n"):
        words = para_txt.split(" ")
        cur = ""
        for w in words:
            cand = (cur + " " + w).strip()
            if tlen(d, cand, f, tracking) <= max_w or not cur:
                if not cur and tlen(d, w, f, tracking) > max_w:
                    piece = ""
                    for ch in w:
                        if tlen(d, piece + ch, f, tracking) <= max_w:
                            piece += ch
                        else:
                            out.append(piece)
                            piece = ch
                    cur = piece
                else:
                    cur = cand
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def para(d, xy, s, f, max_w, lh, fill=CHAR, tracking=0, bold=0, anchor="la"):
    x, y = xy
    lines = wrap(d, s, f, max_w, tracking)
    for ln in lines:
        txt(d, (x, y), ln, f, fill, anchor=anchor, tracking=tracking, bold=bold)
        y += lh
    return y, len(lines)


def heart(d, x, y, w, fill=SAGE):
    """작은 새싹 하트 엠블럼."""
    r = w / 2.0
    d.ellipse([x, y, x + r * 1.06, y + r * 1.06], fill=fill)
    d.ellipse([x + r * 0.94, y, x + r * 2, y + r * 1.06], fill=fill)
    d.polygon([(x + r * 0.02, y + r * 0.62), (x + r * 1.98, y + r * 0.62),
               (x + r, y + r * 2.0)], fill=fill)


def check(d, cx, cy, r=13, color=SAGE, w=3):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)
    d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.08, cy + r * 0.40),
            (cx + r * 0.50, cy - r * 0.40)], fill=color, width=w, joint="curve")


def arrow(d, x1, x2, y, color=SAGE, w=4):
    d.line([(x1, y), (x2 - 14, y)], fill=color, width=w)
    d.polygon([(x2, y), (x2 - 18, y - 11), (x2 - 18, y + 11)], fill=color)


def bg(w, h, blobs=()):
    img = Image.new("RGB", (w, h), CREAM)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry, col, alpha) in blobs:
        dl.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (alpha,))
    return Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")


def card_rect(d, box, r=26, fill=WHITE, outline=LINE, w=2, shadow=(238, 234, 226), off=4):
    d.rounded_rectangle([box[0] + off, box[1] + off + 2, box[2] + off, box[3] + off + 2],
                        r, fill=shadow)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)


def brand_row(d, w, label=None, left=88, y=86):
    heart(d, left, y, 30)
    wb = txt(d, (left + 52, y - 4), "보이스바우처", serif(35), CHAR, bold=1)
    txt(d, (left + 52 + wb + 16, y + 14), "VOICEVOUCHER", sans(17), MUTED, tracking=4)
    if label:
        txt(d, (w - left, y + 14), label, sans(21), MUTED, anchor="ra")


def footer(d, w, left_text, right="보이스바우처", y=972, left=88):
    d.rectangle([left, y - 26, w - left, y - 24], fill=LINE)
    txt(d, (left, y), left_text, sans(20), MUTED)
    txt(d, (w - left, y), right, sans(20), SAGE, anchor="ra")


def pill(d, xy, s, f, fg=SAGE_D, bgc=SAGE_T, pad=(18, 10), r=999, outline=None):
    x, y = xy
    tw = tlen(d, s, f)
    th = f.size
    box = [x, y, x + tw + pad[0] * 2, y + th + pad[1] * 2]
    d.rounded_rectangle(box, r, fill=bgc, outline=outline or bgc, width=2)
    txt(d, (x + pad[0], y + pad[1] - 2), s, f, fg)
    return box[2] - box[0]


def save(img, path):
    img.save(path, "PNG", optimize=True)
    print("saved", path, img.size, os.path.getsize(path) // 1024, "KB")
