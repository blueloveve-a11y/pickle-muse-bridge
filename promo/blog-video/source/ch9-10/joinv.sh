#!/bin/bash
# usage: joinv.sh <a.mp4> <b.mp4> <out.mp4>   video-only 0.25s xfade join (audio is rebuilt later)
set -e
a="$1"; b="$2"; out="$3"
off=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$a" | awk '{printf "%.4f", $1-0.25}')
ffmpeg -v error -y -i "$a" -i "$b" -filter_complex \
"[0:v]fps=24,scale=1280:720,setsar=1,format=yuv420p[v0];\
[1:v]fps=24,scale=1280:720,setsar=1,format=yuv420p[v1];\
[v0][v1]xfade=transition=fade:duration=0.25:offset=${off}[v]" \
-map "[v]" -an -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
-movflags +faststart "$out"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out" | sed "s|^|$out  dur,size= |"
