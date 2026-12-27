#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 TTS 테이크 재뽑기 — 같은 문장을 여러 번 뽑아 1.22배속 길이가 목표 이하인 가장 짧은 테이크를 채택한다.

사용: python3 tune_tts.py            (기본 목표표 전체)
      python3 tune_tts.py p1_4 v5    (지정한 줄만)
"""
import json
import os
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from build_timeline import proc  # noqa: E402

TTS = os.path.join(BASE, "tts")

# 컷(발화+hold+전환) 1.8~2.6초 호흡을 맞추기 위한 1.22배속 발화 상한(초)
TARGETS = {
    "hook1": 2.25, "p1_1": 1.95, "p1_2": 1.80, "p1_3": 1.90, "p1_4": 2.40,
    "p2_1": 1.85, "p2_2": 1.70, "p2_3": 1.85, "p2_4": 2.10, "p3_1": 2.00,
    "p3_2": 1.65, "p3_3": 1.95, "p3_4": 2.05, "p3_5": 1.85, "v1": 1.95,
    "v2": 2.00, "v3": 1.85, "v4": 1.90, "v5": 2.20, "v6": 1.75, "end": 1.15,
}


def main():
    d = json.load(open(os.path.join(BASE, "script_v26.json"), encoding="utf-8"))
    voices = {"main": d["meta"]["voice_main"], "judge": d["meta"]["voice_judge"]}
    lines = {ln["id"]: ln for ln in d["lines"]}
    ids = sys.argv[1:] or list(TARGETS.keys())
    tries = int(os.environ.get("TRIES", "6"))
    for sid in ids:
        ln = lines[sid]
        tgt = TARGETS.get(sid, 2.4)
        best, best_path = 1e9, None
        for k in range(tries):
            tmp_mp3 = os.path.join(TTS, f"_{sid}_try.mp3")
            tmp_wav = os.path.join(TTS, f"_{sid}_try.wav")
            r = subprocess.run(["speech", ln["spoken"], "--voice", voices[ln["voice"]], "--out", tmp_mp3],
                               capture_output=True, text=True, cwd="/workspace")
            if r.returncode != 0 or not os.path.exists(tmp_mp3):
                print("  fail", sid, r.stderr[-120:])
                continue
            dur = proc(tmp_mp3, tmp_wav, 1.22)
            if dur < best:
                best = dur
                best_path = os.path.join(TTS, f"_{sid}_best.mp3")
                shutil.copyfile(tmp_mp3, best_path)
            print(f"  {sid} try{k + 1}: {dur:.2f}s (best {best:.2f}, target {tgt:.2f})", flush=True)
            if dur <= tgt:
                break
        if best_path:
            shutil.copyfile(best_path, os.path.join(TTS, sid + ".mp3"))
            print(f"{sid} -> {best:.2f}s 채택", flush=True)
        for p in (os.path.join(TTS, f"_{sid}_try.mp3"), os.path.join(TTS, f"_{sid}_try.wav"),
                  os.path.join(TTS, f"_{sid}_best.mp3")):
            if os.path.exists(p):
                os.remove(p)


if __name__ == "__main__":
    main()
