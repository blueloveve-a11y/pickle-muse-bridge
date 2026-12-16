#!/bin/bash
# usage: join.sh <a.mp4> <b.mp4> <out.mp4>
set -e
a="$1"; b="$2"; out="$3"
# xfade/acrossfade length 0.25s so the join is invisible and the audio clicks away
off=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$a" | awk '{printf "%.4f", $1-0.25}')
ffmpeg -v error -y -i "$a" -i "$b" -filter_complex \
"[0:v]fps=24,scale=1280:720,setsar=1,format=yuv420p[v0];\
[1:v]fps=24,scale=1280:720,setsar=1,format=yuv420p[v1];\
[v0][v1]xfade=transition=fade:duration=0.25:offset=${off}[v];\
[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];\
[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];\
[a0][a1]acrossfade=d=0.25:c1=tri:c2=tri[a]" \
-map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
-c:a aac -b:a 160k -ar 48000 -movflags +faststart "$out"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out" | sed "s|^|$out  dur,size= |"
