#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 글로벌 v16 — 영문 TTS 정리(무음 제거·배속) + 타임라인 자동 계산.

v10/v11 단일 결 표준을 영문판에 적용
- 배속은 1.18~1.24 범위로 고정 (생동감 있게, 숨 가쁘지 않게)
- 컷마다 1.8~2.5초 호흡 — `hold`(선택)로 무음 여운을 줄 수 있음
- 목표 길이 41.5초 (35~45초 표준의 한가운데)
"""
import json
import os
import subprocess
import wave


BASE = os.path.dirname(os.path.abspath(__file__))
TTS = os.path.join(BASE, "tts")
SR = 48000

FILTER = ("highpass=f=95,lowpass=f=13500,"
          "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,"
          "silenceremove=stop_periods=-1:stop_duration=0.055:stop_threshold=-42dB,"
          "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse")


def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


def proc(src, dst, tempo):
    af = FILTER + (f",atempo={tempo:.4f}" if abs(tempo - 1.0) > 1e-4 else "") + \
         ",loudnorm=I=-17:TP=-1.5:LRA=8"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
                    "-af", af, "-ar", str(SR), "-ac", "1", dst], check=True)
    return dur_of(dst)


def main():
    d = json.load(open(os.path.join(BASE, "script_v16.json")))
    meta, lines = d["meta"], d["lines"]

    # pass A — 무음 정리 + 중간 공백 압축만, 원속도
    base = {}
    for ln in lines:
        base[ln["id"]] = proc(os.path.join(TTS, ln["id"] + ".mp3"),
                              os.path.join(TTS, ln["id"] + "_raw.wav"), 1.0)
    sum_base = sum(base.values())

    gap = float(meta.get("gap", 0.05))
    tail = float(meta.get("tail", 1.55))
    target = float(meta.get("target_sec", 39.8))
    t_min, t_max = float(meta.get("tempo_min", 1.18)), float(meta.get("tempo_max", 1.24))
    holds = sum(float(ln.get("hold", 0.0)) for ln in lines)

    tempo = sum_base / max(0.1, target - gap * (len(lines) - 1) - tail - holds)
    tempo = min(t_max, max(t_min, tempo))

    # pass B — 실제 배속
    segs = []
    t = 0.0
    for i, ln in enumerate(lines):
        w = os.path.join(TTS, ln["id"] + ".wav")
        dur = proc(os.path.join(TTS, ln["id"] + ".mp3"), w, tempo)
        hold = float(ln.get("hold", 0.0))
        segs.append({"id": ln["id"], "sec": ln["sec"], "audio": os.path.relpath(w, BASE),
                     "start": round(t, 4), "dur": round(dur, 4), "hold": hold,
                     "span": round(dur + hold, 4),
                     "cap": ln["cap"], "line": i})
        t += dur + hold + gap
    total = round(t - gap + tail, 3)

    out = {"name": meta["name"], "tempo": round(tempo, 4), "gap": gap, "tail": tail,
           "duration": total, "segments": segs,
           "marks": {s["id"]: s["start"] for s in segs}}
    json.dump(out, open(os.path.join(BASE, "timeline_v16.json"), "w"), ensure_ascii=False, indent=1)

    print(f"tempo={tempo:.3f}  sum_base={sum_base:.2f}s  speech={sum(s['dur'] for s in segs):.2f}s  total={total:.2f}s")
    for s in segs:
        span = s["span"]
        flag = "" if 1.8 <= span + gap <= 2.5 else f"  <-- span {span + gap:.2f}s OUT OF 1.8~2.5"
        print(f"  {s['id']:10s} {s['sec']:8s} start={s['start']:6.2f} dur={s['dur']:5.2f} "
              f"hold={s['hold']:4.2f} span={span:5.2f} end={s['start'] + span:6.2f}{flag}")
    last = segs[-1]
    print(f"  endcard tail: {last['start'] + last['span']:.2f} -> {total:.2f} ({total - (last['start'] + last['span']):.2f}s)")


if __name__ == "__main__":
    main()
