# Final check: does a human do this?

## 1. Machine checks

```bash
python3 S/scripts/verify.py final.mp4 --story story.json --voice voice.wav   # words against the plan, flashes on time, loudness, peak, black or frozen picture
python3 S/scripts/check.py final.mp4                          # only for videos made with render.py: every join
```
`--voice` = the voice track without the song (camp.py: `NAME.mp4.parts/a.wav.dlg.wav`, render.py: `final.voice.wav`). It makes the listening better and shows if a word fades out by itself or is chopped.
"Talking that is not in the plan" = somebody speaks under a reaction or a product shot. Real words get a caption or are turned off, a scream that every listener writes down differently gets nothing.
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

`python3 S/scripts/blind.py viewer final.mp4 OUT --story story.json` makes a pack for a fresh helper that knows nothing: frames, what is heard, the captions, 7 questions. Give it only `OUT/pack`.

Passed when it
- tells the story right (who wants what, what goes wrong),
- knows why it is fun,
- had its question answered,
- would not swipe before the payoff.

Most viewers give 4 of 10, that is the average Short. Look at the reasons, not at the number.

Not passed: fix the **context** first (a line, a label, a title word), then the order, then the length. What helped in our own test (4, 4, 4, then 5 points, `example.md`):
- a question somebody asks in the video and nobody answers: cut the line
- say who gets the prize and what it is worth. The number early, the name late
- something is hidden: say that it is hidden, or the thing in front is taken for the prize
- more than 1.2 s of screaming without a new fact is a swipe spot: tension first, one short scream, new fact on screen
- what the title claims is seen once (the loss, the dunk), 1 to 2 s of same-day footage is enough
- people who matter get their name written on them, words only fans know get a 2 to 5 word label, a result is written in 3 words
- a pop-up without a clear link to the word is random: out

 Test again with a new helper. No helper possible: put the notes away for a while and answer from the frames and the words alone.

## 4. Last question

If this were between two great videos in my own feed, would I stay? Name the weakest 3 seconds and fix them. Three rounds at most, then say honestly what still bothers you.

Every mistake that was found becomes a line in `results-log.md` ("Mistakes that became rules").
