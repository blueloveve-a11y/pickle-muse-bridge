#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 30초 숏폼 (1080×1920) — 2026-12-18 확정 기준.

단계
  python3 build_vv_shorts.py tts       # 줄별 한국어 TTS 생성 (speech)
  python3 build_vv_shorts.py audio     # 무음 정리·타임라인 계산·BGM 믹스 → -14 LUFS
  python3 build_vv_shorts.py video     # 프레임 렌더 → mp4 (+ -mobile.mp4)
  python3 build_vv_shorts.py all       # 위 셋 차례대로

금지: 구체 금액 숫자, 사유서 대리 작성, 서명 대리·전월 서명 옮겨 찍기 표현.
"""
import json
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, CREAM, CREAM2, LINE, MUTED,  # noqa: E402
                       SAGE, SAGE_D, SAGE_T, SOFT, WHITE, heart, para, sans, serif,
                       tlen, txt)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(BASE)
WORK = "/workspace/tmp/vv-video"
TTS = os.path.join(WORK, "tts")
SR = 48000
FPS = 25
W, H = 1080, 1920
CAT_W, CAT_H = W - 140, 300
CAP_Y = 1560

VOICE = "ko-kr-assistant-5"

# ------------------------------------------------------------------ 대본
SCRIPT = [
    {"id": "s1", "spoken": "월말 바우처 서류, 아직 밤 새우십니까?",
     "cap": ["월말 바우처 서류", "아직 밤 새우십니까?"]},
    {"id": "s2", "spoken": "11월, 두 센터 서류가 734장이었습니다.",
     "cap": ["734장을", "손으로 옮겨 적었습니다"]},
    {"id": "s3", "spoken": "옮겨 적고, 사유서 찾고, 서명란 맞추러 또 인쇄하고.",
     "cap": ["일정표 · 사유서 · 서명란", "매달 같은 일, 매달 밤샘"]},
    {"id": "s4", "spoken": "그래서 현직 원장이 직접 만들었습니다.",
     "cap": ["현직 원장이 직접 만들었습니다"]},
    {"id": "s5", "spoken": "결제 엑셀 하나면, 일지와 일정표가 한글 원본 그대로 나옵니다.",
     "cap": ["결제 엑셀 하나 →", "선생님 37명 서류 10분"]},
    {"id": "s6", "spoken": "선생님은 수업을 말로 하면 됩니다.",
     "cap": ["선생님은 말로 일지"]},
    {"id": "s7", "spoken": "사유서는 대상과 빈 양식까지. 사유·일시는 센터가 직접.",
     "cap": ["사유서는 대상 · 빈 양식까지", "사유·일시는 센터가 직접"]},
    {"id": "s8", "spoken": "사인은 네 분이 각자 핸드폰과 웹에서.",
     "cap": ["핸드폰 · 웹에서 각자 직접 사인"]},
    {"id": "s9", "spoken": "구독료 없이 한 번 도입. 화면에서 눌러보세요.",
     "cap": ["일시불 도입 · 구독료 없음", "비용은 직접 상담 후 안내"]},
    {"id": "s10", "spoken": "", "cap": ["무료체험 · 결제 엑셀 1건", "3일 내 한 달치 완성본"]},
]


# ------------------------------------------------------------------ 유틸
def clamp01(x):
    return max(0.0, min(1.0, x))


def ease(t):
    t = clamp01(t)
    return 1 - (1 - t) ** 3


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def dur_of(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(r.stdout.strip())


# ------------------------------------------------------------------ 1. TTS
def stage_tts():
    os.makedirs(TTS, exist_ok=True)
    for ln in SCRIPT:
        if not ln["spoken"]:
            continue
        out = os.path.join(TTS, ln["id"] + ".mp3")
        if os.path.exists(out) and os.path.getsize(out) > 2000:
            print("skip", ln["id"])
            continue
        r = run(["speech", ln["spoken"], "--voice", VOICE, "--out", out], cwd="/workspace")
        print(ln["id"], r.returncode, (r.stdout or r.stderr).strip()[-200:])
        if r.returncode != 0:
            raise SystemExit("tts failed: " + ln["id"])


# ------------------------------------------------------------------ 2. 오디오·타임라인
SIL = ("highpass=f=90,lowpass=f=14000,"
       "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,"
       "silenceremove=stop_periods=-1:stop_duration=0.06:stop_threshold=-42dB,"
       "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse")


def prep_wav(src, dst, tempo=1.0):
    af = SIL + (f",atempo={tempo:.4f}" if abs(tempo - 1.0) > 1e-3 else "")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
             "-af", af, "-ar", str(SR), "-ac", "1", dst])
    if r.returncode:
        raise SystemExit(r.stderr[-400:])
    return dur_of(dst)


def stage_audio():
    os.makedirs(WORK, exist_ok=True)
    lead, gap, tail, target = 0.30, 0.30, 2.50, 28.8
    vo_lines = [ln for ln in SCRIPT if ln["spoken"]]

    # pass A — 무음만 제거해 길이 측정
    base = {}
    for ln in vo_lines:
        base[ln["id"]] = prep_wav(os.path.join(TTS, ln["id"] + ".mp3"),
                                  os.path.join(TTS, ln["id"] + "_a.wav"))
    budget = target - lead - gap * (len(vo_lines) - 1) - tail
    tempo = min(1.24, max(1.0, sum(base.values()) / max(0.1, budget)))

    segs, t = [], lead
    for ln in SCRIPT:
        if ln["spoken"]:
            wav = os.path.join(TTS, ln["id"] + "_p.wav")
            d = prep_wav(os.path.join(TTS, ln["id"] + ".mp3"), wav, tempo)
            segs.append({**ln, "audio": wav, "start": round(t, 3), "dur": round(d, 3)})
            t += d + gap
        else:
            segs.append({**ln, "audio": None, "start": round(t, 3), "dur": tail})
            t += tail
    total = round(t + 0.30, 3)
    tl = {"voice": VOICE, "fps": FPS, "duration": total, "tempo": round(tempo, 3),
          "segments": [{k: s[k] for k in ("id", "cap", "start", "dur")} for s in segs]}

    # ---- VO 배치
    n = int(SR * total)
    vo = np.zeros(n, dtype=np.float64)
    for s in segs:
        if not s["audio"]:
            continue
        with wave.open(s["audio"]) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
        i = int(s["start"] * SR)
        j = min(n, i + len(x))
        vo[i:j] += x[: j - i]

    # ---- BGM: 따뜻한 패드 (Am7 - Fmaj7 - Cmaj7 - G), 아주 낮게
    pad = np.zeros(n, dtype=np.float64)
    chords = [(220.0, 261.6, 329.6, 392.0), (174.6, 261.6, 349.2, 440.0),
              (261.6, 329.6, 392.0, 523.3), (196.0, 246.9, 392.0, 493.9)]
    seg_len = 4.0
    i, k = 0, 0
    tt = np.arange(int(SR * seg_len)) / SR
    env = np.minimum(1.0, tt / 1.2) * np.minimum(1.0, (seg_len - tt) / 1.2)
    while i < n:
        ch = chords[k % len(chords)]
        sig = np.zeros(len(tt))
        for f in ch:
            sig += np.sin(2 * np.pi * f * tt) * 0.6 + np.sin(2 * np.pi * f * 2.003 * tt) * 0.12
        sig = sig / len(ch) * env
        j = min(n, i + len(sig))
        pad[i:j] += sig[: j - i]
        i += int(SR * seg_len)
        k += 1
    pad *= 0.055 * (1 - 0.55 * (np.abs(vo) > 0.02))

    # ---- 효과음: 브랜드 컷·엔드카드에 짧은 톤
    sfx = np.zeros(n, dtype=np.float64)
    for s, gain in ((segs[3], 0.20), (segs[-1], 0.16)):
        i = int(s["start"] * SR)
        dlen = int(0.6 * SR)
        tt2 = np.arange(dlen) / SR
        tone = (np.sin(2 * np.pi * 523.25 * tt2) * 0.6 + np.sin(2 * np.pi * 784 * tt2) * 0.4)
        tone *= np.exp(-4.2 * tt2)
        j = min(n, i + dlen)
        sfx[i:j] += tone[: j - i] * gain

    mix = vo + pad + sfx
    mix = np.tanh(mix * 1.1) * 0.94
    fi = int(0.25 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)
    mix[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))
    raw = os.path.join(WORK, "mix_raw.wav")
    with wave.open(raw, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())

    norm = os.path.join(WORK, "mix_norm.wav")
    r = run(["ffmpeg", "-hide_banner", "-y", "-i", raw,
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    txt_out = r.stderr
    js = txt_out[txt_out.rindex("{"): txt_out.rindex("}") + 1]
    m = json.loads(js)
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
          f":offset={m['target_offset']}:linear=true")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", raw,
             "-af", af, "-ar", str(SR), norm])
    if r.returncode:
        raise SystemExit(r.stderr[-400:])
    # 마지막 미세 보정 — 실측 -14 LUFS에 맞춤
    r = run(["ffmpeg", "-hide_banner", "-i", norm, "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
    I = None
    for line in r.stderr.splitlines():
        if line.strip().startswith("I:"):
            I = float(line.split("I:")[1].split("LUFS")[0])
    if I is not None and abs(I + 14) > 0.25:
        delta = round(-14 - I, 2)
        fixed = os.path.join(WORK, "mix_final.wav")
        r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", norm,
                 "-af", f"volume={delta}dB,alimiter=limit=0.891:level=false", "-ar", str(SR), fixed])
        if r.returncode == 0:
            os.replace(fixed, norm)
    json.dump(tl, open(os.path.join(BASE, "timeline_vv.json"), "w"), ensure_ascii=False, indent=1)
    print(f"tempo {tempo:.3f}  total {total:.2f}s  mix {os.path.getsize(norm)//1024}KB")
    for s in segs:
        print(f"  {s['id']:4s} {s['start']:6.2f} +{s['dur']:5.2f}")


# ------------------------------------------------------------------ 3. 그리기
def base_bg():
    img = Image.new("RGB", (W, H), CREAM)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.ellipse([W - 380, -260, W + 320, 420], fill=APRI + (26,))
    dl.ellipse([-360, H - 520, 340, H + 200], fill=SAGE + (20,))
    dl.ellipse([W - 300, 900, W + 260, 1460], fill=SAGE + (12,))
    return Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")


BG = None


def frame_base():
    return BG.copy()


def header(d):
    heart(d, 90, 84, 30)
    wb = txt(d, (90 + 50, 78), "보이스바우처", serif(36), CHAR, bold=1)
    txt(d, (90 + 50 + wb + 14, 96), "VOICEVOUCHER", sans(16), MUTED, tracking=4)
    txt(d, (W - 90, 96), "원장님 3분 요약", sans(20), MUTED, anchor="ra")


def caption(d, lines, alpha=1.0, size=46):
    if alpha <= 0.01:
        return
    lh = int(size * 1.42)
    widths = [tlen(d, s, sans(size, )) for s in lines]
    bw = min(CAT_W, max(widths) + 96)
    bh = lh * len(lines) + 52
    x0 = (W - bw) / 2
    y0 = CAP_Y - bh / 2
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 26, fill=(26, 34, 30, int(214 * alpha)))
    img_alpha = layer
    d._image.paste(img_alpha, (0, 0), img_alpha)
    ty = y0 + 26
    for s in lines:
        txt(d, (W / 2, ty), s, sans(size), (255, 255, 255, int(255 * alpha)) if False else WHITE,
            anchor="ma", bold=2)
        ty += lh


def fade(img, k, color=CREAM):
    k = clamp01(k)
    if k <= 0.003:
        return img
    return Image.blend(img, Image.new("RGB", img.size, color), k)


def card(d, box, r=26, fill=WHITE, outline=LINE, w=2, shadow=True):
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle([box[0] + 4, box[1] + 10, box[2] + 4, box[3] + 10], r, fill=(58, 96, 86, 30))
        sh = sh.filter(ImageFilter.GaussianBlur(9))
        d._image.paste(sh, (0, 0), sh)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)


# ---------------- scene 1
def sc1(img, d, lt, dur):
    cx, cy = W / 2 - 40, 900
    for i in range(4):
        off = (3 - i) * 22
        layer = Image.new("RGBA", (380, 470), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([0, 0, 379, 469], 8, fill=(255, 255, 255, 255), outline=(226, 220, 208, 255), width=2)
        for k in range(9):
            yy = 60 + k * 38
            ld.rectangle([30, yy, 350 - (60 if k % 4 == 3 else 0), yy + 9], fill=(232, 238, 232, 255))
        ld.rectangle([30, 22, 180, 40], fill=(210, 220, 212, 255))
        layer = layer.rotate(-3.2 + i * 0.6, expand=False, resample=Image.BICUBIC)
        img.paste(layer, (int(cx - 190 + off * 0.6), int(cy - 235 - off)), layer)
    d = ImageDraw.Draw(img)
    txt(d, (W / 2, 452), "11월 30일", sans(30), MUTED, anchor="ma")
    txt(d, (W / 2, 498), "밤 11:20 · 원장실", serif(52), CHAR, anchor="ma", bold=1)
    txt(d, (W / 2, 1160), "A4로 쌓으면 7cm가 넘습니다", sans(26), MUTED, anchor="ma")
    return img


# ---------------- scene 2
def sc2(img, d, lt, dur):
    k = ease(lt / 0.8)
    n = int(734 * k)
    txt(d, (W / 2, 552), "2026년 11월 · 두 센터", sans(28), MUTED, anchor="ma")
    num = str(n)
    f1, f2 = serif(228), serif(104)
    nw = tlen(d, num, f1)
    uw = tlen(d, "장", f2)
    x0 = (W - (nw + 12 + uw)) / 2
    txt(d, (x0, 786), num, f1, SAGE_D, anchor="ls")
    txt(d, (x0 + nw + 12, 786), "장", f2, SAGE_D, anchor="ls")
    d.rectangle([W / 2 - 210, 840, W / 2 + 210, 849], fill=APRI)
    txt(d, (W / 2, 890), "한 달에 이만큼을 손으로 옮겨 적었습니다", sans(28), SOFT, anchor="ma")
    txt(d, (W / 2, 940), "결제 엑셀은 이미 있는데, 다시 표 칸에 적는 일", sans(24), MUTED, anchor="ma")
    return img


# ---------------- scene 3
def sc3(img, d, lt, dur):
    rows = [("01", "일정표·일지 칸에 다시 적기"),
            ("02", "주 3회·중복·소급 사유서 찾기"),
            ("03", "서명란 맞추러 다시 인쇄")]
    txt(d, (W / 2, 470), "매달 반복되는 세 가지", sans(30), MUTED, anchor="ma")
    y = 556
    for i, (no, text) in enumerate(rows):
        t0 = 0.25 + i * 0.55
        a = ease((lt - t0) / 0.35)
        if a <= 0.01:
            continue
        dy = int((1 - a) * 28)
        card(d, [90, y + dy, W - 90, y + 150 + dy], 24, WHITE, LINE, 2)
        d.ellipse([126, y + 44 + dy, 196, y + 114 + dy], fill=APRI_T)
        txt(d, (161, y + 62 + dy), no, sans(28), APRI_D, anchor="ma", bold=1)
        txt(d, (226, y + 56 + dy), text, sans(36), CHAR, bold=1)
        y += 174
    return img


# ---------------- scene 4 (브랜드)
def sc4(img, d, lt, dur):
    d.rounded_rectangle([70, 560, W - 70, 1180], 40, fill=SAGE)
    heart(d, W / 2 - 30, 640, 60, fill=CREAM)
    txt(d, (W / 2, 752), "보이스바우처", serif(96), WHITE, anchor="ma", bold=1)
    txt(d, (W / 2, 900), "VOICEVOUCHER", sans(26), (188, 210, 197), anchor="ma", tracking=10)
    txt(d, (W / 2, 980), "월말 바우처 서류, 말 한마디로 1분 완성", sans(34), (232, 241, 233), anchor="ma")
    txt(d, (W / 2, 1052), "센터 4곳을 운영하는 현직 언어재활사가 직접 만들었습니다", sans(24), (176, 200, 186), anchor="ma")
    return img


# ---------------- scene 5 (엑셀 → 완성본)
def sc5(img, d, lt, dur):
    card(d, [110, 640, 490, 940], 24, WHITE, LINE, 3)
    txt(d, (136, 660), "서비스이용내역.xlsx", sans(22), SOFT, bold=1)
    gx0, gy0, gx1, gy1 = 136, 704, 464, 914
    d.rectangle([gx0, gy0, gx1, gy1], fill=SAGE_T)
    for i in range(1, 6):
        yy = gy0 + (gy1 - gy0) * i / 6
        d.line([(gx0, yy), (gx1, yy)], fill=WHITE, width=3)
    for i in range(1, 4):
        xx = gx0 + (gx1 - gx0) * i / 4
        d.line([(xx, gy0), (xx, gy1)], fill=WHITE, width=3)

    # 화살표
    ay = 790
    d.line([(516, ay), (588, ay)], fill=SAGE, width=6)
    d.polygon([(606, ay), (580, ay - 14), (580, ay + 14)], fill=SAGE)

    # 완성 문서
    for i, (lx, lab) in enumerate(((640, "일지"), (830, "일정표"))):
        a = ease((lt - 0.9 - i * 0.25) / 0.5)
        if a <= 0.01:
            continue
        top = 700 + int((1 - a) * 26)
        card(d, [lx, top, lx + 172, top + 250], 12, WHITE, (222, 232, 226), 2, shadow=False)
        txt(d, (lx + 16, top + 14), lab, sans(20), SAGE_D, bold=1)
        for k in range(5):
            yy = top + 58 + k * 30
            d.rectangle([lx + 16, yy, lx + 156, yy + 9], fill=(232, 240, 234))
        if a > 0.9:
            d.rounded_rectangle([lx + 100, top + 200, lx + 160, top + 228], 8, fill=SAGE_T)
            txt(d, (lx + 108, top + 206), ".hwp", sans(15), SAGE_D, bold=1)

    p = ease((lt - 0.5) / 2.2)
    d.rounded_rectangle([110, 1010, W - 110, 1056], 23, fill=(233, 229, 220))
    d.rounded_rectangle([110, 1010, 110 + max(26, (W - 220) * p), 1056], 23, fill=SAGE)
    txt(d, (W / 2, 1084), f"{int(p*100)}%  ·  선생님별 ZIP", sans(24), SOFT, anchor="ma")
    return img


# ---------------- scene 6 (말로 일지)
def sc6(img, d, lt, dur):
    card(d, [90, 560, W - 90, 1040], 26, WHITE, LINE, 3)
    txt(d, (120, 582), "12월 회기 일지 · 김OO", sans(24), SOFT, bold=1)
    txt(d, (W - 120, 584), "언어재활", sans(22), MUTED, anchor="ra")
    d.line([(120, 726), (W - 120, 726)], fill=LINE, width=2)
    d.line([(120, 900), (W - 120, 900)], fill=LINE, width=2)
    txt(d, (120, 660), "12/02", sans(22), MUTED)
    txt(d, (300, 660), "언어재활 50분 · 목표: 수용언어", sans(23), SOFT)
    txt(d, (120, 758), "12/04", sans(22), MUTED)

    lines = ["오늘은 ㄹ 소리 목표로 30분 활동했고,",
             "10개 중 7개 성공해 칭찬했습니다.",
             "집에서 연습하도록 어머니께 안내했습니다."]
    for i, ln in enumerate(lines):
        t0 = 1.1 + i * 0.55
        if lt < t0:
            continue
        dy = int((1 - ease((lt - t0) / 0.3)) * 12)
        txt(d, (300, 782 + i * 36 + dy), ln, sans(23), CHAR)
    txt(d, (120, 926), "12/09", sans(22), MUTED)

    pulse = 1 + 0.05 * math.sin(lt * 7)
    r = int(52 * pulse)
    cy = 1140
    d.ellipse([W / 2 - r - 18, cy - r - 18, W / 2 + r + 18, cy + r + 18], fill=APRI_T)
    d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], fill=APRI)
    d.rounded_rectangle([W / 2 - 11, cy - 26, W / 2 + 11, cy + 14], 11, fill=WHITE)
    d.arc([W / 2 - 24, cy - 6, W / 2 + 24, cy + 34], 0, 180, fill=WHITE, width=4)
    d.line([(W / 2, cy + 34), (W / 2, cy + 46)], fill=WHITE, width=4)
    txt(d, (W / 2, 1222), "말하면 그 선생님 어투로", sans(24), SOFT, anchor="ma")
    return img


# ---------------- scene 7 (사유서)
def sc7(img, d, lt, dur):
    card(d, [90, 590, W - 90, 1180], 26, WHITE, LINE, 3)
    txt(d, (120, 612), "사유서 (발달재활 서비스 제공 관련)", sans(24), SOFT, bold=1)
    txt(d, (120, 664), "이상결제 대상 아이만 자동으로 표시됩니다", sans(21), MUTED)
    y = 720
    names = [("김OO", "주 3회 초과"), ("박OO", "시간 중복"), ("이OO", "소급 결제")]
    for i, (nm, why) in enumerate(names):
        a = ease((lt - 0.15 - i * 0.35) / 0.35)
        if a <= 0.01:
            continue
        d.rounded_rectangle([120, y, W - 120, y + 88], 12, fill=SAGE_T)
        txt(d, (146, y + 26), nm, sans(26), CHAR, bold=1)
        txt(d, (300, y + 28), why, sans(23), SAGE_D)
        txt(d, (W - 146, y + 30), "대상", sans(21), APRI_D, anchor="ra", bold=1)
        y += 100
    a2 = ease((lt - 1.15) / 0.45)
    if a2 > 0.02:
        d.rounded_rectangle([120, 1030, W - 120, 1140], 12, outline=APRI_D, width=3)
        txt(d, (146, 1046), "사유 · 일시", sans(22), APRI_D, bold=1)
        txt(d, (146, 1086), "(센터가 직접 작성하는 칸)", sans(22), SOFT)
        d.line([(470, 1120), (W - 150, 1120)], fill=LINE, width=2)
    return img


# ---------------- scene 8 (사인)
def sign_points(x0, y0, w, amp, seed, n=360):
    rng = np.random.default_rng(seed)
    tt = np.linspace(0, 1, n)
    p1, p2, p3 = rng.uniform(0, 6.2, 3)
    yy = (1.00 * np.sin(2 * np.pi * 1.15 * tt + p1) * (0.35 + 0.65 * tt)
          + 0.55 * np.sin(2 * np.pi * 2.9 * tt + p2)
          + 0.28 * np.sin(2 * np.pi * 5.7 * tt + p3)
          + 0.10 * np.sin(2 * np.pi * 11.0 * tt + p1))
    yy = yy * amp / 1.6
    yy -= yy[0]
    return x0 + w * tt, y0 + yy


def sign_stroke(d, x, y, w, seed, p):
    xs, ys = sign_points(x, y, w, 34, seed)
    k = max(2, int(len(xs) * clamp01(p)))
    d.line(list(zip(xs[:k], ys[:k])), fill=(30, 42, 62), width=5, joint="curve")
    if p >= 1:
        # 마무리 긋기
        fl = [(x - 6 + (w + 26) * i / 12, y + 26 - 5 * math.sin(i)) for i in range(13)]
        d.line(fl, fill=(30, 42, 62), width=4, joint="curve")


def sc8(img, d, lt, dur):
    card(d, [90, 620, W - 90, 1080], 26, WHITE, LINE, 3)
    txt(d, (120, 642), "서식 안 서명란", sans(24), SOFT, bold=1)
    txt(d, (W - 120, 644), "네 분이 각자 직접", sans(22), APRI_D, anchor="ra", bold=1)
    roles = ["이용자", "보호자", "선생님", "원장"]
    cw, ch = 386, 152
    for i, role in enumerate(roles):
        col, row = i % 2, i // 2
        x = 128 + col * (cw + 42)
        y = 706 + row * (ch + 48)
        d.rounded_rectangle([x, y, x + cw, y + ch], 12, fill=(253, 252, 249), outline=LINE, width=2)
        txt(d, (x + 18, y + 12), role, sans(21), MUTED)
        p = (lt - 0.4 - i * 0.42) / 0.7
        if p > 0:
            sign_stroke(d, x + 70, y + 92, cw - 140, 100 + i, p)
        if p > 0.9:
            txt(d, (x + cw - 16, y + 14), "서명 완료", sans(17), SAGE, anchor="ra", bold=1)
    return img


# ---------------- scene 9 (도입)
def sc9(img, d, lt, dur):
    txt(d, (W / 2, 700), "도입 안내", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 730), "일시불 도입", serif(100), CHAR, anchor="ma", bold=1)
    txt(d, (W / 2, 896), "매달 나가는 구독료 없음", sans(38), SAGE_D, anchor="ma", bold=1)
    d.line([(W / 2 - 170, 972), (W / 2 + 170, 972)], fill=APRI, width=6)
    txt(d, (W / 2, 1002), "비용은 센터 규모와 서식 범위를 확인한 뒤", sans(27), SOFT, anchor="ma")
    txt(d, (W / 2, 1048), "직접 상담해서 안내드립니다", sans(27), SOFT, anchor="ma")
    return img


# ---------------- scene 10 (엔드카드)
def sc10(img, d, lt, dur):
    d.rounded_rectangle([70, 520, W - 70, 1200], 40, fill=CHAR)
    heart(d, W / 2 - 27, 580, 54, fill=CREAM)
    txt(d, (W / 2, 676), "보이스바우처", serif(86), WHITE, anchor="ma", bold=1)
    txt(d, (W / 2, 830), "무료체험 · 결제 엑셀 1건", sans(33), (255, 214, 194), anchor="ma", bold=1)
    txt(d, (W / 2, 884), "3일 내 한 달치 완성본을 만들어 드립니다", sans(26), (206, 218, 210), anchor="ma")
    txt(d, (W / 2, 966), "지금 화면에서 직접 눌러보세요", sans(25), (188, 206, 194), anchor="ma")
    txt(d, (W / 2, 1032), "blueloveve-a11y.github.io/pickle-muse-bridge", sans(22),
        (232, 241, 233), anchor="ma")
    txt(d, (W / 2, 1068), "/promo/voicevoucher", sans(22), (232, 241, 233), anchor="ma")
    return img


SCENES = {s["id"]: f for s, f in zip(SCRIPT, [sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10])}


def render_frame(t, tl):
    img = frame_base()
    d = ImageDraw.Draw(img)
    segs = tl["segments"]
    total = tl["duration"]
    idx = 0
    for i, sg in enumerate(segs):
        if t >= sg["start"] - 0.30:
            idx = i
    s = segs[idx]
    lt = max(0.0, t - s["start"])
    header(d)
    SCENES[s["id"]](img, d, max(0.0, lt), s["dur"])
    d = ImageDraw.Draw(img)
    # 자막
    cap_a = clamp01((lt - 0.10) / 0.30) * clamp01((s["dur"] + 0.30 - lt) / 0.30)
    caption(d, s["cap"], cap_a)
    # 컷 전환 (크림 페이드)
    fi = clamp01(lt / 0.18)
    fo = clamp01((s["dur"] - lt) / 0.18) if idx < len(segs) - 1 else 1.0
    k = max(1 - fi, 1 - fo)
    if total - t < 0.5:
        k = max(k, 1 - (total - t) / 0.5)
    return fade(img, k * 0.85)


def stage_video():
    tl = json.load(open(os.path.join(BASE, "timeline_vv.json")))
    total = tl["duration"]
    nframes = int(math.ceil(total * FPS))
    mp4 = os.path.join(OUT, "voicevoucher-promo-30s.mp4")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(WORK, "mix_norm.wav"),
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    for i in range(nframes):
        im = render_frame(i / FPS, tl)
        p.stdin.write(im.tobytes())
        if i % 100 == 0:
            print("frame", i, "/", nframes, flush=True)
    p.stdin.close()
    err = p.stderr.read().decode()
    p.wait()
    if p.returncode:
        raise SystemExit(err[-800:])
    print("saved", mp4, os.path.getsize(mp4) // 1024, "KB")

    small = os.path.join(OUT, "voicevoucher-promo-30s-mobile.mp4")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y", "-i", mp4,
             "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
             "-crf", "25", "-maxrate", "1500k", "-bufsize", "3000k", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", small])
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
    print("saved", small, os.path.getsize(small) // 1024, "KB")


def main():
    global BG
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage in ("tts", "all"):
        stage_tts()
    if stage in ("audio", "all"):
        stage_audio()
    if stage in ("video", "all"):
        BG = base_bg()
        stage_video()
    if stage == "still":
        BG = base_bg()
        tl = json.load(open(os.path.join(BASE, "timeline_vv.json")))
        for ts in sys.argv[2:]:
            im = render_frame(float(ts), tl)
            p = os.path.join(WORK, f"still_{ts.replace('.', '_')}.png")
            im.save(p)
            print(p)


if __name__ == "__main__":
    main()
