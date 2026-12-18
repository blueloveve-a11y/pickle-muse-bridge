#!/usr/bin/env python3
"""Mix instrumental bed + two Korean narration lines into a joined video.

usage: python3 mixone.py <join.mp4> <a.mp3> <b.mp3> <bed.mp3> <bed_offset_sec> <out.mp4> <out_mobile.mp4>

Bed is normalised to -27 LUFS, narration to -16 LUFS, the sum is normalised to -14 LUFS (TP <= -1.0 dBTP).
"""
import json, subprocess, sys, os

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
    join, a, b, bed, offset, out, mob = sys.argv[1:8]
    offset = float(offset)
    for f, limit in ((a, 9.7), (b, 9.5)):
        d = dur(f)
        print(f"narration {os.path.basename(f)}: {d:.2f}s (limit {limit}s)")
        if d > limit:
            print("  WARNING: narration too long for its half")

    bed_i, _ = measure(bed)
    bed_gain = BED_TARGET - bed_i
    ai, _ = measure(a)
    bi, _ = measure(b)
    ag = VOICE_TARGET - ai
    bg = VOICE_TARGET - bi
    print(f"bed {bed_i:.2f} -> {BED_TARGET} ({bed_gain:+.2f}dB) | a {ai:.2f} -> -16 ({ag:+.2f}dB) | b {bi:.2f} -> -16 ({bg:+.2f}dB)")

    wav = out + ".mix.wav"
    flt = (
        f"[1:a]atrim=start={offset}:duration={LEN},asetpts=PTS-STARTPTS,"
        f"volume={bed_gain:.2f}dB,afade=t=in:st=0:d=0.5,afade=t=out:st=19.2:d=0.7,"
        f"aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[b0];"
        f"[2:a]volume={ag:.2f}dB,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"adelay=600|600[a1];"
        f"[3:a]volume={bg:.2f}dB,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"adelay=10200|10200[a2];"
        f"[b0][a1][a2]amix=inputs=3:normalize=0:dropout_transition=0,"
        f"alimiter=limit=0.891:attack=5:release=50:level=false,aresample=48000[am]"
    )
    run(["ffmpeg", "-v", "error", "-y", "-i", join, "-i", bed, "-i", a, "-i", b,
         "-filter_complex", flt, "-map", "[am]", "-t", str(LEN), "-ar", "48000", "-ac", "2",
         "-c:a", "pcm_s16le", wav])
    mi, mtp = measure(wav)
    gain = FINAL - mi
    print(f"mix I={mi:.2f} TP={mtp:.2f} -> final gain {gain:+.2f}dB")
    run(["ffmpeg", "-v", "error", "-y", "-i", join, "-i", wav, "-map", "0:v", "-map", "1:a",
         "-af", f"volume={gain:.2f}dB,alimiter=limit=0.891:attack=5:release=50:level=false,aresample=48000",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", out])
    os.remove(wav)

    # second pass: nudge to -14.0 LUFS with true-peak headroom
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
         "-pix_fmt", "yuv420p", "-vf", "scale=1280:720", "-c:a", "aac", "-b:a", "96k",
         "-movflags", "+faststart", mob])
    for f in (out, mob):
        p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                            "-of", "csv=p=0", f], capture_output=True, text=True)
        i, tp = measure(f)
        print(f"{f}  dur,size={p.stdout.strip()}  I={i:.2f} LUFS TP={tp:.2f} dBTP")


if __name__ == "__main__":
    main()
