---
name: sfx-mastery
description: Use whenever you edit a short video (Short, Reel, TikTok, BYB, any campaign clip) or add, move, choose, mix or check sound effects (SFX), risers, whooshes, dings, booms or meme sounds. Decides which moments get a sound, which sound, on which frame, how loud, and which moments stay silent. Built from 12 measured reference edits.
---

# SFX mastery

A sound is there because something is SEEN or SAID at that exact moment. No reason, no sound.
Built from 12 references by one creator (@deagzzzshorts, IShowSpeed clips), 201 logged moments, all timing measured.

Read when needed: `references/trigger-map.md` (trigger -> sound -> timing -> loudness), `references/sfx-library.md` (our sounds, start and peak times),
`references/campaign-tones.md` (mood and niche), `references/missing-sfx/notes.md` (sounds we don't have), `references/reference-log.csv` (every logged moment), `references/blind-test.md` (how good this skill really is).

## Workflow
1. **Read the campaign rules.** They always beat this skill. Then the user's rules in `CLAUDE.md` (see "House rules").
2. **Lock the cut first**, then add SFX. A cut that moves later breaks every sync.
3. **Transcribe with word times and mark every possible SFX moment**: punch words, answers, hits, falls, wins, fails, scene jumps, captions nobody says, pop-ups, end card.
4. **Score each moment**: does a sound make it funnier, clearer or stronger? If not, leave it empty.
   Leave empty when: it is a normal cut, the speaker already screams or makes the sound himself, the voice runs over the cut, or a stronger moment comes within 1 s.
5. **Pick the sound by its job, not its file name.** Use the trigger map.
6. **If the right sound isn't in the SFX folder:**
   - Send the user the saved clip from `references/missing-sfx/` and the timestamp in the new video where it would go.
   - No saved clip: describe the sound and give search terms.
   - Keep editing with the closest sound we have, or leave the moment empty if nothing fits. Tell the user which you did.
   - Never put audio cut from a reference into an edit.
7. **Line up the sound's PEAK with the action, not the start of the file.** Trim the silence at the start.
   - Short sounds (ding, awkward, pop, shock, rizz, camera flash): first audible moment on the frame of the flash or word. Their peak follows 15 to 80 ms later, like in the references.
   - Slow sounds (risers, suspense, long builds): the peak or the end lands on the frame.
   - `camp.py`: `start=True` puts the FILE start at `t`, so write `t = hit - start` with `start` from `sfx-library.md`. Without `start=True` it lines up the loudest peak. `flash`, `cflash` and `riser` events sync themselves (loudest part of the sound on the strongest flash frame, the user's rule. Files that peak late, like money, kaching, tuco, wow, use their first strong hit or first audible moment).
   - Transcript times can be wrong by more than 0.5 s on screams and laughs. Check the real start in the waveform and the face before placing anything on them.
8. **Set the loudness so every word stays clear.** Values in the trigger map.
9. **Export, measure again, fix.** `python3 scripts/check_plan.py VIDEO plan.json SFX_DIR --bg voicefree.wav`. The flash or word must sit between the start of the sound and its first strong hit (67 ms tolerance).

## The rules that matter most
1. Normal cuts get no sound (127 plain cuts checked: as a group no louder than random moments).
2. The sound starts on the same frame as the visual, within 2 frames. Early or late is wrong.
3. Flash colour and sound mean the same thing: green = yes / win, red = hit / loss, yellow = that was the joke (purple is banned by the user since 2027-01-01: a hit = red + boom + fah, a win = green, every result sound has its flash). The user also wants purple rgb(161, 20, 222) for a funny smack or hit that needs extra emphasis (2026-12-23).
4. A caption that shows an action in progress and is typed out gets quiet typing. A caption that shows a RESULT pops in at once with a flash and a hit, no typing.
5. Time or place jump: one transition sound on the white, b/w or burn effect. About 4 in 10 b/w or white blinks stay silent.
6. End card: cut the music to near silence for about 0.5 to 1 s, then bring it back on the beat drop on the first frame of the card.
7. First strong sound between 1.0 and 2.4 s, on the hook's punch word. If the hook is an action, on the action.
8. About 2 to 3 sounds per 10 s. Calm talk 1, fights and fails 4 to 5.
9. Never the same sound twice in a row, except typing, and a repeated result (win, win, fail, fail, win).
10. On the spoken word: the hit sits on the first syllable. A joke on a finished sentence gets the hit right after the last word.

## Banned
- A sound on every cut
- The same whoosh repeatedly
- Sounds covering important words
- Meme sounds on serious moments
- Late sounds
- Sounds with no visual, spoken or emotional reason

## House rules (the user's own, stronger than the references)
- Every SFX stays quieter than the voice, except the camera flash and the awkward / ding on the opening Swoosh IN (+7 dB, never ducked).
- Swoosh IN at 0.0 always keeps its awkward or ding sound, heard 0.03 s after the first frame (skip the silence in the ding file).
- Hook into main video: riser under the hook, its end is the first frame of the camera flash.
- Only the CapCut replica animations. Only sounds from the user's SFX folder.
- Music 10 to 12 dB under the voice (the references are louder, about 5 dB under. The user's rule wins).
- `color-flash-sfx` still decides flash length and opacity.

## Final checklist
- [ ] Every sound has a written reason (seen, said or felt)
- [ ] No sound on normal cuts
- [ ] No word is covered, no meme sound on a serious moment
- [ ] No same sound twice in a row
- [ ] First hit by 2.4 s, end card has the music gap and the drop
- [ ] `check_plan.py` shows no late sound
- [ ] Missing sounds reported with clip and timestamp

## Updating
- **New references or a corrected choice:** log it in `reference-log.csv`, update the rule and its count in `trigger-map.md`, tell the user what changed.
- **New sound in Drive:** run `scripts/sfx_index.py`, add it to `sfx-library.md`, remove it from `missing-sfx/notes.md`, offer to swap it into edits that needed it.
- Tools: `separate_voice.py` (voice out), `visual_events.py` (cuts, flashes), `find_sfx.py` (which of our sounds a video uses), `check_plan.py` (check our export).
