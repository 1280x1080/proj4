enc(){ ffmpeg -v error -y -i "$1" -c:v libx264 -preset fast -crf 12 -g $3 -keyint_min $3 -sc_threshold 0 -pix_fmt yuv420p -c:a copy /dev/shm/k/$2.mp4 && echo $2; }
enc "res/byb_src/TREVORS NBA GOAT .mp4" goat 24
enc "res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4" redeem 24


echo KDONE
