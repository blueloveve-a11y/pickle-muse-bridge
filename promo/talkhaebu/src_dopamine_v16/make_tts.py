#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""script_v16.json의 각 줄을 speech로 생성한다(이미 있으면 건너뜀)."""
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
TTS = os.path.join(BASE, "tts")
d = json.load(open(os.path.join(BASE, "script_v16.json")))
voices = {"main": d["meta"]["voice_main"], "judge": d["meta"]["voice_judge"]}

os.makedirs(TTS, exist_ok=True)
only = sys.argv[1:] or [ln["id"] for ln in d["lines"]]
for ln in d["lines"]:
    if ln["id"] not in only:
        continue
    out = os.path.join(TTS, ln["id"] + ".mp3")
    if os.path.exists(out) and os.path.getsize(out) > 2000:
        print("skip", ln["id"])
        continue
    cmd = ["speech", ln["spoken"], "--voice", voices[ln["voice"]], "--out", out]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd="/workspace")
    print(ln["id"], r.returncode, r.stdout.strip()[-160:], r.stderr.strip()[-160:])
