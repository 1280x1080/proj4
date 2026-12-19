# CapCut 4K + Rich Color, replicated as one filter

`capcut_4k_richcolor.py` applies the two CapCut filters you had stacked ("4K" and "Rich Color", both at intensity 100) as one ffmpeg filter. It works on any video size or resolution.

## What the filters do (measured against the original, frame by frame)

| | Original | CapCut | Script |
|---|---|---|---|
| Brightness (mean) | 110.1 | 116.2 | 116.4 |
| Saturation | 33.8 | 54.7 | 54.7 |
| Contrast | 56.5 | 67.4 | 67.0 |
| Channel means (R, G, B) | | 114.8 / 118.1 / 115.8 | 116.0 / 118.3 / 115.2 |

- **4K:** sharpening that rises with detail frequency: about x1.1 on big shapes, x1.5 on medium detail, x4 on the finest detail. It applies to light and colour. The script does this with two unsharp passes (3x3 at 1.2 and 5x5 at 4.2 for a 1080 px short side). The kernel sizes scale with the video size. Script detail per frequency band is 0.97 to 1.07 of CapCut.
- **Rich Color:** a 33x33x33 colour LUT (`capcut_4k_richcolor.cube`). It adds about +60% saturation and +18% contrast, makes the mids a bit brighter, makes reds, greens and blues stronger, and keeps black and white where they are.

## Usage
```bash
python3 capcut_4k_richcolor.py in.mp4 out.mp4
```
```bash
python3 capcut_4k_richcolor.py --vf in.mp4
```
The second command prints the `-vf` string for that video. Put it into the export you already run (for example the final -14 LUFS export), so the filter adds no extra encode pass.

## Speed
This is not a true overlay. Sharpening and colour depend on every pixel, so a picture laid on top cannot reproduce them. It is one light filter pass instead:
- the filter alone takes about 25 ms per 1080x1920 frame on 4 threads
- sharper detail also makes x264 work a bit harder
- on the 12.8 s 60 fps test, a filtered encode took 57 s and a plain encode 20 s
- for a 15 s 30 fps BYB that is about +20 s

## Comparison video
`compare_original_capcut_script.mp4` has two parts:
1. Original, CapCut and script side by side.
2. A 2x zoom at half speed, to show the sharpening.
