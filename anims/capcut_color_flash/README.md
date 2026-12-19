# CapCut Color Flash (green.png / red.png), replicated 1:1

`color_flash.py` adds the CapCut colour flash to any video, at any resolution, aspect ratio or fps.

## What CapCut does (measured frame by frame from the recording)
- `green.png` is RGB (170, 247, 0) and `red.png` is RGB (255, 0, 0). The image sits on a track above the clip, normal blend, and is sized to the picture only, so baked-in black bars stay black.
- The opacity keyframes are linear: first frame 0%, second frame 80%, last frame 0%. The CapCut timeline runs at 60 fps, so the 80% key is 1/60 s after the overlay starts.
- Green lasts 0.50 s (30 frames) and red lasts 0.417 s (25 frames).
- Sfx sync rule: the first loudest moment of the sfx (the first point where it reaches 90% of its peak) lands on the 80% frame.
  - green → `ding sfx.mp3` (first loud point 0.145 s into the file)
  - red → `fahhh sfx.mp3` (first loud point 0.195 s into the file)

Measured opacity per frame vs the script:

| | 80% frame | +5 frames | +10 frames | +20 frames |
|---|---|---|---|---|
| green, CapCut | 0.798 | 0.635 | 0.472 | 0.195 |
| green, script | 0.798 | 0.628 | 0.457 | 0.171 |
| red, CapCut | 0.802 | 0.637 | 0.466 | 0.208 |
| red, script | 0.799 | 0.628 | 0.454 | 0.175 |

## Usage
```bash
python3 color_flash.py in.mp4 out.mp4 --flash 0.283:green --flash 2.417:red
```

`--flash START[:COLOR[:DUR[:SFX]]]`
- **START:** when the overlay starts, in seconds.
- **COLOR:** `green`, `red`, `#rrggbb`, or a png (its average colour is used).
- **DUR:** green defaults to 0.5, red to 0.417.
- **SFX:** `ding`, `fah`, `none` or a file path. Green defaults to ding and red to fah. Any sfx is aligned by its first loud point.

Options:
- `--sfx-db` sfx gain
- `--peak` peak opacity (default 0.8)
- `--box auto|full`
- `--sfx-shift` moves every sfx, in seconds (+ = later)

Python: `from color_flash import alpha, apply` then call `apply(frame_rgb, t_since_start, (r, g, b), dur, box)`.

`compare_capcut_vs_script.mp4` plays the comparison three times:
1. with CapCut's audio
2. with the script's audio
3. 4x slower, no audio
