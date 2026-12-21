# CapCut aggressive pop-up (Swoosh IN 0.3 s + Fade OUT 0.6 s), script copy

`popup_punch.py` = the user's CapCut image pop-up, measured frame by frame from a CapCut preview recording
against the original bg video and the popup image. Works on any video and resolution; all values are relative to the popup box.

```
python3 popup_punch.py bg.mp4 popup.jpg out.mp4 --at 2.45                 # 1.0 s popup at 2.45 s + shock sfx
python3 popup_punch.py bg.mp4 popup.jpg out.mp4 --at 2.45 --dur 1.2       # longer hold (in/out stay 0.3/0.6)
python3 popup_punch.py bg.mp4 popup.jpg out.mp4 --at 2.45 --sfx none      # no sound
python3 popup_punch.py bg.mp4 popup.jpg out.mp4 --at 2.45 --box full      # cover the whole frame
```
In your own renderer: `from popup_punch import prepare, frame_at` (see the docstring).

What it does (1.0 s popup, as in the user's project):
- 0.0-0.3 s: Swoosh IN squeezed to 0.3 s. The popup starts 32 % of its height lower and snaps up, with the gap mirrored.
  It has a strong vertical motion blur (14 % of height) and a brightness flash x2.45 that settles to x1.0 by 0.28 s.
  It is fully opaque from the first frame. These are refitted keys, not the 0.5 s swoosh time-scaled; the fit is better.
- hold at 100 % (0.1 s)
- last 0.6 s: linear fade 1 -> 0, ending on the popup's last frame.
- The image is cover-fit into the box: scaled to fill, centre-cropped. `--box auto` = the bg's picture area, i.e. the 1:1 window y 420-1500.
- `shock sfx.mp3` starts on the popup's first frame. Its first loud hit lands ~0.1 s in, during the flash, same as the CapCut timeline.

Use it ONLY for pop-ups that still have their background (user rule). Cut-out / bg-removed pop-ups do not get this.

`compare_capcut_vs_script.mp4`: left CapCut, right this script. It plays at real speed twice (CapCut audio, then script audio), then 4x slow-mo.
Per-frame error vs CapCut: swoosh frames ~5-9 and fade ~9-10, on 0-255. The bg-only frames before the popup score 8-11
(preview softness), so the leftover is the preview itself. The one exception is the very first frame, which is off by a half-frame of timing (60 vs 30 fps).
