#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v7 — 효과음 큐 + BGM + VO 믹스 → wav

컷(Shot)마다 render.py의 build_shots()에서 cue로 지정한 효과음을 그 컷 시작에 배치한다.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
import render as R

BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    R.init_bg()
    R.load_reports()
    R.CHATBASE = R.build_chat_base()
    tl = R.load_timeline()
    shots, total = R.build_shots(tl)

    events = []
    for sh in shots:
        for name, gain in (sh.cue or [("pop", 0.7)]):
            events.append((getattr(A, name)(), sh.t0 + 0.01, gain))

    out = os.path.join(BASE, "mix_v9.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v9.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
