# ref-texts XS render notes (Speed Edit / deagzzz / Jynxzi, `XS-<name>` compositions)
Moved out of CLAUDE.md 2026-12-20. Read this before any XS build/render.

- Build: `python3 tools/xs/build_xsf.py tools/xs/projects/<name>.py` -> writes `src/xs/<name>.json` and `public/xs/<name>_g/*.mp4`.
- AFTER every build, re-key `public/xs/<name>_g/*.mp4` (rule 4). The builder writes clips with ONE keyframe;
  without re-keying, Remotion's compositor crashes (`write ECANCELED` / "disk space is low") on freeze/slow-mo endings.
- Bundle: `npx remotion bundle src/index.ts --public-dir /dev/shm/emptypub --out-dir /home/user/rbundle/xs`
  then `ln -sfn /home/user/ref-texts/public /home/user/rbundle/xs/public`.
- Render: `RENDER_BUNDLE=/home/user/rbundle/xs RENDER_CONCURRENCY=4 RENDER_EXTRA="--timeout=120000 --offthreadvideo-threads=8" tools/render.sh XS-<name> out.mp4`
  (render.sh: veryfast crf 10 in-between, then export.sh -14 LUFS), then crop 3:4 `crop=1080:1440:0:240`, `-r 30`.
- deagend / vipfx shake endings draw the clip 9x (TileMirror) per frame: ALWAYS pass `--offthreadvideo-threads=8`,
  otherwise the frame server falls behind and the render dies with `write ECANCELED` (tested 2026-12-08: 8 threads = no crash, 4 workers).
- REAL cause of those crashes (found 2026-12-08, RAM hit 15.2/15 GB): full-screen facecam endings zoom the 2560x1440 clip 3.65x,
  so each of the 9 mirror copies is a ~9300x5300 px layer. AFTER build (+ re-key), ALWAYS run
  `python3 tools/xs/crop_zoom_clips.py <name>`: crops every zoomed clip (s > 2) to the on-screen area (same pixels on screen,
  ~16x smaller layers) and writes it with a keyframe every second.
- Don't run builds / tests next to a render when RAM is tight; check `free -m` if a render dies.
- Jynxzi 1080p edits (2026-12-13): `Failed to fetch .../proxy?src=..._g/NN.mp4` / `write ECANCELED` / `CancelledError loading image`:
  (1) a MISSING iOS emoji png (only codes in `public/xs/ios/` exist; check every code before building), (2) PZ() requests the
  same frame ~15x (dropped it), (3) a full-length render still killed the frame server, while 150-frame ranges render fine ->
  render in 150-frame chunks as h264-mkv (PCM audio), concat, then export.sh (`jynxzi/tools/render_chunked.sh`).
  Always `TMPDIR=/dev/shm/rtmp`. Ending zoom must stay tight (s>2 so crop_zoom_clips crops it), or the 9 mirror copies choke.
- If a render still dies with `Failed to fetch .../proxy?src=..._g/NN.mp4` at concurrency 4 (seen 2026-12-08 on sp1's
  ending, RAM fine), re-render at `RENDER_CONCURRENCY=3` (the ending alone renders fine at 2).
