# Chunked render: a full-length render of these comps kills the frame server; 150-frame ranges render fine.
# Each chunk = h264 (veryfast crf 10) + PCM audio in mkv, so chunks join sample-exact.
cd /home/user/ref-texts
B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
export TMPDIR=/dev/shm/rtmp
R="npx remotion render /home/user/rbundle/xs"
O="--browser-executable=$B --codec=h264-mkv --x264-preset=veryfast --crf=10 --offthreadvideo-cache-size-in-bytes=4000000000 --jpeg-quality=90 --log=error --timeout=120000 --offthreadvideo-threads=8"
for n in ${JX:-1 2 3 4}; do
  st=$(date +%s); W=/dev/shm/jxc$n; rm -rf $W; mkdir -p $W
  N=$(python3 -c "import json;print(json.load(open('src/xs/jx$n.json'))['frames'])")
  i=0; ok=1
  for ((a=0; a<N; a+=150)); do
    b=$(( a+149 < N-1 ? a+149 : N-1 )); f=$W/c$(printf %02d $i).mkv
    $R XS-jx$n $f $O --concurrency=4 --frames=$a-$b > $W/log$i.txt 2>&1 || $R XS-jx$n $f $O --concurrency=1 --frames=$a-$b > $W/logb$i.txt 2>&1 || { echo "jx$n chunk $a-$b FAILED"; ok=0; }
    echo "file '$f'" >> $W/list.txt; i=$((i+1))
  done
  [ $ok = 1 ] || continue
  ffmpeg -v error -y -f concat -safe 0 -i $W/list.txt -c copy $W/raw.mkv
  tools/export.sh $W/raw.mkv $W/exp.mp4 >/dev/null
  ffmpeg -v error -y -i $W/exp.mp4 -vf crop=1080:1440:0:240 -r 30 -c:v libx264 -preset medium -b:v 12M -maxrate 15M -bufsize 24M -pix_fmt yuv420p -c:a copy -movflags +faststart out/jx/jx$n.mp4
  echo "jx$n $(( $(date +%s)-st ))s $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/jx/jx$n.mp4)s $(ffmpeg -i out/jx/jx$n.mp4 -af ebur128 -f null - 2>&1 | grep -A1 Integrated | grep -o 'I:.*LUFS')"
done
echo ALLDONE
