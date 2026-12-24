# S.mkv = slow-mo of the fake-out: picture of B from 204.63 at 0.3x, sound of B at normal speed from 203.93. S time 1.0 = B 204.93. usage: bash slow.sh HQ_DIR
ffmpeg -v error -y -ss 204.63 -t 0.95 -i "$1/B.mkv" -ss 203.93 -t 3.0 -i "$1/B.mkv" -filter_complex "[0:v]setpts=(PTS-STARTPTS)/0.3,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none[v]" -map "[v]" -map 1:a -t 3.0 -c:v libx264 -preset veryfast -crf 10 -g 30 -pix_fmt yuv420p -c:a pcm_s16le "$1/S.mkv"
# X.mkv = the ending: M from 48.0, next sentence ("Yo, Cody...") muted from 52.45 so the handshake plays without words. X time = M time - 48
ffmpeg -v error -y -ss 48 -t 6 -i "$1/M.mkv" -af "afade=t=out:st=4.41:d=0.04" -c:v libx264 -preset veryfast -crf 10 -g 30 -pix_fmt yuv420p -c:a pcm_s16le "$1/X.mkv"
