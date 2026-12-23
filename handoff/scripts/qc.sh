cd /tmp/claude-0/s/873993270388/scratchpad
# usage: qc.sh SPECPATH OUTPATH
st=$(date +%s); rm -rf $2.parts; python3 bin/camp.py $1 $2 2>&1 | tail -1; echo "$(basename $2) $(( $(date +%s)-st ))s $(ffprobe -v error -show_entries format=duration -of csv=p=0 $2) $(ffmpeg -i $2 -af ebur128 -f null - 2>&1 | grep -A1 'Integrated' | grep -o 'I:.*LUFS')"
