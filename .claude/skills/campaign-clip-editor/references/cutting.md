# Cutting without chopping words

You choose words. `cut.py` chooses the times. **Never type a cut time for spoken lines**, and never "correct" the times it gives. Speech recognisers are off by up to 0.2 s, and that is exactly where chopped words come from.

## Why words get chopped (so you can spot it)

- Recognised word times end early. The hiss of "sauce" or the tail of "crazy" falls outside.
- Words ending in t, k, p, d, g, b contain a tiny silence, then a small burst. A tool that cuts at the first quiet moment removes the burst: "got" becomes "go".
- Fast talkers leave no gap at all. Any cut there takes something from one of the two words.

`cut.py` handles the first two by measuring the real sound: it waits for a silence longer than those inner gaps and lets the word ring out. For the third it tries the dips between the words, listens to both sides of each one, and grades the edge.

**The third one is yours to avoid.** In a test on this user's loud, fast clips, a second listener understood a word that was cut mid-breath 55 % of the time. Even the best possible cut time would only have given 66 %. Next to a natural gap it was 85 %, and those misses were the room, not the cut. No tool can rescue a cut in the wrong place, so choose beats that start and end in gaps. The story sheet shows them:

```
[0:27.8-0:31.1] S1  w43-w55
        I'm a buyer, Stan. |w47 I think I'm gonna go hands behind the (w55) back.
```
`|w47` = a gap, cutting there is free. `(w55)` = only a counter, the words touch. `~` at the start of a line = no gap to the line before it. A good editor hears this and moves the cut by a word. Do the same.

## Reading the cut sheet

```
  7.17  offer   stream  0:12.2-0:16.9 ( 4.7s)  Come down and I'll give you a kiss. [...] How about that?
          ! end is tight (no gap, cut in the dip between words). Clean edge nearby: end after w69 "cards." (-"How about that?")
```

| Grade | Meaning | Do |
|---|---|---|
| clean | Silence on that side | Nothing |
| tight | Words touch, but the wanted word is heard whole | Acceptable in the middle of fast talk. Take the clean edge nearby if the line still works with it. Never leave the hook's first word or the payoff's last word tight |
| tight, and it "sounds like" something else | The word probably suffers | Treat it like RISKY |
| **RISKY** | The words are one sound | Always fix. Take one of the cleaner edges it offers, or include the next word, or cut the picture and let the sound run |
| expected X, heard Y (clean edge) | Re-listening got something else | Loud rooms fool the listener. Look at that spot with `look.py`. If it looks right, move on and note it |

At most one edge in four should be tight. More than that means the beats were chosen by reading, not by ear.

Order of fixes for a RISKY edge:
1. Take the offered neighbour ("end after w15"). One extra small word beats half a word.
2. Start or end the beat one phrase earlier or later.
3. Keep the sound running and change only the picture with a `cutaway` (see plan-format.md).
4. Choose a different take of the same line. People repeat themselves.

## Pace

`pace` sets the longest pause left between words:

| pace | mid phrase | sentence end | Use for |
|---|---|---|---|
| tight | 0.10 s | 0.20 s | Setups, rants, lists |
| quick (default) | 0.14 s | 0.28 s | Most talking |
| natural | 0.20 s | 0.42 s | Payoffs, reactions, serious lines (automatic for role payoff, reaction, button) |
| loose | 0.35 s | 0.90 s | Awkward comedy, stand-up |
| keep | all | all | Performances, singing, live gameplay where timing is the content |

For reference, in the user's own finished clips the typical pause left in is 0.10 s inside a phrase, 0.15 s after a comma and 0.36 s after a sentence.

- `keep_pause: {"w41": 0.8}` protects one pause (the beat before a punchline).
- Pauses with a laugh, yell, crash or crowd in them are kept automatically and reported. Shorten them only on purpose.
- If the sheet says a removed pause had a lot of movement, look at it. Physical comedy is silent.

## Cutting inside a line

`"cut": ["w14-w17"]` removes words from the middle. Use it for false starts, side remarks and repeats.

- Cut at the joints of the sentence, not inside a phrase. "I was going to, like, honestly, just leave" becomes "I was going to just leave", never "I was leave".
- Read the remaining words aloud. If the melody jumps (a sentence that rises, cut to one that falls), choose another joint.
- Not more than one inner cut per ~3 s of speech on one camera, or it feels nervous.
- Never remove a word that flips the meaning (not, never, if, joking, almost, he said).

## Hiding the cut

- **Sound first.** Viewers barely notice a picture jump when the sound flows, and notice every bump in the sound. If a join sounds wrong, no zoom will save it.
- **Same camera, time skipped** (a "jump"): the renderer moves a little closer on every other piece. It looks like a choice.
- **Cut on movement.** A turn of the head or a hand starting to move hides a cut better than a still face.
- **Let the sound lead or trail.** About a third of the picture cuts in the user's reference clips land in the middle of somebody's sentence. Use `sound_first: 0.15` (hear the next person before you see them) or `picture_first: 0.2` (see the listener's face while the line finishes).
- **Cut to a face** while the talker continues, with a `cutaway`. Best fix for a long line, and it shows the reaction.

## Loud rooms, music, crosstalk

- Music already in the footage jumps at every cut. Keep whole ranges, cut on the beat, or lay the edit's own music on top. `analyze.py --music on` cleans the voice for measuring when speech is buried.
- Two people talking over each other: treat the overlap as one block. Cut before or after it, not inside.
- Names, numbers and slang are often misheard ("1 of 1" arrives as "101", "Wembanyama" as "women yama"). Check them against the picture, the brief or a quick search, and fix them with `captions.fix`.
- Words marked (?) in the story sheet are guesses. Never build a hook on one you haven't confirmed. `look.py work/<source> --hear 32.2 36.0` listens to those seconds in several ways. Real example: the first listener wrote "Let's cause Bot Mongeau!", the others agreed on "Last spot! Last spot mojo!", and that line became the point of the clip.

## Several cameras or recordings

Same event, two files (two streamers on a call, main cam + phone): find the time offset first by matching a loud shared sound in both, then use one file for sound and the other for picture. Check lips on a "b", "p" or "m". Each person hears the other late on a call, so there can be two offsets: pick the one where the lips match the audio you keep.

## Languages

`--lang en` (default) is the most exact. `--lang eu` covers Spanish, French, German, Italian, Portuguese, Polish, Dutch and other European languages (`setup.sh eu`). Any other code (`tl` for Tagalog and Taglish, `hi`, `id`, `ja`...) uses Whisper: the text is good, but only the edges of phrases are exact, and everything inside a phrase counts as RISKY. Choose whole phrases, avoid inner cuts, and expect it to take about as long as the footage lasts. An English clip with a few Tagalog words is still `en`: fix those words with `captions.fix`.
