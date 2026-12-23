enc(){ ffmpeg -v error -y -i "$1" -c:v libx264 -preset fast -crf 12 -g $3 -keyint_min $3 -sc_threshold 0 -pix_fmt yuv420p -c:a copy /dev/shm/k/$2.mp4 && echo $2; }
enc "res/byb_src/GRANT CRACKS JOKE ON MILLS.mp4" mills 24
enc "res/byb_src/TREVOR TALKS ABOUT HIS AUTO .mp4" auto 24
enc "res/byb_src/10.20 GRANT GIFTS TREVOR TICKET.mp4" ticket 24
enc "res/byb_src/GRANT GIVES TREVOR THE TIGER WOODS SLAB .mp4" tiger 24
echo KDONE
