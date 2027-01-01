# HANDOFF: start here in a new session (written 2026-12-23)

Read `CLAUDE.md` first (all standing rules). This file is only: how to set the machine up, what exists, what is used, what is open.

## 1. Set up (once per machine)
```bash
python3 handoff/setup.py /path/to/private_pack.zip
```
- The user uploads `private_pack.zip` in chat (campaign links, fonts, small assets). It is NOT in the repo because **this repo is public**.
  Without it, run `python3 handoff/setup.py`; ask the user for the pack if fonts/links are missing.
- The user also has `sfx_private.zip` (clips of missing SFX). Pass it to `setup.py` too, it fills `.claude/skills/sfx-mastery/references/missing-sfx/`.
- SFX analysis scripts in `.claude/skills/sfx-mastery/scripts/` need `scipy`, `soundfile`, `demucs` and CPU `torch` (pip install) on top of the list below.
- It rebuilds `/tmp/claude-0/s/873993270388/scratchpad` (= "S"). That path is hardcoded in `camp.py`, `byb.py` and every spec, so keep it
  even if the new session has another scratchpad.
- Never commit private links, fonts, music or source footage here. Push only to the branch the session was given.
- Whisper: first run without `HF_HUB_OFFLINE=1` so `small.en` downloads (`HF_HOME=$S/fw HF_HUB_CACHE=$S/fw`), after that offline.
- Python needs `faster-whisper`, `opencv-python`, `pillow`, `numpy`, and `yt-dlp` (pip install if missing).
- `/dev/shm` is wiped on every container restart: check `ls /dev/shm/k` before rendering.
- Disk: about 70 GB really usable, whatever `df` says. Render into `/dev/shm`, delete `*.parts` after. A full disk broke a render on 2026-12-22.

## 2. Tools (after setup, run from S)
| What | Command |
|---|---|
| Campaign render (Nico, Tim, Tfue) | `bash qc.sh SPEC.py OUT.mp4` (prints time, length, LUFS) |
| BYB render | `python3 bin/byb.py SPEC.py OUT.mp4` |
| Stills before rendering | add `still 1,5,9` -> `OUT.mp4.parts/still_5.jpg` |
| BYB sources (keyed, NO filter: byb.py puts Night View on) | `kenc3.sh` style: libx264 fast crf 12 -g 30 -> `/dev/shm/k/<name>_k.mkv` |
| Clip editor skill (find moments, clean cut points) | `bash .claude/skills/campaign-clip-editor/scripts/setup.sh` (speech models in `/opt/clip-editor`, about 1 minute; the Default cloud environment does it by itself) |
| Pop-up images (10) | Drive: whop ai v2 > EDITING RESOURCES V2 > IMAGES > IMAGE POP UPS -> `<scratchpad>/ipop/` (never commit them) |
| Comment form for a batch | `python3 handoff/review_form/build.py deliver/<batch> OUT "name" notes.json`, then `handoff/review_form/README.md` |
| How the user edits, log a comment | `python3 .claude/skills/user-edit-style/scripts/comments.py count / add` |
| Queue example | `queue_example.sh` (one linear queue, background) |
| Drive file / folder listing | `bash bin/gdl.sh ID OUT` / `python3 bin/lsdrive.py FOLDERID 3` |
| Transcribe with word times | `python3 bin/trw.py FILE OUT.json` |

Nico, run from `S/nico`: `mkclip.py SRC - T0 T1 NAME` (cut) -> write spec (`gen8.py` = last example) -> `shots.py specs/N.py` -> `autocrop.py N` ->
hand fixes in `N_ov.json` `{"seg.shot": [cx, cy, side]}` -> `cropsheet.py N` (LOOK at it) -> `applycams.py N`.
Whole-VOD transcripts already made: `handoff/nico/mr/` (`c23_full.json` = the whole 2023 compilation; the others only around the most replayed parts).

Lessons from the last sets:
- Nico single cam: side about 870, cy 435 hides the burned-in captions; the grid view needs one face cropped by hand. The active speaker has a yellow ring.
- Captions exactly in the centre of the square, lowercase, no punctuation (user 2026-12-23, see CLAUDE.md; replaces the old low `CAP_Y = 1410`). Look at stills of ALL videos before rendering.
- Whisper mishears: check every caption word, keep all spoken words.
- Tim's VOD is slow in yt-dlp: download its 10 s segments directly with curl.
- If Drive says quota exceeded: stop on that file, tell the user, use other footage.

## 3. What is where
- Specs of every finished campaign video: `campaigns/*/specs/`, BYB: `byb/BYB9x/specs/`
- Redemption source video could NOT be downloaded from Drive any more on 2026-12-23. The user has the file: ask them to upload it, save as
  `$S/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4` before `kenc5.sh`.
- Clips already used: `handoff/USED_CLIPS.md` (ask `python3 handoff/tools/is_used.py "words"`). Check it before picking moments, run `python3 handoff/used_clips.py` after every batch.
- Tfue rules and formats: `campaigns/tfue/STUDY.md` (campaign bans AI edits: practice only, don't submit)
- Old transcripts for BYB: `handoff/tr/`
- Speed Edit / deagzzz (Remotion, other repo `ref-texts`): `handoff/ref-texts/`. Base commit in `BASE_COMMIT`;
  `git apply changes.patch`, copy `new/*` over the repo, then `private_pack/ref-texts/*`. Read `RENDER_NOTES_XS.md`.

## 4. State
- Last delivered: `campaigns/dec22_mix2/` (2 Nico, Tfue, Tim, 2 BYB). Nothing is half done.
- Bad Taste is dropped.
- BYB: GOAT and redemption footage has no unused lines left. Next source: Drive > BYB_HOOKS (= `res/hooks`, 24 whole videos; the signed Trevor jersey one is used in BYB101).
- The user can ask for a send order (last time reversed). Titles and descriptions always follow the same order as the videos.

## New CapCut copies (2026-12-24)
- `anims/capcut_nightview_sharpen/`: Night-view Color + Sharpen Edges as one ffmpeg filter (`--vf` prints it). In camp.py: `FILTER = 'nightview'` in the spec, only when the user asks (first used in `campaigns/dec24_clix`).
- `anims/capcut_color_bounce/`: word captions, 3 presets (`stroke`, `shadow`, `shadow_stroke`), any font, one word per frame, same baseline. Used by camp.py, byb.py and Streamer Half.
- `anims/capcut_typewriter/`: typewriter text with fade out and `typing 2 sfx.mp3` (`--type` = typing seconds). It is not the same as the `typed` event in camp.py.

## CapCut version (2026-12-28)
`handoff/capcut/` = scripts, references and Part 1 for a chat that edits in CapCut on the owner's PC. Pack it into one MD: `python3 handoff/capcut/src/make_md.py deliver/CAPCUT_EDITOR.md`. Not tested on Windows or in CapCut itself yet (flash .mov, srt import, Camera Flash length).
