#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v3 — 오디오 엔진 (영문 쇼츠).

BGM은 150BPM 비트를 직접 합성(컷 그리드와 정확히 맞추기 위해), 효과음도 전부 합성.
VO는 줄별 wav를 타임라인 위치에 배치하고, 그 구간만 BGM을 사이드체인 덕킹한다.
"""
import json
import os
import re
import subprocess
import wave

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
rng = np.random.default_rng(7)


# ------------------------------------------------------------------ utils
def t_axis(dur):
    return np.linspace(0, dur, int(SR * dur), endpoint=False)


def lowpass(x, cutoff, sr=SR):
    """one-pole lowpass"""
    a = np.exp(-2 * np.pi * cutoff / sr)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def highpass(x, cutoff, sr=SR):
    return x - lowpass(x, cutoff, sr)


def place(buf, sig, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf) or i < 0:
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[:j - i] * gain


def norm(x, peak=1.0):
    m = np.abs(x).max()
    return x if m < 1e-9 else x * (peak / m)


# ------------------------------------------------------------------ SFX
def boom(dur=0.55, peak=0.95):
    t = t_axis(dur)
    f = 150 * np.exp(-6.0 * t) + 38
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-5.2 * t)
    click = rng.normal(0, 1, len(t)) * np.exp(-120 * t) * 0.55
    return norm(body + click, peak).astype(np.float32)


def whoosh(dur=0.32, peak=0.5, up=True):
    n = int(SR * dur)
    t = np.linspace(0, 1, n, endpoint=False)
    noise = rng.normal(0, 1, n)
    hp = np.diff(noise, prepend=0.0)
    e = np.sin(np.pi * t) ** 1.4
    sig = hp * e
    # 스윕 느낌: 앞뒤로 밝기 변화
    return norm(sig, peak).astype(np.float32)


def click(dur=0.10, peak=0.7):
    """찰칵 — 카메라 셔터 느낌의 2연타 노이즈"""
    n = int(SR * dur)
    out = np.zeros(n, dtype=np.float32)
    for off, amp in ((0.0, 1.0), (0.035, 0.7)):
        i = int(off * SR)
        k = max(1, n - i)
        tt = np.arange(k) / SR
        out[i:i + k] += (rng.normal(0, 1, k) * np.exp(-90 * tt) * amp).astype(np.float32)
    return norm(out, peak)


def beep(dur=0.36, peak=0.42):
    """삐- 알람 (2연타)"""
    t = t_axis(dur)
    gate = (np.sin(2 * np.pi * 9.0 * t) > 0).astype(float)
    tone = np.sign(np.sin(2 * np.pi * 1720 * t)) * 0.5 + np.sin(2 * np.pi * 1720 * t) * 0.5
    return norm(tone * gate * np.clip((dur - t) / 0.06, 0, 1), peak).astype(np.float32)


def zap(dur=0.34, peak=0.5, f0=520, f1=1500):
    """띠용 — 위로 튀는 글라이드 + 비브라토"""
    t = t_axis(dur)
    f = f0 * (f1 / f0) ** (t / dur) + 18 * np.sin(2 * np.pi * 26 * t)
    sig = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return norm(sig * np.exp(-4.5 * t), peak).astype(np.float32)


def pop(dur=0.16, peak=0.55):
    t = t_axis(dur)
    f = 900 * np.exp(-14 * t) + 220
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-26 * t), peak).astype(np.float32)


def riser(dur=0.85, peak=0.34):
    n = int(SR * dur)
    t = np.linspace(0, 1, n, endpoint=False)
    noise = np.diff(rng.normal(0, 1, n), prepend=0.0)
    tone = np.sin(2 * np.pi * np.cumsum(220 + 1400 * t ** 2) / SR) * 0.3
    return norm((noise * 0.9 + tone) * t ** 2.1, peak).astype(np.float32)


def crash(dur=1.1, peak=0.30):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    noise = rng.normal(0, 1, n)
    return norm(highpass(noise, 4200) * np.exp(-3.4 * t), peak).astype(np.float32)


def stamp_hit(dur=0.75, peak=1.0):
    """도장 쾅 — boom + 금속 클릭 + 잔향"""
    t = t_axis(dur)
    body = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-5 * t) + 44) / SR) * np.exp(-4.0 * t)
    metal = (np.sin(2 * np.pi * 1180 * t) * 0.4 + np.sin(2 * np.pi * 1670 * t) * 0.3) * np.exp(-9 * t)
    click_ = rng.normal(0, 1, len(t)) * np.exp(-140 * t) * 0.6
    return norm(body + metal + click_, peak).astype(np.float32)


def typing(n_chars=14, peak=0.22, gap=0.055):
    total = gap * n_chars + 0.1
    out = np.zeros(int(SR * total), dtype=np.float32)
    for i in range(n_chars):
        place(out, click(0.05, 0.5 + 0.4 * rng.random()), i * gap)
    return norm(out, peak).astype(np.float32)


def shush(peak=0.28):
    """조용… 바람 소리"""
    n = int(SR * 1.2)
    t = np.linspace(0, 1, n, endpoint=False)
    return norm(lowpass(rng.normal(0, 1, n), 900) * np.sin(np.pi * t) ** 2, peak).astype(np.float32)


# ------------------------------------------------------------------ BGM
def synth_bass(f, dur, peak=0.9):
    t = t_axis(dur)
    sig = np.zeros_like(t)
    for h in range(1, 9):
        sig += (1.0 / h) * np.sin(2 * np.pi * f * h * t)
    e = np.minimum(1, t / 0.004) * np.exp(-3.2 * t)
    return norm(sig * e, peak).astype(np.float32)


def synth_stab(f, dur=0.30, peak=0.35):
    t = t_axis(dur)
    sig = np.zeros_like(t)
    for h, g in ((1, 1.0), (2, 0.5), (3, 0.35), (4, 0.22)):
        sig += g * np.sin(2 * np.pi * f * h * t)
    sig += rng.normal(0, 1, len(t)) * np.exp(-40 * t) * 0.2
    return norm(sig * np.exp(-7.0 * t), peak).astype(np.float32)


def make_bgm(dur, bpm=150.0, sections=()):
    """150BPM 4/4 그루브. sections = 섹션 시작 시각 목록(그 지점에 크래시+브레이크)."""
    n = int(SR * dur)
    buf = np.zeros(n, dtype=np.float32)
    beat = 60.0 / bpm
    sb = beat / 2.0          # 8분음
    s16 = beat / 4.0

    # 코드 진행 (Am - F - C - G) 저역
    roots = [55.0, 43.65, 65.41, 49.0]
    bar = beat * 4

    nbars = int(np.ceil(dur / bar)) + 1
    for b in range(nbars):
        t0 = b * bar
        root = roots[b % 4]
        # 베이스: 8분음 8개, 3·6번째는 옥타브 위
        for k in range(8):
            at = t0 + k * sb
            if at >= dur:
                break
            f = root * (2.0 if k in (3, 6) else 1.0)
            place(buf, synth_bass(f, sb * 0.92, 0.85), at)
        # 킥: 4분음 4개 (four-on-floor)
        for k in range(4):
            at = t0 + k * beat
            if at >= dur:
                break
            place(buf, boom(0.30, 0.95), at)
        # 스네어/클랩: 2·4박
        for k in (1, 3):
            at = t0 + k * beat
            if at >= dur:
                break
            place(buf, crash(0.20, 0.16) + 0.0, at)
            place(buf, click(0.07, 0.5), at)
        # 하이햇: 16분
        for k in range(16):
            at = t0 + k * s16
            if at >= dur:
                break
            g = 0.30 if k % 4 == 0 else (0.16 if k % 2 == 0 else 0.10)
            place(buf, click(0.035, g), at)
        # 신스 스탭: 마디 첫박·셋째박
        for k in (0, 2):
            at = t0 + k * beat
            if at >= dur:
                break
            place(buf, synth_stab(root * 4, 0.26, 0.22), at)

    # 섹션 경계: 앞 0.12초 비우고 크래시
    for s in sections:
        i0, i1 = int(max(0, s - 0.11) * SR), int(min(n, s - 0.012) * SR)
        if i1 > i0:
            buf[i0:i1] *= np.linspace(0.0, 1.0, i1 - i0) ** 0.5
        place(buf, crash(1.2, 0.34), s)

    # 전체 페이드
    fi = int(0.02 * SR)
    buf[:fi] *= np.linspace(0, 1, fi)
    fo = int(1.2 * SR)
    buf[-fo:] *= np.linspace(1, 0, fo) ** 1.3
    return buf


# ------------------------------------------------------------------ mix
def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def duck_env(n, spans, floor=0.30, ramp=0.09):
    env = np.ones(n, dtype=np.float32)
    for a, b in spans:
        i0, i1 = max(0, int((a - ramp) * SR)), min(n, int(a * SR))
        if i1 > i0:
            env[i0:i1] = np.minimum(env[i0:i1], np.linspace(1, floor, i1 - i0))
        i2, i3 = int(a * SR), min(n, int((b + 0.06) * SR))
        if i3 > i2:
            env[i2:i3] = np.minimum(env[i2:i3], floor)
        i4, i5 = i3, min(n, i3 + int(0.20 * SR))
        if i5 > i4:
            env[i4:i5] = np.minimum(env[i4:i5], np.linspace(floor, 1, i5 - i4))
    return env


def write_wav(path, buf):
    buf = np.clip(buf, -1, 1)
    with wave.open(path, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((buf * 32767).astype(np.int16).tobytes())


def normalize(src, dst, I=-14.5, TP=-1.2, LRA=9.0):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src,
                        "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p, re.S)
    if not m:
        raise RuntimeError("loudnorm measure failed: " + p[-400:])
    d = json.loads(m.group(0))
    f = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={d['input_i']}:"
         f"measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
         f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f,
                    "-ar", str(SR), "-ac", "1", dst], check=True)
    return dst


def build(timeline_path, sfx_events, out_wav):
    tl = json.load(open(timeline_path))
    dur = tl["duration"]
    n = int(dur * SR)

    # BGM
    secs = []
    prev = None
    for s in tl["segments"]:
        if s["sec"] != prev and prev is not None:
            secs.append(s["start"])
        prev = s["sec"]
    bgm = make_bgm(dur, 150.0, sections=secs)
    bgm = norm(bgm, 1.0) * 0.44

    # VO
    spans = []
    vo = np.zeros(n, dtype=np.float32)
    for s in tl["segments"]:
        a = decode(os.path.join(BASE, s["audio"]))
        a = a / max(1e-6, np.abs(a).max())
        place(vo, a, s["start"], 1.0)
        spans.append((s["start"], s["start"] + len(a) / SR))
    vo = norm(vo, 0.92)

    buf = bgm.copy()
    buf = buf * duck_env(n, spans, floor=0.26)
    buf += vo
    for sig, at, gain in sfx_events:
        place(buf, sig, at, gain)

    buf = buf * (0.93 / max(1e-6, np.abs(buf).max()))
    write_wav(out_wav, buf)
    return normalize(out_wav, out_wav.replace(".wav", "_norm.wav")), dur


if __name__ == "__main__":
    print("module")
