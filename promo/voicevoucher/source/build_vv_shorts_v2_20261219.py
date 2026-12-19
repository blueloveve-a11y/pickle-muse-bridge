#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""보이스바우처 30초 세일즈 쇼츠 v2 (1080×1920, 30fps) — 2026-12-19 마스터 기준.

단계
  python3 build_vv_shorts_v2_20261219.py audio   # TTS 정리·타임라인·BGM 덕킹 믹스 → -14 LUFS
  python3 build_vv_shorts_v2_20261219.py video   # 프레임 렌더 → mp4 (+ -mobile.mp4)
  python3 build_vv_shorts_v2_20261219.py still <t> ...   # 특정 시각 스틸 확인

사전 준비(이미 생성): /workspace/tmp/vv-video-v2/tts/{id}.mp3, /workspace/tmp/vv-video-v2/bgm.mp3
12-19 마스터 기준: '매년 받는 지도 점검' 용어, '15년 경력 · 현재도 4개 센터를 운영 중인 원장' 문구,
금액 숫자 미기재, 사유서·서명은 기준 문구만 사용, 실제 센터명·미확인 수치 없음.
"""
import json
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vv_common import (APRI, APRI_D, APRI_T, CHAR, CREAM, CREAM2, LINE, MUTED,  # noqa: E402
                       SAGE, SAGE_D, SAGE_T, SOFT, WHITE, heart, sans, serif,
                       tlen, txt)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(BASE)
WORK = "/workspace/tmp/vv-video-v2"
TTS = os.path.join(WORK, "tts")
BGM_SRC = os.path.join(WORK, "bgm.mp3")
SR = 48000
FPS = 30
W, H = 1080, 1920
CAP_Y = 1568
CAT_W = W - 120

VOICE = "ko-kr-assistant-5"
TARGET = 35.6          # 목표 총 길이(초)
LEAD, GAP, TAIL = 0.35, 0.42, 3.2

SCRIPT = [
    {"id": "s1", "scene": "sc1",
     "cap": ["매년 받는 지도 점검", "2월 · 8월이 돌아옵니다"]},
    {"id": "s2", "scene": "sc2",
     "cap": ["월말 사유서 · 일지 · 서명 취합", "또 밤새시죠?"]},
    {"id": "s3", "scene": "sc3",
     "cap": ["15년 경력 · 현재도 4개 센터를", "운영 중인 원장이 직접 만들었습니다"]},
    {"id": "s4a", "scene": "sc4",
     "cap": ["① 이상결제 대상만 자동 탐지", "빈 사유서 양식 산출"]},
    {"id": "s4b", "scene": "sc4",
     "cap": ["사유·일시는 센터가 직접 작성"]},
    {"id": "s5", "scene": "sc5",
     "cap": ["② 핸드폰·웹에서 각자 직접 사인", "이용자 · 보호자 · 선생님 · 원장"]},
    {"id": "s6", "scene": "sc6",
     "cap": ["③ 일지 · 종결보고서 · 설문", "한 번에 정리"]},
    {"id": "s7a", "scene": "sc7",
     "cap": ["일시불 단일 패키지", "매달 나가는 월 구독 없음"]},
    {"id": "s7b", "scene": "sc7",
     "cap": ["원장 추천 리워드", "자세한 조건은 상담 후 안내"]},
    {"id": "s8", "scene": "sc8",
     "cap": ["도입 조건은 상담 후 안내", "무료 체험 · 결제 엑셀 1건"]},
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


# ------------------------------------------------------------------ 1. 오디오·타임라인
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


def read_wav_mono(path):
    with wave.open(path) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return x


def write_wav(path, x):
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def stage_audio():
    os.makedirs(WORK, exist_ok=True)
    n = len(SCRIPT)
    base = {}
    for ln in SCRIPT:
        src = os.path.join(TTS, ln["id"] + ".mp3")
        base[ln["id"]] = prep_wav(src, os.path.join(TTS, ln["id"] + "_a.wav"))
    budget = TARGET - LEAD - GAP * (n - 1) - TAIL
    tempo = min(1.22, max(1.0, sum(base.values()) / max(0.1, budget)))

    segs, t = [], LEAD
    for ln in SCRIPT:
        wav = os.path.join(TTS, ln["id"] + "_p.wav")
        d = prep_wav(os.path.join(TTS, ln["id"] + ".mp3"), wav, tempo)
        segs.append({**ln, "audio": wav, "start": round(t, 3), "dur": round(d, 3)})
        t += d + GAP
    total = round(t - GAP + TAIL, 3)
    tl = {"voice": VOICE, "fps": FPS, "duration": total, "tempo": round(tempo, 3),
          "segments": [{k: s[k] for k in ("id", "scene", "cap", "start", "dur")} for s in segs]}
    json.dump(tl, open(os.path.join(BASE, "timeline_vv_v2.json"), "w"), ensure_ascii=False, indent=1)

    nsamp = int(SR * total)
    vo = np.zeros(nsamp, dtype=np.float64)
    mask = np.zeros(nsamp, dtype=np.float64)
    for s in segs:
        x = read_wav_mono(s["audio"])
        i = int(s["start"] * SR)
        j = min(nsamp, i + len(x))
        vo[i:j] += x[: j - i]
        mask[i:j] = 1.0

    # ---- BGM 로드 (mp3 → wav 48k mono)
    bgm_wav = os.path.join(WORK, "bgm_mono.wav")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", BGM_SRC,
             "-af", f"atrim=0:{total + 0.5},asetpts=N/SR/TB", "-ar", str(SR), "-ac", "1", bgm_wav])
    if r.returncode:
        raise SystemExit(r.stderr[-400:])
    bg = read_wav_mono(bgm_wav)
    if len(bg) < nsamp:
        bg = np.pad(bg, (0, nsamp - len(bg)))
    bg = bg[:nsamp]
    # 페이드 인/아웃
    fi, fo = int(0.8 * SR), int(1.6 * SR)
    bg[:fi] *= np.linspace(0, 1, fi)
    bg[-fo:] *= np.linspace(1, 0, fo) ** 1.2
    # VO가 말하는 구간 RMS 기준으로 BGM을 -19 dB 낮춰 배치 (말소리 명료도 우선)
    vo_rms = math.sqrt(float(np.mean(vo[mask > 0] ** 2)) + 1e-12)
    bg_rms = math.sqrt(float(np.mean(bg ** 2)) + 1e-12)
    bg = bg * (vo_rms * 10 ** (-19 / 20) / bg_rms)

    # ---- 덕킹: VO 구간에서 BGM을 추가로 약 -8.4 dB 낮추고 0.25초 스무딩
    win = int(0.25 * SR)
    kern = np.ones(win) / win
    env = np.convolve(mask, kern, mode="same")
    env = np.clip(env, 0, 1)
    duck = 1.0 - 0.62 * env            # VO 중 약 0.38배
    bg_ducked = bg * duck

    # ---- 효과음: 브랜드(③)와 엔드카드 진입에 부드러운 톤
    sfx = np.zeros(nsamp, dtype=np.float64)
    for idx in (2, len(segs) - 1):
        i = int(segs[idx]["start"] * SR)
        dlen = int(0.7 * SR)
        tt = np.arange(dlen) / SR
        tone = (np.sin(2 * np.pi * 523.25 * tt) * 0.55 + np.sin(2 * np.pi * 784 * tt) * 0.35
                + np.sin(2 * np.pi * 1046.5 * tt) * 0.12)
        tone *= np.exp(-4.0 * tt)
        j = min(nsamp, i + dlen)
        sfx[i:j] += tone[: j - i] * 0.10

    mix = vo * 0.92 + bg_ducked + sfx
    # 소프트 리미터
    mix = np.tanh(mix * 1.05) * 0.95
    raw = os.path.join(WORK, "mix_v2_raw.wav")
    write_wav(raw, mix)

    # ---- 2패스 loudnorm → -14 LUFS
    r = run(["ffmpeg", "-hide_banner", "-y", "-i", raw,
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    txt_out = r.stderr
    js = txt_out[txt_out.rindex("{"): txt_out.rindex("}") + 1]
    m = json.loads(js)
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
          f":offset={m['target_offset']}:linear=true")
    norm = os.path.join(WORK, "mix_v2_norm.wav")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", raw,
             "-af", af, "-ar", str(SR), norm])
    if r.returncode:
        raise SystemExit(r.stderr[-400:])

    # 실측 확인 및 미세 보정 (-14.0 ~ -14.5 사이로)
    I = measure_lufs(norm)
    if I is not None and not (-14.5 <= I <= -14.0):
        delta = round(-14.3 - I, 2)
        fixed = os.path.join(WORK, "mix_v2_fix.wav")
        r = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", norm,
                 "-af", f"volume={delta}dB,alimiter=limit=0.891:level=false", "-ar", str(SR), fixed])
        if r.returncode == 0:
            os.replace(fixed, norm)

    print(f"tempo {tempo:.3f}  total {total:.2f}s  LUFS {measure_lufs(norm)}")
    for s in segs:
        print(f"  {s['id']:4s} {s['start']:6.2f} +{s['dur']:5.2f}  {s['cap'][0]}")


def measure_lufs(path):
    r = run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
    I = None
    for line in r.stderr.splitlines():
        if line.strip().startswith("I:"):
            I = float(line.split("I:")[1].split("LUFS")[0])
    return I


# ------------------------------------------------------------------ 2. 그리기
def base_bg():
    img = Image.new("RGB", (W, H), CREAM)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.ellipse([W - 380, -260, W + 320, 420], fill=APRI + (26,))
    dl.ellipse([-360, H - 520, 340, H + 200], fill=SAGE + (20,))
    dl.ellipse([W - 300, 900, W + 260, 1460], fill=SAGE + (12,))
    return Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")


BG = None


def header(d, right="원장님 30초 요약"):
    heart(d, 90, 84, 30)
    wb = txt(d, (90 + 50, 78), "보이스바우처", serif(36), CHAR, bold=1)
    txt(d, (90 + 50 + wb + 14, 96), "VOICEVOUCHER", sans(16), MUTED, tracking=4)
    txt(d, (W - 90, 96), right, sans(20), MUTED, anchor="ra")


def panel_shadow(img, box, r=26, alpha=32, off=6):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([box[0] + off, box[1] + off + 2, box[2] + off, box[3] + off + 2],
                         r, fill=(58, 96, 86, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    img.paste(sh, (0, 0), sh)


def card(img, d, box, r=26, fill=WHITE, outline=LINE, w=2, shadow=True):
    if shadow:
        panel_shadow(img, box, r)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)


def pill_box(d, xy, s, f, fg=SAGE_D, bgc=SAGE_T, pad=(18, 9), bold=1):
    x, y = xy
    tw = tlen(d, s, f)
    th = f.size
    box = [x, y, x + tw + pad[0] * 2, y + th + pad[1] * 2 + 4]
    d.rounded_rectangle(box, 999, fill=bgc)
    txt(d, (x + pad[0], y + pad[1]), s, f, fg, bold=bold)
    return box[2] - box[0]


def caption(im, lines, alpha=1.0):
    """RGBA 오버레이 자막 박스 — 화면 폭에 맞춰 글자 크기 자동 조절."""
    if alpha <= 0.01:
        return im
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    size = 46
    while size > 28 and max(tlen(tmp, s, sans(size)) for s in lines) > CAT_W - 90:
        size -= 1
    f = sans(size)
    lh = int(size * 1.42)
    bw = min(CAT_W, max(tlen(tmp, s, f) for s in lines) + 96)
    bh = lh * len(lines) + 50
    x0 = (W - bw) / 2
    y0 = CAP_Y - bh / 2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 26, fill=(26, 34, 30, int(216 * alpha)))
    ty = y0 + 28
    for s in lines:
        dl.text((W / 2, ty + 2), s, font=f, fill=(255, 255, 255, int(255 * alpha)),
                anchor="ma", stroke_width=2, stroke_fill=(255, 255, 255, int(255 * alpha)))
        ty += lh
    base = im.convert("RGBA")
    out = Image.alpha_composite(base, lay)
    return out.convert("RGB")


def fade(im, k):
    k = clamp01(k)
    if k <= 0.003:
        return im
    return Image.blend(im, Image.new("RGB", im.size, CREAM), k)


def progress_bar(d, t, total):
    x0, x1, y = 90, W - 90, 1826
    d.rectangle([x0, y, x1, y + 6], fill=(232, 227, 216))
    w = max(8, (x1 - x0) * clamp01(t / total))
    d.rounded_rectangle([x0, y, x0 + w, y + 6], 3, fill=SAGE)


def doc_lines(d, x, y, w, rows, lh=26, col=(232, 240, 234), last_short=True):
    for i in range(rows):
        ww = w - (w * 0.28 if (last_short and i == rows - 1) else 0)
        d.rounded_rectangle([x, y, x + ww, y + 9], 4, fill=col)
        y += lh


# ---------------- scene 1 — 매년 받는 2월·8월 지도 점검
def sc1(img, d, lt, dur, seg, tl):
    k = ease(lt / 0.5)
    txt(d, (W / 2, 236), "해마다 같은 시기에 돌아옵니다", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "매년 받는 지도 점검", serif(64), CHAR, anchor="ma", bold=1)

    for ci, (month, items) in enumerate((("2월", ["일지·일정표", "제공계획서", "중간보고서", "설문지"]),
                                         ("8월", ["일지·일정표", "중간보고서", "설문지"]))):
        a = ease((lt - 0.1 - ci * 0.22) / 0.45)
        if a <= 0.01:
            continue
        dy = int((1 - a) * 34)
        x = 90 if ci == 0 else W / 2 + 24
        bw = W / 2 - 114
        box = [x, 420 + dy, x + bw, 1080 + dy]
        card(img, d, box, 28, WHITE, LINE, 3)
        d.rounded_rectangle([x, 420 + dy, x + bw, 540 + dy], 28, fill=SAGE if ci == 0 else APRI_D)
        d.rectangle([x, 500 + dy, x + bw, 540 + dy], fill=SAGE if ci == 0 else APRI_D)
        txt(d, (x + 30, 444 + dy), month, serif(58), WHITE, bold=1)
        txt(d, (x + bw - 30, 470 + dy), "지도 점검", sans(22), (224, 236, 228), anchor="ra")
        iy = 588 + dy
        for it in items:
            d.ellipse([x + 30, iy + 12, x + 42, iy + 24], fill=SAGE if ci == 0 else APRI_D)
            txt(d, (x + 58, iy), it, sans(27), CHAR, bold=1)
            iy += 62
        # 서류 더미 아이콘
        bt = iy + 34 + dy
        bb = 1040 + dy
        d.rounded_rectangle([x + 30, bt, x + bw - 30, bb], 14,
                            fill=SAGE_T if ci == 0 else APRI_T)
        for k in range(3):
            d.rounded_rectangle([x + 52, bt + 22 + k * 28,
                                 x + bw - 52 - (34 if k == 2 else 0), bt + 30 + k * 28], 4,
                                fill=WHITE)
        txt(d, (x + bw / 2, bb - 52), "빈 양식 한 번에", sans(23),
            SAGE_D if ci == 0 else APRI_D, anchor="ma", bold=1)

    txt(d, (W / 2, 1150), "결제 엑셀 1건이면 지도 점검 서류까지 한 흐름", sans(28), SOFT, anchor="ma")
    return img


# ---------------- scene 2 — 월말 사유서·일지·서명
def sc2(img, d, lt, dur, seg, tl):
    txt(d, (W / 2, 236), "월말이 되면", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "또 밤새는 서류들", serif(64), CHAR, anchor="ma", bold=1)

    rows = [("사유서", "주 3회 초과 · 시간 중복 · 소급 결제 찾기"),
            ("일지", "회기별로 손으로 옮겨 적기"),
            ("서명 취합", "종이 인쇄해 돌려 받고 다시 맞추기")]
    y = 470
    for i, (t1, t2) in enumerate(rows):
        a = ease((lt - 0.12 - i * 0.3) / 0.4)
        if a <= 0.01:
            continue
        dy = int((1 - a) * 30)
        box = [90, y + dy, W - 90, y + 168 + dy]
        card(img, d, box, 26, WHITE, LINE, 3)
        d.rounded_rectangle([90, y + 24 + dy, 100, y + 144 + dy], 5, fill=APRI)
        txt(d, (130, y + 28 + dy), f"0{i + 1}", sans(24), APRI_D, bold=1)
        txt(d, (130, y + 66 + dy), t1, serif(40), CHAR, bold=1)
        txt(d, (130, y + 122 + dy), t2, sans(23), SOFT)
        y += 194

    # 시계
    cx, cy = W / 2, 1130
    d.ellipse([cx - 74, cy - 74, cx + 74, cy + 74], fill=CHAR)
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=CREAM)
    hr = -0.9
    d.line([(cx, cy), (cx + 34 * math.sin(hr + 0.4), cy - 34 * math.cos(hr + 0.4))], fill=CHAR, width=7)
    d.line([(cx, cy), (cx + 48 * math.sin(hr - 0.9), cy - 48 * math.cos(hr - 0.9))], fill=APRI_D, width=6)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=CHAR)
    txt(d, (W / 2, 1230), "밤 11:20 · 원장실", sans(27), SOFT, anchor="ma")
    return img


# ---------------- scene 3 — 만든 사람 (핵심 신뢰 문구)
def sc3(img, d, lt, dur, seg, tl):
    a = ease(lt / 0.45)
    dy = int((1 - a) * 30)
    box = [66, 400 + dy, W - 66, 1260 + dy]
    panel_shadow(img, box, 40, alpha=52, off=8)
    d.rounded_rectangle(box, 40, fill=SAGE)
    bw = pill_box(d, (W / 2 - 128, 468 + dy), "만든 사람", sans(24), fg=SAGE_D, bgc=APRI_T, pad=(22, 9))
    txt(d, (W / 2, 560 + dy), "15년 경력", serif(112), WHITE, anchor="ma", bold=1)
    d.line([(W / 2 - 120, 728 + dy), (W / 2 + 120, 728 + dy)], fill=APRI, width=6)
    txt(d, (W / 2, 760 + dy), "현재도 4개 센터를 운영 중인", serif(50), (232, 241, 233),
        anchor="ma", bold=1)
    txt(d, (W / 2, 832 + dy), "원장이 직접 만들었습니다", serif(50), WHITE, anchor="ma", bold=1)
    txt(d, (W / 2, 950 + dy), "센터에서 매달 쓰는 프로그램을 그대로 담았습니다", sans(27),
        (206, 224, 214), anchor="ma")
    txt(d, (W / 2, 1000 + dy), "매달 반복되는 서류 작업을 줄이려고 직접 만들었습니다", sans(26),
        (206, 224, 214), anchor="ma")
    # 강조 배지
    pill_box(d, (W / 2 - 150, 1080 + dy), "현직 원장 제작 · 추천", sans(25), fg=APRI_D, bgc=APRI_T,
             pad=(26, 10))
    return img


# ---------------- scene 4 — ① 이상결제 탐지 → 빈 사유서 양식
def sc4(img, d, lt, dur, seg, tl):
    txt(d, (W / 2, 236), "핵심 1 · 사유서", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "대상만 찾아 빈 양식까지", serif(58), CHAR, anchor="ma", bold=1)

    box = [80, 400, W - 80, 880]
    card(img, d, box, 26, WHITE, LINE, 3)
    txt(d, (116, 424), "사유서 (발달재활 서비스 제공 관련)", sans(25), SOFT, bold=1)
    txt(d, (W - 116, 430), "이상결제 대상 자동 표시", sans(21), APRI_D, anchor="ra", bold=1)
    d.line([(116, 474), (W - 116, 474)], fill=LINE, width=2)

    names = [("김OO", "주 3회 초과"), ("박OO", "시간 중복"), ("이OO", "소급 결제")]
    y = 498
    for i, (nm, why) in enumerate(names):
        a = ease((lt - 0.15 - i * 0.32) / 0.35)
        if a <= 0.01:
            continue
        d.rounded_rectangle([112, y, W - 112, y + 98], 14, fill=SAGE_T)
        txt(d, (140, y + 30), nm, sans(29), CHAR, bold=1)
        txt(d, (300, y + 32), why, sans(25), SAGE_D)
        d.rounded_rectangle([W - 248, y + 28, W - 140, y + 70], 21, fill=APRI)
        txt(d, (W - 194, y + 36), "대상", sans(22), WHITE, anchor="ma", bold=1)
        y += 112

    # 빈 사유서 양식 박스
    hi = 0.5 + 0.5 * math.sin(lt * 4.2) if seg["id"] == "s4b" else 0.0
    a2 = ease((lt - 1.25) / 0.45)
    if a2 > 0.01:
        ob = [80, 920, W - 80, 1330]
        card(img, d, ob, 26, CREAM2, LINE, 3)
        txt(d, (116, 944), "빈 사유서 양식", sans(26), CHAR, bold=1)
        txt(d, (W - 116, 950), "자동으로 산출되는 부분", sans(21), SAGE_D, anchor="ra", bold=1)
        ly = 1000
        for lab in ("성명 · 결제일", "이상결제 사유", "일시"):
            txt(d, (116, ly), lab, sans(24), SOFT)
            d.line([(330, ly + 30), (W - 140, ly + 30)], fill=LINE, width=2)
            ly += 62
        # 사유·일시는 센터가 직접
        out_col = APRI_D
        wdt = int(4 + 2 * hi)
        d.rounded_rectangle([100, 1206, W - 100, 1310], 16, outline=out_col, width=wdt)
        d.rounded_rectangle([120, 1226, 350, 1266], 20, fill=APRI_T)
        txt(d, (235, 1232), "사유 · 일시", sans(21), APRI_D, anchor="ma", bold=1)
        txt(d, (370, 1228), "센터가 직접 작성하는 칸", sans(25), CHAR, bold=1)
        txt(d, (120, 1272), "사람이 확인하고 쓰는 칸은 그대로 남겨 두었습니다", sans(20), MUTED)
    return img


# ---------------- scene 5 — ② 핸드폰·웹 각자 직접 사인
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
    xs, ys = sign_points(x, y, w, 30, seed)
    k = max(2, int(len(xs) * clamp01(p)))
    d.line(list(zip(xs[:k], ys[:k])), fill=(30, 42, 62), width=5, joint="curve")


def sc5(img, d, lt, dur, seg, tl):
    txt(d, (W / 2, 236), "핵심 2 · 서명", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "핸드폰 · 웹에서 각자 직접", serif(58), CHAR, anchor="ma", bold=1)

    # 핸드폰 목업
    px, py, pw, ph = W / 2 - 200, 400, 400, 700
    card(img, d, [px, py, px + pw, py + ph], 46, CHAR, CHAR, 2)
    d.rounded_rectangle([px + 14, py + 14, px + pw - 14, py + ph - 14], 34, fill=CREAM)
    d.rounded_rectangle([px + 140, py + 28, px + pw - 140, py + 42], 7, fill=CHAR)
    txt(d, (px + 40, py + 68), "서식 안 서명란", sans(22), SOFT, bold=1)
    txt(d, (px + pw - 40, py + 70), "각자 직접", sans(19), APRI_D, anchor="ra", bold=1)
    d.line([(px + 40, py + 110), (px + pw - 40, py + 110)], fill=LINE, width=2)
    for r in range(2):
        txt(d, (px + 40, py + 132 + r * 200), ["이용자", "보호자"][r], sans(21), MUTED)
        d.rounded_rectangle([px + 40, py + 166 + r * 200, px + pw - 40, py + 300 + r * 200],
                            14, fill=WHITE, outline=LINE, width=2)
        p = (lt - 0.4 - r * 0.5) / 0.9
        if p > 0:
            sign_stroke(d, px + 86, py + 244 + r * 200, pw - 180, 100 + r, p)
        if p > 0.95:
            txt(d, (px + pw - 52, py + 176 + r * 200), "사인 완료", sans(17), SAGE, anchor="ra", bold=1)
    d.rounded_rectangle([px + 120, py + ph - 122, px + pw - 120, py + ph - 60], 31, fill=SAGE)
    txt(d, (W / 2, py + ph - 106), "사인 저장", sans(23), WHITE, anchor="ma", bold=1)

    # 네 역할 칩
    roles = ["이용자", "보호자", "선생님", "원장"]
    cw = (W - 180 - 3 * 16) / 4
    for i, role in enumerate(roles):
        a = ease((lt - 0.5 - i * 0.3) / 0.4)
        if a <= 0.01:
            continue
        x = 90 + i * (cw + 16)
        y = 1150 + int((1 - a) * 16)
        d.rounded_rectangle([x, y, x + cw, y + 120], 20, fill=SAGE_T, outline=(206, 222, 214), width=2)
        txt(d, (x + cw / 2, y + 18), role, sans(22), SAGE_D, anchor="ma", bold=1)
        txt(d, (x + cw / 2, y + 58), "각자 직접 사인", sans(17), SOFT, anchor="ma")
    txt(d, (W / 2, 1300), "종이 인쇄 없이 핸드폰 · 웹에서 바로", sans(26), SOFT, anchor="ma")
    return img


# ---------------- scene 6 — ③ 일지·종결보고서·설문 한 번에
def sc6(img, d, lt, dur, seg, tl):
    txt(d, (W / 2, 236), "핵심 3 · 한 번에", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "일지 · 종결보고서 · 설문까지", serif(58), CHAR, anchor="ma", bold=1)

    # 결제 엑셀 카드
    ex = [90, 500, 470, 900]
    card(img, d, ex, 26, WHITE, LINE, 3)
    txt(d, (122, 524), "결제 엑셀 1건", sans(26), SOFT, bold=1)
    gx0, gy0, gx1, gy1 = 122, 574, 438, 870
    d.rectangle([gx0, gy0, gx1, gy1], fill=SAGE_T)
    for i in range(1, 7):
        yy = gy0 + (gy1 - gy0) * i / 7
        d.line([(gx0, yy), (gx1, yy)], fill=WHITE, width=3)
    for i in range(1, 4):
        xx = gx0 + (gx1 - gx0) * i / 4
        d.line([(xx, gy0), (xx, gy1)], fill=WHITE, width=3)

    # 화살표
    ay = 700
    d.line([(486, ay), (560, ay)], fill=SAGE, width=8)
    d.polygon([(584, ay), (552, ay - 18), (552, ay + 18)], fill=SAGE)

    # 세 문서 카드
    docs = [("일지", "회기별 일지 문장"), ("종결보고서", "2개월 연속 공백 시"), ("설문지", "지도 점검 양식")]
    for i, (nm, sub) in enumerate(docs):
        a = ease((lt - 0.35 - i * 0.32) / 0.45)
        if a <= 0.01:
            continue
        dy = int((1 - a) * 26)
        x = 610
        y = 470 + i * 152 + dy
        card(img, d, [x, y, W - 80, y + 132], 22, WHITE, LINE, 3, shadow=False)
        d.rounded_rectangle([x, y + 18, x + 8, y + 114], 4, fill=SAGE if i % 2 == 0 else APRI)
        txt(d, (x + 30, y + 18), nm, sans(30), CHAR, bold=1)
        txt(d, (x + 30, y + 70), sub, sans(20), MUTED)
        # 체크
        cr = 18
        cx, cy = W - 118, y + 66
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=SAGE_T)
        d.line([(cx - 8, cy), (cx - 2, cy + 7), (cx + 9, cy - 7)], fill=SAGE_D, width=4, joint="curve")

    txt(d, (W / 2, 1000), "결제 엑셀 하나로 지도 점검 서류까지 한 흐름", sans(28), SOFT, anchor="ma")
    # 하단 흐름 스트립
    steps = ["결제 엑셀 1건", "일지 · 일정표", "종결보고서 · 설문", "각자 직접 사인"]
    sx = 90
    sy = 1120
    for i, s in enumerate(steps):
        a = ease((lt - 0.9 - i * 0.22) / 0.35)
        f = sans(20)
        tw = tlen(d, s, f) + 32
        if a > 0.02:
            d.rounded_rectangle([sx, sy, sx + tw, sy + 44], 22, fill=SAGE_T,
                                outline=(206, 222, 214), width=2)
            txt(d, (sx + 16, sy + 9), s, f, SAGE_D, bold=1)
        sx += tw + 32
        if i < len(steps) - 1 and a > 0.02:
            d.line([(sx - 26, sy + 22), (sx - 8, sy + 22)], fill=APRI_D, width=4)
            d.polygon([(sx, sy + 22), (sx - 12, sy + 15), (sx - 12, sy + 29)], fill=APRI_D)
    assert sx <= W - 60, sx
    return img


# ---------------- scene 7 — ④ 일시불 단일 패키지 · 원장 추천 리워드
def sc7(img, d, lt, dur, seg, tl):
    txt(d, (W / 2, 236), "도입 안내", sans(28), MUTED, anchor="ma")
    txt(d, (W / 2, 282), "한 번 도입, 월 구독 없음", serif(58), CHAR, anchor="ma", bold=1)

    hi_a = 1.0 if seg["id"] == "s7a" else 0.55
    box = [80, 400, W - 80, 760]
    card(img, d, box, 30, WHITE, LINE, 3)
    d.rounded_rectangle([80, 400, 100, 760], 8, fill=SAGE)
    txt(d, (W / 2, 440), "일시불 단일 패키지", serif(66), CHAR, anchor="ma", bold=1)
    d.line([(W / 2 - 140, 548), (W / 2 + 140, 548)], fill=APRI, width=6)
    txt(d, (W / 2, 576), "매달 나가는 월 구독 없음", sans(36), SAGE_D, anchor="ma", bold=1)
    txt(d, (W / 2, 650), "도입 조건은 상담 후 안내드립니다", sans(27), SOFT, anchor="ma")

    # 원장 추천 리워드 밴드
    hi_b = 1.0 if seg["id"] == "s7b" else 0.65
    rb = [80, 820, W - 80, 1250]
    panel_shadow(img, rb, 30, alpha=48, off=6)
    d.rounded_rectangle(rb, 30, fill=CHAR)
    pill_box(d, (116, 852), "원장 추천 리워드", sans(24), fg=APRI_D, bgc=APRI_T, pad=(20, 8))
    txt(d, (116, 926), "동료 원장님께 소개해 주시면", sans(34), WHITE, bold=1)
    txt(d, (116, 980), "원장 추천 리워드로 혜택을 드립니다", sans(34), (255, 214, 194), bold=1)
    txt(d, (116, 1058), "직접 소개해 주신 원장님 기준으로 안내드리며", sans(24), (206, 218, 210))
    txt(d, (116, 1098), "자세한 조건은 상담 시 말씀드립니다", sans(24), (206, 218, 210))
    txt(d, (116, 1150), "소개받은 원장님은 샘플 결제 엑셀 1건 무료 체험부터", sans(23), (176, 200, 186))

    pill_box(d, (W / 2 - 150, 1290), "무료 체험 · 샘플 결제 엑셀 1건", sans(24), fg=SAGE_D, bgc=SAGE_T,
             pad=(24, 9))
    return img


# ---------------- scene 8 — 상담 엔드카드
def sc8(img, d, lt, dur, seg, tl):
    a = ease(lt / 0.4)
    dy = int((1 - a) * 26)
    box = [66, 340 + dy, W - 66, 1300 + dy]
    panel_shadow(img, box, 40, alpha=52, off=8)
    d.rounded_rectangle(box, 40, fill=CHAR)
    heart(d, W / 2 - 30, 404 + dy, 60, fill=CREAM)
    txt(d, (W / 2, 496 + dy), "보이스바우처", serif(94), WHITE, anchor="ma", bold=1)
    txt(d, (W / 2, 626 + dy), "VOICEVOUCHER", sans(24), (150, 178, 164), anchor="ma", tracking=10)
    pill_box(d, (W / 2 - 160, 692 + dy), "현직 원장 제작 · 추천", sans(25), fg=APRI_D, bgc=APRI_T,
             pad=(26, 10))
    txt(d, (W / 2, 790 + dy), "무료 체험 · 결제 엑셀 1건", sans(36), (255, 214, 194), anchor="ma", bold=1)
    txt(d, (W / 2, 846 + dy), "3일 내 한 달치 완성본을 만들어 드립니다", sans(27), (214, 228, 222),
        anchor="ma")
    d.line([(W / 2 - 150, 906 + dy), (W / 2 + 150, 906 + dy)], fill=(74, 96, 88), width=2)
    txt(d, (W / 2, 928 + dy), "일시불 단일 패키지 · 월 구독 없음", sans(24), (206, 218, 210), anchor="ma")
    txt(d, (W / 2, 966 + dy), "원장 추천 리워드 운영 · 조건은 상담 후 안내", sans(24), (206, 218, 210),
        anchor="ma")
    txt(d, (W / 2, 1034 + dy), "지금 화면에서 직접 눌러보세요", sans(26), WHITE, anchor="ma", bold=1)
    txt(d, (W / 2, 1094 + dy), "blueloveve-a11y.github.io/pickle-muse-bridge", sans(22), (232, 241, 233),
        anchor="ma")
    txt(d, (W / 2, 1130 + dy), "/promo/voicevoucher", sans(22), (232, 241, 233), anchor="ma")
    txt(d, (W / 2, 1212 + dy), "도입 조건은 상담 후 안내드립니다", sans(23), (176, 200, 186), anchor="ma")
    return img


SCENES = {"sc1": sc1, "sc2": sc2, "sc3": sc3, "sc4": sc4, "sc5": sc5,
          "sc6": sc6, "sc7": sc7, "sc8": sc8}


def scene_first_start(tl, scene_key):
    for s in tl["segments"]:
        if s["scene"] == scene_key:
            return s["start"]
    return 0.0


def render_frame(t, tl):
    img = BG.copy()
    d = ImageDraw.Draw(img)
    segs = tl["segments"]
    total = tl["duration"]
    idx = 0
    for i, sg in enumerate(segs):
        if t >= sg["start"] - 0.25:
            idx = i
    s = segs[idx]
    scene_start = scene_first_start(tl, s["scene"])
    lt_scene = max(0.0, t - scene_start)
    header(d)
    SCENES[s["scene"]](img, d, lt_scene, s["dur"], s, tl)
    d = ImageDraw.Draw(img)
    progress_bar(d, t, total)
    # 자막 (세그먼트 기준 페이드)
    lt = t - s["start"] + 0.25
    cap_a = clamp01((lt - 0.02) / 0.22) * clamp01((s["dur"] + 0.25 - lt) / 0.22)
    img = caption(img, s["cap"], cap_a)
    # 컷 전환 (크림 페이드)
    fi = clamp01(lt / 0.20)
    fo = clamp01((s["dur"] + 0.25 - lt) / 0.20) if idx < len(segs) - 1 else 1.0
    k = max(1 - fi, 1 - fo)
    if total - t < 0.5:
        k = max(k, 1 - (total - t) / 0.5)
    return fade(img, k * 0.9)


def stage_video():
    tl = json.load(open(os.path.join(BASE, "timeline_vv_v2.json")))
    total = tl["duration"]
    nframes = int(math.ceil(total * FPS))
    mp4 = os.path.join(OUT, "voicevoucher-promo-30s-v2.mp4")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", os.path.join(WORK, "mix_v2_norm.wav"),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
           "-movflags", "+faststart", mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    for i in range(nframes):
        im = render_frame(i / FPS, tl)
        p.stdin.write(im.tobytes())
        if i % 150 == 0:
            print("frame", i, "/", nframes, flush=True)
    p.stdin.close()
    err = p.stderr.read().decode()
    p.wait()
    if p.returncode:
        raise SystemExit(err[-1200:])
    print("saved", mp4, os.path.getsize(mp4) // 1024, "KB")

    small = os.path.join(OUT, "voicevoucher-promo-30s-v2-mobile.mp4")
    r = run(["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y", "-i", mp4,
             "-vf", "scale=720:1280:flags=lanczos", "-r", str(FPS),
             "-c:v", "libx264", "-preset", "slow", "-crf", "25",
             "-maxrate", "1300k", "-bufsize", "2600k", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", small])
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
    print("saved", small, os.path.getsize(small) // 1024, "KB")


def main():
    global BG
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage == "audio":
        stage_audio()
    elif stage == "video":
        BG = base_bg()
        stage_video()
    elif stage == "still":
        BG = base_bg()
        tl = json.load(open(os.path.join(BASE, "timeline_vv_v2.json")))
        for ts in sys.argv[2:]:
            im = render_frame(float(ts), tl)
            p = os.path.join(WORK, f"still_v2_{ts.replace('.', '_')}.png")
            im.save(p)
            print(p)
    else:
        stage_audio()
        BG = base_bg()
        stage_video()


if __name__ == "__main__":
    main()
