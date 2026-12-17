#!/bin/bash
# usage: vone.sh <prompt-file> <image> <out> [seconds]
# one generation attempt with long backoff on rate limiting
set -u
pf="$1"; img="$2"; out="$3"; dur="${4:-10}"
for i in 1 2 3 4 5 6; do
  res=$(videos "$(cat "$pf")" --image "$img" --duration "$dur" --aspect-ratio 16:9 --out "$out" 2>&1)
  if echo "$res" | grep -q '"ok": true'; then
    echo "OK $out"; echo "$res" | tail -2; exit 0
  fi
  echo "attempt $i failed: $(echo "$res" | tr '\n' ' ' | cut -c1-200)"
  sleep $(( 30 + i * 25 ))
done
echo "FAILED $out"; exit 1
