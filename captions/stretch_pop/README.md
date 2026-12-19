# Stretch pop captions (copy of the CapCut caption style, 2026-12-19 reference)

Files:
- `StretchPopCaption.tsx`: the style (Remotion / React, same language as the deagzzz text styles). `<StretchPopCaptions words={...} />`
- `align_words.py`: word timings that copy CapCut's sync. `python3 align_words.py audio.wav words.json`
- `sample_words.json`: timings used by the 5 s sample
- `stretch_pop_sample.mp4`: my version alone (1080x1560, the reference's canvas shape)
- `round_corners_check.png`: zoom on the corners, CapCut (left of each pair) vs mine
- `stretch_pop_side_by_side.mp4`: CapCut reference (left) vs my code (right), same audio

## Look (measured on the reference, scaled to a 1080 px wide canvas)
| Part | Value |
|---|---|
| Font | Capcut Montserrat (Whop AI v2 > fonts), 167 px |
| Words | ONE word at a time, lowercase as spoken (proper nouns and "I" keep capitals) |
| Fill | random per word, 3 colours only (exact RGB from the reference): yellow #FDFE1B (253,254,27), cyan #07FDFD (7,253,253), white #FFFFFF |
| Outline | black, 13 px outside the letters (measured: 13 px on CapCut and mine), ROUND corners (every outline corner is smooth: SVG stroke-linejoin round) |
| Shadow | soft black glow, nudged 3 px right / 5 px down, ~45% dark at the outline, fades over ~45 px |
| Position | centred, word centre at 46.3% of the height |

## In animation (183 ms, no out animation)
- Stretches sideways only, the height never changes: 0.865 -> 0.93 -> 1.00 -> 1.088 (peak at 83 ms) -> 1.04 -> 1.00.
- Horizontal motion blur on the whole word, outline included: 22 -> 16 -> 8 -> 2 -> 0 px over 117 ms.
- No fade: the word is at full opacity from the first frame.
- The next word replaces it on the same frame (no gap, no out animation).

## Sync (how CapCut times it)
- A word appears the moment the previous word's sound stops (the start of the small gap before it), not when the new word starts.
- After a real pause (0.3 s or more), or for the first word: 40 ms before its first sound.
- It stays on screen until the next word appears. The screen only goes blank after a pause longer than 1.2 s, and the last word stays 0.3 s after it ends.

Result on the full 32 s reference: median 47 ms off CapCut (under 2 frames at 30 fps), 67% of words within 2 frames.
The rest is because CapCut's speech recognition hears some words differently than Whisper does: it skips "and" and "You're", and hears "get Ben Homer" for "dead, Dan Homer".
