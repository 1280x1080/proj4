# Finishing: the look and the sound

The cut makes people stay. The finish makes it easy to follow. Do it last, and stop when it is clear.

## 1. Whose style?

**The user's own style always wins.** Look for it before using the built-in look:
- `CLAUDE.md`, `analysis/`, `EDITING STYLES/`, `STREAMER_HALF.md`, a style name in the request, reference videos.
- If it comes with a renderer, keep the picking, flow and cutting from this skill and hand over the result:

```bash
python3 scripts/export_style.py cuts.json --style streamer_half --out edit/spec.json   # STREAMER_HALF.md
python3 scripts/export_style.py cuts.json --style me_editing   --out edit/clip         # tools/xs builders (use nosnap / 'keep')
python3 scripts/export_style.py cuts.json --style plain        --out edit/segments.json    # any other tool, or CapCut by hand: "in" and "out" are exact seconds
```

The exported ranges are finished. The other tool must not pad, snap or re-time them. When its video is done, check it against the same cuts:

```bash
python3 scripts/check.py their_video.mp4 --cuts cuts.json      # every chosen word still heard? stray frames? loudness?
```

No style given: use the built-in look below. It is plain on purpose.

## 2. Framing

| Footage | Layout |
|---|---|
| Vertical phone video | `fill` |
| Wide shot of people talking | `fill` (follows the person who is talking) |
| Stream with facecam | `split` with `regions`. `"layout": "cam"` on a beat for a realisation or rant (a small facecam is shown whole on a soft background, not blown up to pixels), `"game"` for a small detail |
| Wide action, sports, two people far apart | `fit`, or `fill` with `focus` |
| Brief forbids cropping | `fit` and `zooms: "off"` |
| Card or square template | `box` |

Check on the draft: eyes in the upper half, nobody cut at the forehead or chin, the important object inside the frame, no half facecam peeking out of the game picture.

## 3. Title

- At most about 8 words, two lines. Readable in one breath. On screen from frame one.
- Names the person or the stake, asks the question, stays true, does not answer.
- Up long enough: about 1 s plus a quarter second per word. Then remove it before the payoff if it covers anything, unless the style keeps it.
- Slang and emoji only if they fit the niche. One emoji, at the end.

## 4. Captions

- Every spoken word that matters, exactly as said. Fix names and numbers by hand (`captions.fix`). `check.py` lists speech nobody captioned: a quiet voice on the phone, a second person. Add it with `captions.add`.
- 1 to 4 words at a time, near the middle, never over mouth or eyes, never in the bottom fifth or the right edge (app buttons). The renderer moves them below the picture by itself for `cam` and `fit`.
- Words appear when they are spoken. Never show the punchline early.
- One colour for the spoken word or one key word. A rainbow makes nothing important.
- Asterisk text (`*FALLS*`) only for things nobody says.

## 5. Zooms and effects

- Small zooms on jump cuts are automatic.
- `punch` on one to three words in the whole video: the scream, the payoff word. Not on the last word of every sentence.
- One flash or colour wash per real change of scene or mood, about every 5 s at most.
- Every effect answers "what does this help the viewer notice?". No answer, no effect.

## 6. Sound

1. Voice first. Every word clear on a phone speaker.
2. Music under it (`gain` -14 to -18; gaming edits by this user: quieter). If it has a drop, put the drop on the payoff: `python3 scripts/song.py song.mp3` lists the drops, then `drop_at` + `drop_in_song`.
3. Sound effects: 2 to 3 per 10 s, each on something that is seen or said, on the exact frame, never on top of a key word, never the same one twice in a row.
4. Real sound beats added sound. The crack of the real table is funnier than a boom. If you add one, put it just after.
5. A short silence before the payoff is an effect too. Drop the music there.

## 7. Signs a machine made it

Remove these when you see them: every gap the same length, a zoom on every line, a whoosh on every cut, captions that are wrong but confident, a title that explains the joke, emoji rain, an ending that fades or says goodbye, a rewind effect after the teaser, memes unrelated to what is happening.
