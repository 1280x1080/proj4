# Final check: does a human do this?

## 1. Machine checks

```bash
python3 S/scripts/verify.py final.mp4 --story story.json      # words against the plan, flashes on time, loudness, peak, black or frozen picture
python3 S/scripts/check.py final.mp4                          # only for videos made with render.py: every join
```
FIX lines are solved, LOOK lines are looked at. Then open `final.half.jpg` and go through every half second: framing, captions off the face, effect on the right frame, last picture.

## 2. AI giveaways

One "yes" = fix it.

| Giveaway | Counted where | Human way |
|---|---|---|
| the same zoom on every cut | common in clip tools | zoom only when a face or an object asks for it |
| an effect on every sentence, or on nothing | flops: 24 % have one without a reason, hits 15 % | see the trigger table, delete it |
| random b-roll for plain words | editors source 34 | only for names and things nobody can picture |
| ends too late | flops leave 4.1 s after the payoff, hits 2.4 s | cut on the peak |
| explains the joke, or adds a wink after it | editors 28 | trust the viewer |
| starts in the middle of a thought ("that", "he") or stops before the point | editors 23, 34 | put the one sentence back |
| title tells the ending | 21 % of flops | situation or both sides |
| wrong word in a caption at the best moment | user reference 70: a made-up name on the reveal | check names, numbers, slang by ear and by picture |
| same title style, same flash, same song in every video of a set | platform 7, 8: "same music and look" is spam when it is mass made | change shape, song, order, end |
| perfect even rhythm | every shot 2 s long | fast, fast, hold |
| meme face on every line | ktnJmV4-82M: 0.24 times, the calmer version 3.6 | one, on the right line |
| subscribe button or "wait for it" | flops | nothing |
| mirrored letters, cut-off text, black gap | flops | look at the half-second sheet |
| too clean: no breath, no stumble, no room noise | editors 31, 35 | leave a bit of real mess |

## 3. The stranger

`python3 S/scripts/blind.py viewer final.mp4 OUT` makes a pack for a fresh helper that knows nothing: frames, what is heard, 7 questions. Give it only `OUT/pack`.

Passed when it
- tells the story right (who wants what, what goes wrong),
- knows why it is fun,
- had its question answered,
- would not swipe before the payoff.

Not passed: fix the **context** first (a line, a label, a title word), then the order, then the length. Test again with a new helper. No helper possible: put the notes away for a while and answer from the frames and the words alone.

## 4. Last question

If this were between two great videos in my own feed, would I stay? Name the weakest 3 seconds and fix them. Three rounds at most, then say honestly what still bothers you.

Every mistake that was found becomes a line in `results-log.md` ("Mistakes that became rules").
