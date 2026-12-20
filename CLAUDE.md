# Standing rules for this repo

## Rendering (ALWAYS, every video, every batch)
Follow `RENDER_OPTIMIZATION_PROMPT.txt` on every render, no exceptions (user 2026-12-08:
"always use the render optimization prompt from now on"). Also follow `RENDER_RULES.txt`.

Checklist before starting any render queue:
1. 30 fps draw + final file `-r 30`.
2. Overlap prep and render: prep video 1 -> start its render in the background -> prep video 2 while it renders.
   Still ONE linear render queue, one render at a time.
3. One generator / shared module per set (e.g. `fortnite/projects/sp_common.py`).
4. Keyframe every second on every source the renderer reads
   (`-c:v libx264 -preset fast -crf 12 -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p`).
5. Baked grain where the template has grain.
6. Remotion in-between file `--x264-preset veryfast --crf 10`; final encode unchanged.
7. `--concurrency=4`.
8. Render from a bundle kept on disk; re-bundle only when code changed.

### ref-texts (Speed Edit / deagzzz pipeline, `XS-<name>` compositions)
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

### BYB / casual python renderer (`byb/tools/byb.py`, scratch copy `bin/byb.py`) — same optimized render rules
- ALWAYS: 30 fps, 4 render workers (= concurrency 4), sources pre-encoded with a keyframe every second into
  `/dev/shm/k/` (`kenc3.sh`: libx264 fast crf 12 -g 24), one linear queue (`q<N>.sh`), final export -14 LUFS.
- A render of a 15 s BYB takes ~55 s. If it takes much longer, CHECK FIRST: `uptime` (a container restart wipes
  `/dev/shm` -> `/dev/shm/k/*.mp4` missing -> workers die and the audio ffmpeg hangs), `free -m`, `df -h /`.
  Rebuild `/dev/shm/k` and rerun; don't wait on a dead render.
- Every BYB must be 15+ seconds long (user 2026-12-20). Check the length before delivering.
- BYB look = CapCut "4K" + "Rich Color" filter, ALWAYS (user 2026-12-20): bake it into the keyframed sources
  (`/dev/shm/k/<name>_f.mp4`, kenc5.sh: `-vf "$(python3 anims/capcut_4k_richcolor/capcut_4k_richcolor.py --vf <src>)"`),
  so it costs no render time. Specs use `KSRC = '/dev/shm/k/<name>_f.mp4'`.
- Colour flashes = CapCut colour flash replica (`anims/capcut_color_flash`): `dict(k='flash', c='green'|'red', t=<hit>)`,
  t = the 80% frame; byb.py adds the synced sfx itself (green -> ding, red -> fah, first loud point on the 80% frame).
  Also use Swoosh IN at the start and Camera Flash (`k='cflash'`) on key cuts.

## Clip selection (ALWAYS, every Short / BYB / clipping campaign)
Follow `.claude/skills/funny-shorts-clip-selection/SKILL.md` (user 2026-12-20): scan the whole source, log 5+ candidates,
score each on the 20-point rubric, show the ranked table, then edit. The campaign's own workflow/template still decides HOW to edit.

## Captions (ALWAYS, every video sent)
Read `CAPTION_RULES.txt` before writing any title/description. Tags per client are there (BYB: `#TrevorLawrence #bbpulls26 #backyardbreaks #BBPulls #Whatnot`; Pop-Darts: @popdartsgame, "Get Popdarts for Christmas", `#PopDartsChristmas #ClipHouse`). Describe only what really happens in the clip.


## Delivery order (ALWAYS, every batch, user 2026-12-20)
Batch downloads come out in random order, so ALWAYS:
1. Copy the batch into `deliver/<batch>/` renamed `01 - <name>.mp4`, `02 - ...` (zero-padded, in send order).
2. Zip it (`zip -0`) and send the ONE zip with SendUserFile (`deliver/` is gitignored; videos stay committed in their project folders).
3. Paste titles + descriptions in the SAME numbered order (01, 02, ...), each as copyable code blocks, and write a
   numbered `CAPTIONS.md` inside `deliver/<batch>/` too.
