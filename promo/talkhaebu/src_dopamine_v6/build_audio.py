#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v6 — 효과음 큐 + BGM + VO 믹스 → wav"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
import render as R

BASE = os.path.dirname(os.path.abspath(__file__))

# 샷 인덱스별 타격음 (0=훅 → 39=엔드카드)
CUE = {
    0: [("boom", 1.00), ("crash", 0.45)],
    1: [("whoosh", 0.90)],
    2: [("zap", 0.85)],
    3: [("pop", 0.80)],
    4: [("pop", 0.70), ("typing", 0.30)],
    5: [("whoosh", 0.90)],
    6: [("pop", 0.70)],
    7: [("shush", 0.80)],
    8: [("pop", 0.70), ("typing", 0.30)],
    9: [("whoosh", 0.90)],
    10: [("pop", 0.70)],
    11: [("zap", 0.80)],
    12: [("stamp_hit", 1.00), ("crash", 0.35)],
    13: [("pop", 0.70)],
    14: [("zap", 0.80)],
    15: [("pop", 0.70), ("typing", 0.30)],
    16: [("shush", 0.80)],
    17: [("pop", 0.70), ("typing", 0.30)],
    18: [("zap", 0.80), ("crash", 0.32)],
    19: [("pop", 0.70), ("typing", 0.30)],
    20: [("zap", 0.80), ("crash", 0.32)],
    21: [("stamp_hit", 1.00), ("crash", 0.35)],
    22: [("pop", 0.70), ("typing", 0.30)],
    23: [("shush", 0.80)],
    24: [("pop", 0.70)],
    25: [("whoosh", 0.90)],
    26: [("pop", 0.70), ("typing", 0.30)],
    27: [("zap", 0.80)],
    28: [("pop", 0.70), ("typing", 0.30)],
    29: [("zap", 0.80), ("crash", 0.32)],
    30: [("stamp_hit", 0.95)],
    31: [("boom", 1.00), ("riser", 0.40)],
    32: [("stamp_hit", 0.85)],
    33: [("whoosh", 0.85)],
    34: [("zap", 0.80)],
    35: [("whoosh", 0.90)],
    36: [("pop", 0.60)],
    37: [("zap", 0.80), ("crash", 0.32)],
    38: [("whoosh", 0.95)],
    39: [("boom", 1.00), ("riser", 0.35)],
}

# 카톡 버블이 하나씩 뜨는 샷 — 작은 틱 추가
CHATTY = {8: 1, 15: 1, 17: 1, 19: 1, 22: 1, 26: 1, 28: 1}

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

    out = os.path.join(BASE, "mix_v6.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v6.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
