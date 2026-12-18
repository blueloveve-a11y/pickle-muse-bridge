#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 단일 결 집중형 쇼츠 v11 — 효과음 큐 + BGM + VO 믹스 → wav

컷(Shot)마다 render.py의 build_shots()에서 cue로 지정한 효과음을 배치한다.
cue: (이름, 게인) 또는 (이름, 게인, 시작 오프셋초)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
import render as R

BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    R.init_bg()
    tl = R.load_timeline() if hasattr(R, "load_timeline") else None
    if tl is None:
        import json
        tl = json.load(open(os.path.join(BASE, "timeline_v11.json")))
    shots, total = R.build_shots(tl)

    events = []
    for sh in shots:
        for cue in (sh.cue or []):
            name, gain = cue[0], cue[1]
            off = cue[2] if len(cue) > 2 else 0.0
            events.append((getattr(A, name)(), sh.t0 + off, gain))

    out = os.path.join(BASE, "mix_v11.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v11.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
