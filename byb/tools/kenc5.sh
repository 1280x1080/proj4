enc(){ ffmpeg -v error -y -filter_threads 4 -i "$1" -vf "unsharp=3:3:1.2:3:3:1.2,unsharp=5:5:4.2:5:5:4.2,lut3d=file='/home/user/proj4/anims/capcut_4k_richcolor/capcut_4k_richcolor.cube':interp=tetrahedral" -c:v libx264 -preset fast -crf 12 -g 24 -keyint_min 24 -sc_threshold 0 -pix_fmt yuv420p -c:a copy /dev/shm/k/$2.mp4 && echo $2; }
enc "res/byb_src/TREVORS NBA GOAT .mp4" goat_f
enc "res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4" redeem_f
echo KDONE
