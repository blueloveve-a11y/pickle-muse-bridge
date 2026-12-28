#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TTS 후보 문장 길이 측정 (무음 제거 후 원속도 기준) → 1.22배속 예상 컷 길이."""
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
TEST = os.path.join(BASE, "tts_test")
os.makedirs(TEST, exist_ok=True)
FILTER = ("highpass=f=95,lowpass=f=13500,"
          "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,"
          "silenceremove=stop_periods=-1:stop_duration=0.055:stop_threshold=-42dB,"
          "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse")


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


def main():
    voice = sys.argv[1]
    tag = sys.argv[2]
    for i, text in enumerate(sys.argv[3:]):
        mp3 = os.path.join(TEST, f"{tag}_{i}.mp3")
        wav = os.path.join(TEST, f"{tag}_{i}.wav")
        r = subprocess.run(["speech", text, "--voice", voice, "--out", mp3],
                           capture_output=True, text=True, cwd="/workspace")
        if r.returncode != 0 or not os.path.exists(mp3):
            print("FAIL", i, text, r.stderr[-120:])
            continue
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", mp3,
                        "-af", FILTER, "-ar", "48000", "-ac", "1", wav], check=True)
        d = dur(wav)
        print(f"{tag}_{i}  base={d:.2f}  @1.20={d/1.20:.2f}  @1.22={d/1.22:.2f}  | {text}")


if __name__ == "__main__":
    main()
