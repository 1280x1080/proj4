cd /home/user/ref-texts
for n in $JX; do python3 tools/xs/build_xsf.py tools/xs/projects/cr$n.py >/dev/null 2>&1 || echo "BUILD FAIL $n"
 for f in public/xs/cr${n}_g/*.mp4; do t=/dev/shm/rk_${n}_$(basename $f); ffmpeg -v error -y -i $f -c:v libx264 -preset fast -crf 12 -bf 0 -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -an $t && mv $t $f; done
 python3 tools/xs/crop_zoom_clips.py cr$n | tail -1; done
npx remotion bundle src/index.ts --public-dir /dev/shm/emptypub --out-dir /home/user/rbundle/xs >/dev/null 2>&1; rm -rf /home/user/rbundle/xs/public; ln -sfn /home/user/ref-texts/public /home/user/rbundle/xs/public
bash /tmp/claude-0/s/873993270388/scratchpad/crq.sh
