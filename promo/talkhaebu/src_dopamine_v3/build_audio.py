#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v3 — 효과음 큐 + BGM + VO 믹스 → wav"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
import render as R

BASE = os.path.dirname(os.path.abspath(__file__))

# 샷 인덱스별 타격음
CUE = {
    0: [("boom", 1.00), ("crash", 0.45)],
    1: [("click", 0.70)],
    2: [("zap", 0.85)],
    3: [("whoosh", 0.90)],
    4: [("pop", 0.80), ("typing", 0.30)],
    5: [("zap", 0.55)],
    6: [("whoosh", 0.90)],
    7: [("zap", 0.55)],
    8: [("whoosh", 0.85)],
    9: [("pop", 0.70)],
    10: [("beep", 0.45)],
    11: [("stamp_hit", 1.00), ("crash", 0.35)],
    12: [("beep", 0.70)],
    13: [("pop", 0.70)],
    14: [("shush", 0.85)],
    15: [("zap", 0.80), ("pop", 0.60)],
    16: [("whoosh", 0.90)],
    17: [("boom", 1.00)],
    18: [("stamp_hit", 1.00)],
    19: [("shush", 0.70)],
    20: [("pop", 0.45)],
    21: [("whoosh", 0.90)],
    22: [("stamp_hit", 0.95)],
    23: [("boom", 0.90)],
    24: [("pop", 0.70), ("typing", 0.35)],
    25: [("beep", 0.55)],
    26: [("pop", 0.55)],
    27: [("stamp_hit", 1.00)],
    28: [("whoosh", 0.95), ("crash", 0.30)],
    29: [("click", 0.80)],
    30: [("whoosh", 0.90)],
    31: [("boom", 1.00), ("riser", 0.40)],
    32: [("stamp_hit", 0.85), ("crash", 0.40)],
}

# 카톡 버블이 하나씩 뜨는 샷 (인덱스) — 작은 틱 추가
CHATTY = {4: 2, 6: 1, 9: 2, 10: 2, 15: 0, 24: 2, 25: 3}


def main():
    R.init_bg()
    R.load_reports()
    R.CHATBASE = R.build_chat_base()
    tl = R.load_timeline()
    shots, total = R.build_shots(tl)

    events = []
    for i, sh in enumerate(shots):
        for name, gain in CUE.get(i, []):
            sig = getattr(A, name)()
            events.append((sig, sh.t0, gain))
        n = CHATTY.get(i)
        if n:
            for k in range(1, n + 1):
                events.append((A.pop(0.12, 0.35), sh.t0 + 0.24 * k, 0.55))

    out = os.path.join(BASE, "mix_v3.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v3.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
