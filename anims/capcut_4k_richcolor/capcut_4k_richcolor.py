#!/usr/bin/env python3
"""CapCut "4K" + "Rich Color" filters (both at 100), stacked like in the CapCut timeline, as ONE fast filter.

Measured 1:1 from a CapCut preview recording against the original video:
  * 4K  = strong sharpening that grows with detail frequency (x1.1 on big shapes -> x4 on the finest detail),
          on luma and colour, as two unsharp passes (3x3 + 5x5 at 1080 px width, scaled for other sizes)
  * Rich Color = 3D colour LUT (capcut_4k_richcolor.cube, 33^3): saturation +~60 %, contrast +~18 %, slightly
          brighter mids, stronger reds / greens / blues, black and white points kept
  Result vs CapCut on the test video: mean 116.4 vs 116.2, saturation 54.7 vs 54.7, contrast 67.0 vs 67.4,
  detail energy per frequency band within 0.97 - 1.07.

It does not re-render anything: it is one ffmpeg filter string, so drop it into the export/encode you already run
(the final -14 LUFS export) and it costs only the filter time, about 25 ms per 1080x1920 frame on 4 threads.

usage
  python3 capcut_4k_richcolor.py in.mp4 out.mp4            # filter + encode (audio copied)
  python3 capcut_4k_richcolor.py --vf in.mp4               # print the -vf string for that video's size
  in your own ffmpeg:  ffmpeg -i in.mp4 -vf "<that string>" ...
python:  from capcut_4k_richcolor import vf_for;  vf_for(width, height)
Needs: ffmpeg (with lut3d + unsharp, any normal build).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CUBE = os.path.join(HERE, 'capcut_4k_richcolor.cube')

def _odd(x): x = max(3, int(round(x))); return x if x % 2 else x + 1

def vf_for(w, h, cube=CUBE):
    """ffmpeg filter string. Sharpen radius is measured at 1080 px (short side) and scales with the frame."""
    k = min(w, h) / 1080.0
    a, b = _odd(3 * k), _odd(5 * k)
    a = min(a, 23); b = min(b, 23)
    c = cube.replace('\\', '/').replace(':', '\\:').replace("'", "\\'")
    return (f"unsharp={a}:{a}:1.2:{a}:{a}:1.2,unsharp={b}:{b}:4.2:{b}:{b}:4.2,"
            f"lut3d=file='{c}':interp=tetrahedral")

def size(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().split(',')
    return int(r[0]), int(r[1])

def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--vf':
        print(vf_for(*size(sys.argv[2]))); return
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    inp, out = sys.argv[1], sys.argv[2]
    vf = vf_for(*size(inp))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-filter_threads', '4', '-i', inp, '-vf', vf,
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', out], check=True)
    print('done', out)

if __name__ == '__main__':
    main()
