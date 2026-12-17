#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v5 — 효과음 큐 + BGM + VO 믹스 → wav"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
import render as R

BASE = os.path.dirname(os.path.abspath(__file__))

# 샷 인덱스별 타격음 (0=훅 → 38=엔드카드)
CUE = {
    0: [("boom", 1.00), ("crash", 0.45)],
    1: [("whoosh", 0.90)],
    2: [("zap", 0.85)],
    3: [("pop", 0.80)],
    4: [("pop", 0.70), ("typing", 0.30)],
    5: [("whoosh", 0.90)],
    6: [("pop", 0.70)],
    7: [("zap", 0.60)],
    8: [("pop", 0.55)],
    9: [("whoosh", 0.90)],
    10: [("pop", 0.55)],
    11: [("shush", 0.85)],
    12: [("stamp_hit", 1.00), ("crash", 0.35)],
    13: [("pop", 0.70), ("typing", 0.30)],
    14: [("zap", 0.80)],
    15: [("pop", 0.75)],
    16: [("pop", 0.70)],
    17: [("shush", 0.80)],
    18: [("pop", 0.70), ("typing", 0.35)],
    19: [("zap", 0.60)],
    20: [("stamp_hit", 1.00), ("crash", 0.32)],
    21: [("pop", 0.70)],
    22: [("whoosh", 0.85)],
    23: [("pop", 0.70)],
    24: [("zap", 0.80)],
    25: [("shush", 0.80)],
    26: [("zap", 0.80), ("crash", 0.32)],
    27: [("pop", 0.70), ("typing", 0.35)],
    28: [("whoosh", 0.85)],
    29: [("stamp_hit", 0.95)],
    30: [("boom", 1.00), ("riser", 0.40)],
    31: [("stamp_hit", 0.85)],
    32: [("whoosh", 0.85)],
    33: [("zap", 0.80)],
    34: [("whoosh", 0.90)],
    35: [("pop", 0.60)],
    36: [("zap", 0.80), ("crash", 0.32)],
    37: [("whoosh", 0.95)],
    38: [("boom", 1.00), ("riser", 0.35)],
}

# 카톡 버블이 하나씩 뜨는 샷 — 작은 틱 추가
CHATTY = {4: 1, 6: 1, 8: 3, 13: 1, 18: 1, 23: 1, 27: 2}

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

    out = os.path.join(BASE, "mix_v5.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v5.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
