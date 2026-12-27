---
name: clean-cuts
description: Use on EVERY video edit, every time a clip is cut, trimmed, joined or reordered (Shorts, Reels, TikTok, BYB, all campaigns, Streamer Half). Makes sure the last word is pronounced completely, the context is clear, there is 0.25 s of break before the next clip, and a camera flash covers every change of topic or scene.
---

# Clean cuts

The user's biggest problem with the old edits: cuts came too early (user 2026-12-24). Measured on an old BYB: most cuts were 0.00 to 0.08 s after the last word, some were inside the word.

## The 5 rules (every cut, every video)
1. **Full last word.** The last word of a clip is heard to its very end, also the soft end ("rigged", "jerseys", "pick"). A transcript time is NOT the end of the word: whisper often ends a word 0.1 to 0.4 s too early. Measure it in the sound (`cuts.py`).
2. **0.25 s of break** after that word, then the next clip starts. Measured in the finished video. If somebody goes on talking inside that break: the voice goes off (30 ms fade), the picture stays on. Never let half of the next word be heard.
3. **Clear context.** Somebody who has never seen the stream must understand the clip. Keep the question together with its answer, the setup with its joke, the reaction with what caused it. Never end on "because", "so", "but", "and", or in the middle of a sentence.
4. **Camera flash on a change.** When the topic, the scene, the time, the place or the camera world changes: CapCut camera flash (`anims/capcut_camera_flash/camera_flash.py`) with its sfx at **+7 dB, never ducked**, 0.15 s before the cut to 0.15 s after it. The break of rule 2 is the room for it, so it never covers a word. A cut inside the SAME conversation (a pause taken out, another camera, a sentence skipped) stays a plain cut without a sound.

5. **No wrong picture.** The recording itself often jumps to another scene right behind the last word. Without a check, 4 to 10 frames of the wrong scene flash up before the cut (it happened in 4 of 7 videos of set 5). The renderers look for such a jump 0.45 s before the end and 0.4 s after the start of every clip and hold the right scene. They print it: look at a still there.

## Which cut is it?
| What happens at the cut | Cut |
|---|---|
| Hook -> start of the story | camera flash (with the riser under the hook) |
| Jump to another time of the stream, another room, another game, another topic | camera flash |
| Something big changes: he won, he lost, somebody new comes in | camera flash |
| Same people, same talk, only a pause or a side sentence is out | plain cut |
| Question -> answer from another camera | plain cut |
Two camera flashes are at least 1.5 s apart. If there would be more, the story has too many pieces: take one piece out.

## Workflow
1. Write the story as whole sentences first. Read only the words out loud, from top to bottom: does it make sense without the picture? Who, where, what, why? If not, add the one line that explains it, even if another nice line has to go.
2. Take the start of the first and the last word of every clip from the transcript (check unclear words in two passes, or read burned-in captions).
3. Let the script set the cut points:
   - campaign flow: `piece('file', words, cams, limit=...)` in `flow.py` (newest: `campaigns/dec25_set5/specs/flow.py`) calls `cuts.fit()`. `limit` = start of the next word that must not be heard.
   - by hand: `python3 scripts/cuts.py FILE WORD_START [LIMIT]` -> real end of the word. Clip end = that + 0.25 s x speed.
   - "not sure" in the output (screaming, music, a crowd): look at the loudness or listen window by window, then set it by hand. Never guess shorter.
4. In the spec: a `cflash` event at every change, and the numbers of the plain cuts in `JUMPS = [2, 3, ...]` (Streamer Half: `"camera_flash": [..]`, `"jumps": [..]`). A segment whose voice must stop before the picture: `vend`.
5. Check before rendering: `python3 bin/camp.py SPEC.py OUT.mp4 cuts` (also byb.py; `streamer_half.py cuts spec.json`). It prints every clip with its break and its words. Read it like a stranger.
   The renderers run the same check by themselves and **refuse to render** a bad cut. `CUT_OK = {segment: 'why'}` only for a cut that breaks the rule on purpose (for example a scream that is cut on a hit).
   It also listens to the time AFTER the last word: quiet, then a voice again before the cut = the start of a sentence nobody planned. Found 2026-12-27 in 2 of 12 finished edits, both had slipped through: one had a `limit` that sat 0.2 s too late
   (a second person said something in between, so the word seemed to go on), the other one was a `CUT_OK` exception, and exceptions were not listened to. Now the first kind stops the render and an exception prints `LOOK`: listen to that spot, a laugh or a scream may stay, half a sentence never.
6. After rendering: `python3 scripts/cuts.py final OUT.mp4.parts/a.wav.dlg.wav last_words.json` listens to the finished voice track and says which last words cannot be understood. Fix, render again.

7. Look at every cut frame by frame: `python3 handoff/tools/edges.py camp|byb|half SPEC VIDEO OUT.jpg` (one wrong frame at a cut = `hold0` / `hold1` in the segment), and compare the captions with the voice: `handoff/tools/capcheck.py`.

## Too long because of the breaks?
15 to 25 s stays the rule. Never take the break back and never speed up. Take out a whole piece: the one the story needs least.
