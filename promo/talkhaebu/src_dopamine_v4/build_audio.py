#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""톡해부 B급 도파민 쇼츠 v4 (회사 단톡방 빌런) — 효과음 큐 + BGM + VO 믹스 → wav"""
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
    7: [("zap", 0.60)],
    8: [("pop", 0.55)],
    9: [("whoosh", 0.90)],
    10: [("shush", 0.85)],
    11: [("zap", 0.80), ("pop", 0.55)],
    12: [("stamp_hit", 1.00), ("crash", 0.35)],
    13: [("beep", 0.50)],
    14: [("zap", 0.80)],
    15: [("pop", 0.75), ("typing", 0.35)],
    16: [("whoosh", 0.90)],
    17: [("pop", 0.75)],
    18: [("zap", 0.60)],
    19: [("shush", 0.80)],
    20: [("zap", 0.80), ("crash", 0.32)],
    21: [("stamp_hit", 1.00)],
    22: [("pop", 0.70)],
    23: [("whoosh", 0.85)],
    24: [("beep", 0.55)],
    25: [("pop", 0.70)],
    26: [("shush", 0.70)],
    27: [("zap", 0.80)],
    28: [("whoosh", 0.85)],
    29: [("zap", 0.80), ("crash", 0.32)],
    30: [("stamp_hit", 0.95)],
    31: [("boom", 1.00), ("riser", 0.40)],
    32: [("stamp_hit", 0.85)],
    33: [("whoosh", 0.85)],
    34: [("stamp_hit", 0.95), ("crash", 0.30)],
    35: [("whoosh", 0.90)],
    36: [("pop", 0.60)],
    37: [("stamp_hit", 1.00), ("crash", 0.40)],
    38: [("whoosh", 0.95)],
    39: [("boom", 1.00), ("riser", 0.35)],
}

# 카톡 버블이 하나씩 뜨는 샷 — 작은 틱 추가
CHATTY = {4: 2, 6: 1, 8: 3, 11: 2, 15: 1, 22: 2, 25: 3}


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

    out = os.path.join(BASE, "mix_v4.wav")
    norm, dur = A.build(os.path.join(BASE, "timeline_v4.json"), events, out)
    print("audio", norm, round(dur, 2), "s,", len(events), "sfx")


if __name__ == "__main__":
    main()
