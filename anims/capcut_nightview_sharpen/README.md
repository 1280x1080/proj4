# CapCut Night-view Color + Sharpen Edges, replicated as one filter

CapCut settings it copies: filter **Night-view Color** 100, effect **Sharpen Edges** (Blur 0, Sharpen 25, Size 5, Range 100, Filters 0).

```bash
python3 capcut_nightview_sharpen.py in.mp4 out.mp4
python3 capcut_nightview_sharpen.py --vf in.mp4        # prints the -vf string for your own export (no extra encode)
```
Options: `--sharpen 25` (slider value, 0 = off), `--color 100` (0 = off). Python: `vf_for(width, height)` for ffmpeg, `apply(frame_bgr)` for one frame in an own renderer (camp.py: `FILTER = 'nightview'`).
Dark footage: lift the light first (gamma 1.3). Compressed stream footage: deblock first, the sharpening shows the squares.

## What CapCut does (measured on the preview recording against the original)
- Sharpen Edges runs first, on brightness only: pixel + 5 x (pixel - average of its 4 neighbours). One step = 1 px in the 496 px preview = 2.18 px at 1080.
  At 1080 the script uses 6.5, which gives the same detail at the same viewing size.
- Picture on black bars: the sharpening draws a thin bright line on the border, like CapCut. Run it on the finished canvas to get the line, on the clip before placing it to avoid it.
- Night-view Color runs after it: 33x33x33 LUT (`capcut_nightview.cube`). Teal darks, deep greens, more contrast, black stays black.
- Text and pop-ups go on top after the filter.

| average of 10 frames | Original | CapCut | Script |
|---|---|---|---|
| Brightness | 129.2 | 114.5 | 114.8 |
| Saturation | 45.8 | 59.2 | 57.0 |
| Contrast | 61.3 | 68.5 | 67.5 |
| Fine / medium detail | 1.9 / 8.1 | 6.1 / 14.5 | 5.2 / 14.0 |
| Mean difference to CapCut (0-255) | 19.2 | | 4.9 |

The recording alone differs by 1.7 to 2.8 between two playbacks of the same frame. Colours that never appear in the recording (bright yellow, magenta) are estimated.
A CapCut EXPORT was not checked: it may sharpen in 1 px steps of the export size, which looks finer than the preview. Speed: about 60 ms per 1080x1920 frame with encoding.
