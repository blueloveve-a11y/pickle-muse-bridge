#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v31 QC — 최종 mp4에서 전 컷 프레임을 뽑아 컨택트 시트(2장)로 묶는다."""
import json, os, subprocess, sys
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
AS = os.path.dirname(BASE)
QC = os.path.join(BASE, "qc")
os.makedirs(QC, exist_ok=True)

def main():
    mp4 = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AS, "talkhaebu-roast-v31-naegamalhaetji.mp4")
    tl = json.load(open(os.path.join(BASE, "timeline_v31.json")))
    segs = tl["segments"]
    frames = []
    for i, s in enumerate(segs):
        # 시각: 컷 중반(발화가 다 올라온 지점)
        t = s["start"] + s["dur"] + max(0.0, min(s["hold"], 0.3)) - 0.06
        out = os.path.join(QC, f"v31_{i:02d}_{s['id']}.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4,
                        "-frames:v", "1", "-vf", "scale=540:-1", out], check=True)
        frames.append(out)
    # 2 sheets of 4 cols
    cols, rows = 4, 3
    for si in range(0, len(frames), cols * rows):
        chunk = frames[si:si + cols * rows]
        ims = [Image.open(p) for p in chunk]
        w, h = ims[0].size
        sheet = Image.new("RGB", (cols * w, rows * h), (10, 8, 14))
        for k, im in enumerate(ims):
            sheet.paste(im, ((k % cols) * w, (k // cols) * h))
        sp = os.path.join(QC, f"v31_contact_sheet_{si // (cols * rows) + 1}.png")
        sheet.save(sp)
        print(sp)

if __name__ == "__main__":
    main()
