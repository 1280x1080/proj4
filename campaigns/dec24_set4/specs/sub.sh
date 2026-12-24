# c23b.mkv = the UFO part from 5:29 (time 0 = 329.0) with close-ups instead of the gallery view, because the gallery shows full names. Sound untouched. usage: bash sub.sh NICO_DIR
V="[0:v]fps=60,split=6[a][b][c][d][e][f];[a]trim=2.99:5.2233[A];[b]trim=11.2333:12.6667[B];[c]trim=5.6:7.3[C];[d]trim=14.3667:21.36[D];[e]trim=20.15:21.16[E];[f]trim=22.6333:28[F]"
P=""; for x in A B C D F; do P="$P;[$x]setpts=PTS-STARTPTS[${x}1]"; done
ffmpeg -v error -y -ss 320 -t 30 -i "$1/c23.mp4" -filter_complex "$V$P;[E]setpts=(PTS-STARTPTS)*1.2604,fps=60[E1];[A1][B1][C1][D1][E1][F1]concat=n=6:v=1:a=0[v];[0:a]atrim=9,asetpts=PTS-STARTPTS[s]" -map "[v]" -map "[s]" -c:v libx264 -preset veryfast -crf 12 -g 30 -pix_fmt yuv420p -c:a pcm_s16le "$1/c23b.mkv"
