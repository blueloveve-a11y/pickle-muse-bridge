#!/usr/bin/env python3
"""Mix an instrumental bed + any number of narration segments into a joined video.

usage: python3 mixmulti.py <join.mp4> <bed.mp3> <bed_offset_sec> <out.mp4> <out_mobile.mp4> \
           <seg.mp3@offset_sec[@target_lufs]> [<seg2.mp3@offset_sec[@target_lufs]> ...]

Bed is normalised to -27 LUFS; each narration segment to -16 LUFS (default); the bed is
side-chain ducked under the narration; the sum is normalised to -14 LUFS (TP <= -1.0 dBTP).
"""
import json
import os
import subprocess
import sys

BED_TARGET = -27.0
VOICE_TARGET = -16.0
FINAL = -14.0
LEN = 19.9


def measure(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    s = p.stderr
    i = s.rfind("{")
    d = json.loads(s[i:s.rfind("}") + 1])
    return float(d["input_i"]), float(d["input_tp"])


def dur(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(p.stdout.strip())


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stderr[-2500:])
        sys.exit(1)


def main():
    join, bed, offset, out, mob = sys.argv[1:6]
    offset = float(offset)
    segs = []
    for spec in sys.argv[6:]:
        parts = spec.split("@")
        path = parts[0]
        off = float(parts[1])
        target = float(parts[2]) if len(parts) > 2 else VOICE_TARGET
        segs.append((path, off, target))

    for path, off, target in segs:
        d = dur(path)
        print(f"narration {os.path.basename(path)}: {d:.2f}s at {off:.2f}s (ends {off + d:.2f}s)")

    bed_i, _ = measure(bed)
    bed_gain = BED_TARGET - bed_i
    print(f"bed {bed_i:.2f} -> {BED_TARGET} ({bed_gain:+.2f} dB)")

    inputs = ["-i", join, "-i", bed]
    chains = []
    bed_in = "[1:a]atrim=start=%.3f:duration=%.2f,asetpts=PTS-STARTPTS,volume=%.2fdB," \
             "afade=t=in:st=0:d=0.5,afade=t=out:st=19.2:d=0.7," \
             "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[bed0]" % (offset, LEN, bed_gain)
    chains.append(bed_in)

    voice_labels = []
    for k, (path, off, target) in enumerate(segs):
        inputs += ["-i", path]
        vi, _ = measure(path)
        g = target - vi
        print(f"  voice {os.path.basename(path)}: {vi:.2f} -> {target:.2f} ({g:+.2f} dB)")
        idx = 2 + k
        ms = int(round(off * 1000))
        chains.append(
            "[%d:a]volume=%.2fdB,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            "adelay=%d|%d[v%d]" % (idx, g, ms, ms, k))
        voice_labels.append("[v%d]" % k)

    if len(voice_labels) == 1:
        chains.append("%samix=inputs=1:normalize=0:dropout_transition=0,apad=whole_dur=%.2f,atrim=duration=%.2f[vo]"
                      % (voice_labels[0], LEN, LEN))
    else:
        chains.append("%samix=inputs=%d:normalize=0:dropout_transition=0,apad=whole_dur=%.2f,atrim=duration=%.2f[vo]"
                      % ("".join(voice_labels), len(voice_labels), LEN, LEN))
    chains.append("[vo]asplit=2[sc][vmix]")
    chains.append("[bed0][sc]sidechaincompress=threshold=0.02:ratio=4:attack=20:release=350:makeup=1[bedduck]")
    chains.append("[bedduck][vmix]amix=inputs=2:normalize=0:dropout_transition=0,"
                  "alimiter=limit=0.891:attack=5:release=50:level=false,aresample=48000[am]")
    flt = ";".join(chains)

    wav = out + ".mix.wav"
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", flt, "-map", "[am]",
         "-t", str(LEN), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", wav])
    mi, mtp = measure(wav)
    gain = FINAL - mi
    print(f"mix I={mi:.2f} TP={mtp:.2f} -> final gain {gain:+.2f} dB")
    run(["ffmpeg", "-v", "error", "-y", "-i", join, "-i", wav, "-map", "0:v", "-map", "1:a",
         "-af", f"volume={gain:.2f}dB,alimiter=limit=0.891:attack=5:release=50:level=false,aresample=48000",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", out])
    os.remove(wav)

    for _ in range(3):
        i, tp = measure(out)
        delta = FINAL - i
        if abs(delta) < 0.25 and tp < -0.9:
            print(f"  final I={i:.2f} TP={tp:.2f} OK")
            break
        lim = 0.708 if tp > -0.9 else 0.794
        tmp = out + ".tune.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-i", out, "-map", "0:v", "-map", "0:a",
             "-af", f"volume={delta:.2f}dB,alimiter=limit={lim}:attack=5:release=80:level=false,aresample=48000",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", tmp])
        os.replace(tmp, out)
        i2, tp2 = measure(out)
        print(f"  tune {i:.2f}->{i2:.2f} LUFS, TP {tp:.2f}->{tp2:.2f}")

    run(["ffmpeg", "-v", "error", "-y", "-i", out, "-c:v", "libx264", "-crf", "26", "-preset", "medium",
         "-pix_fmt", "yuv420p", "-vf", "scale=1280:720",
         "-af", "volume=0.45dB,alimiter=limit=0.724:attack=5:release=80:level=false,aresample=48000",
         "-c:a", "aac", "-b:a", "96k", "-ar", "48000",
         "-movflags", "+faststart", mob])
    for f in (out, mob):
        p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                            "-of", "csv=p=0", f], capture_output=True, text=True)
        i, tp = measure(f)
        print(f"{f}  dur,size={p.stdout.strip()}  I={i:.2f} LUFS TP={tp:.2f} dBTP")


if __name__ == "__main__":
    main()
