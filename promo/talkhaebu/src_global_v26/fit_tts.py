#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""script_v26.json 줄별 TTS를 '최적 길이'로 고르는 도우미 (병렬 생성).

speech CLI는 같은 문장도 호출마다 말하는 속도가 조금씩 다르다(예: 같은 문장 4.3초/5.2초).
컷 호흡(1.8~2.5초)에 맞게 각 줄이 1.24배속에서 1.55~2.25초에 들어오도록,
몇 번 생성해 보고 목표(=2.10초 - hold)에 가장 가까운 테이크를 tts/{id}.mp3로 남긴다.

사용: python3 fit_tts.py sp2 ch1 sr1 ...   (인자 없으면 전체)
"""
import json
import os
import shutil
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.dirname(os.path.abspath(__file__))
TTS = os.path.join(BASE, "tts")
SR = 48000
FILTER = ("highpass=f=95,lowpass=f=13500,"
          "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,"
          "silenceremove=stop_periods=-1:stop_duration=0.055:stop_threshold=-42dB,"
          "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse")
ATEMPO = 1.24
BAND = (1.42, 2.15)  # at 1.24x
WORKERS = 6


def trimmed_dur(mp3_path):
    wav = mp3_path + ".trim.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", mp3_path,
                    "-af", FILTER, "-ar", str(SR), "-ac", "1", wav], check=True)
    with wave.open(wav) as f:
        n = f.getnframes()
    os.remove(wav)
    return n / SR / ATEMPO


def do_line(ln, voices, tmpdir):
    lid = ln["id"]
    hold = float(ln.get("hold", 0.0))
    target = max(1.30, 1.88 - hold)  # desired dur at 1.24x (v26: ~1.93s cuts)
    lo, hi = BAND
    if lid == "end":
        lo, hi, target = 0.5, 1.5, 0.8
    best = None
    for k in range(5):
        cand = os.path.join(tmpdir, f"{lid}_{k}.mp3")
        r = subprocess.run(["speech", ln["spoken"], "--voice", voices[ln["voice"]], "--out", cand],
                           capture_output=True, text=True, cwd="/workspace")
        if r.returncode != 0 or not os.path.exists(cand) or os.path.getsize(cand) < 1000:
            print("  speech error", lid, r.stdout[-120:], r.stderr[-120:], flush=True)
            continue
        dur = trimmed_dur(cand)
        inside = lo <= dur <= hi
        score = (0 if inside else 1, abs(dur - target))
        if best is None or score < best["score"]:
            best = {"score": score, "dur": dur, "path": cand}
        if inside and abs(dur - target) <= 0.12:
            break
    if best is None:
        print("FAIL", lid, flush=True)
        return
    shutil.copyfile(best["path"], os.path.join(TTS, lid + ".mp3"))
    print(f"{lid:9s} dur@1.24={best['dur']:.2f}s  hold={hold:.2f}  target={target:.2f}  "
          f"{'OK' if lo <= best['dur'] <= hi else 'OUT OF BAND'}", flush=True)


def main():
    d = json.load(open(os.path.join(BASE, "script_v26.json")))
    voices = {"main": d["meta"]["voice_main"], "judge": d["meta"]["voice_judge"]}
    os.makedirs(TTS, exist_ok=True)
    only = set(sys.argv[1:])
    lines = [ln for ln in d["lines"] if (not only or ln["id"] in only)]
    tmpdir = os.path.join(BASE, "tts_tmp")
    os.makedirs(tmpdir, exist_ok=True)
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        list(ex.map(lambda ln: do_line(ln, voices, tmpdir), lines))
    shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    main()
