# CapCut Swoosh IN-animation (script copy)

`swoosh_in.py` = CapCut's "Swoosh" in-animation, measured frame by frame from a CapCut preview recording.
Works on any video and any resolution; all values are relative to the clip's size.

```
python3 swoosh_in.py in.mp4 out.mp4                 # anim at the start, 0.5 s (CapCut default)
python3 swoosh_in.py in.mp4 out.mp4 --at 3.2        # clip starts at 3.2 s in the video
python3 swoosh_in.py in.mp4 out.mp4 --dur 0.8       # longer anim (curve time-scaled)
python3 swoosh_in.py in.mp4 out.mp4 --box full      # animate the whole frame (default auto = skip baked black bars)
```
In your own renderer: `from swoosh_in import apply; frame = apply(frame, t_since_clip_start)`.

What it does (0.5 s):
- the clip starts 46 % of its height lower and slides up into place (fast ease-out, done by ~0.3 s), the gap is the clip mirrored
- vertical motion blur, sigma 14 % of the clip's height at t=0, gone by 0.3 s, plus a small horizontal blur
- brightness flash x1.87 (clipped to white) that fades back to x1.0 over the full 0.5 s

`compare_capcut_vs_script.mp4`: left CapCut, right this script; real speed, then 4x slow-mo.
Per-frame error vs CapCut during the anim (12 on 0-255) is below the error between CapCut's preview and the untouched clip at rest (13), so what's left is CapCut's preview softness.
