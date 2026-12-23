#!/bin/bash
# sheet.sh in.mp4 out.jpg fps cols
f=$1; o=$2; r=${3:-4}; c=${4:-10}
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); n=$(python3 -c "import math;print(math.ceil($d*$r))"); rows=$(( (n + c - 1) / c ))
ffmpeg -v error -y -i "$f" -vf "fps=$r,scale=200:356,drawtext=text='%{pts\:flt}':x=3:y=3:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.7,tile=${c}x${rows}" -frames:v 1 -q:v 4 "$o"
