cd /tmp/claude-0/s/873993270388/scratchpad
for n in r_k7; do st=$(date +%s); python3 bin/byb.py set7/$n.py /dev/shm/o7/$n.mp4 2>&1 | tail -1; rm -rf /dev/shm/o7/$n.mp4.parts /dev/shm/o7/$n.parts; echo "$n $(( $(date +%s)-st ))s $(ffprobe -v error -show_entries format=duration -of csv=p=0 /dev/shm/o7/$n.mp4) $(ffmpeg -i /dev/shm/o7/$n.mp4 -af ebur128 -f null - 2>&1 | grep -A1 'Integrated' | grep -o 'I:.*LUFS')"; done
for x in set7/tk set7/jr nico/specs/ct nico/specs/vz; do n=$(basename $x); bash qc.sh $x.py /dev/shm/o7/$n.mp4; rm -rf /dev/shm/o7/$n.mp4.parts; done
echo QDONE
