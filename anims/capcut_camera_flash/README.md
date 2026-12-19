# CapCut Camera Flash TRANSITION (script copy)

`camera_flash.py` = CapCut's "Camera Flash" transition (0.3 s), measured frame by frame from a CapCut preview recording,
with the `camera flash sfx.mp3` placed exactly like in the CapCut timeline (sfx clip trimmed to the transition area).

```
# many clips (any sizes / fps) -> one video, transition at every join
python3 camera_flash.py out.mp4 --clips a.mp4 b.mp4 c.mp4 --size 1080x1920 --fps 30
# parts of ONE video: transition centred on each cut time
python3 camera_flash.py out.mp4 --video in.mp4 --cuts 1.0 4.2 7.5
```
Options: `--dur 0.3` (CapCut default), `--sfx-db 0`, `--no-sfx`, `--box auto|full` (auto keeps baked-in black bars black, like CapCut).
In your own renderer: `from camera_flash import apply; frame = apply(frame, t_since_transition_start)`.

What it does:
- centred on the cut: 0.15 s on the outgoing clip + 0.15 s on the incoming clip, no overlap, both clips keep playing
- outgoing half: exposure flicker x1.8 x1.9 x1.3 x2.1 x2.9 x2.1 x2.8 x2.5 x0.9 x2.5 (one value per 1/60 s)
- incoming half: big flash x5.0 x6.4 x6.8 x6.0 x4.2 x1.6, then normal
- sfx starts at the transition start, plays 0.3 s of the file from 0.10 s in (its click peaks 0.08 s into the transition)

`compare_capcut_vs_script.mp4`: left CapCut, right this script (with the sfx), real speed then 4x slow-mo.
Mean frame brightness matches CapCut within 1 (0-255) on every frame of the transition.
