#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v7 — TTS 정리(무음 완전 제거·배속) + 타임라인 자동 계산.

대본(script_v9.json)만 교체하면 컷 타이밍이 다시 계산된다.
"""
import json
import os
import subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
TTS = os.path.join(BASE, "tts")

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
                    "-af", af, "-ar", "48000", "-ac", "1", dst], check=True)
    return dur_of(dst)


def main():
    d = json.load(open(os.path.join(BASE, "script_v9.json")))
    meta, lines = d["meta"], d["lines"]

    # pass A — 무음 제거만, 원속도
    base = {}
    for ln in lines:
        base[ln["id"]] = proc(os.path.join(TTS, ln["id"] + ".mp3"),
                              os.path.join(TTS, ln["id"] + "_raw.wav"), 1.0)
    sum_base = sum(base.values())

    gap = 0.045          # 줄 사이 간격
    tail = 0.95          # 엔드카드
    target = 29.85       # 목표 총 길이 (24~30초 상한 근접)
    tempo = sum_base / max(0.1, target - gap * (len(lines) - 1) - tail)
    tempo = min(1.33, max(1.28, tempo))

    # pass B — 실제 배속
    segs = []
    t = 0.0
    for i, ln in enumerate(lines):
        w = os.path.join(TTS, ln["id"] + ".wav")
        dur = proc(os.path.join(TTS, ln["id"] + ".mp3"), w, tempo)
        segs.append({"id": ln["id"], "sec": ln["sec"], "audio": os.path.relpath(w, BASE),
                     "start": round(t, 4), "dur": round(dur, 4),
                     "cap": ln["cap"], "stamp": ln.get("stamp"), "line": i})
        t += dur + gap
    total = round(t - gap + tail, 3)

    out = {"name": meta["name"], "tempo": round(tempo, 4), "gap": gap,
           "duration": total, "segments": segs,
           "marks": {s["id"]: s["start"] for s in segs}}
    json.dump(out, open(os.path.join(BASE, "timeline_v9.json"), "w"), ensure_ascii=False, indent=1)

    print(f"tempo={tempo:.3f}  speech={sum(s['dur'] for s in segs):.2f}s  total={total:.2f}s")
    for s in segs:
        print(f"  {s['id']:6s} {s['sec']:6s} start={s['start']:6.2f} dur={s['dur']:5.2f} "
              f"end={s['start']+s['dur']:6.2f}")


if __name__ == "__main__":
    main()
