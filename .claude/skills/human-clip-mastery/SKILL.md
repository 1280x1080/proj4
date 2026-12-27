---
name: human-clip-mastery
description: Analyze, plan, pick and edit clips like a top human editor. Use whenever clips, Shorts, Reels or TikToks are picked, planned, cut or edited, for any campaign, streamer, podcast, card break, sport or raw footage, and whenever somebody says a clip is boring, confusing, badly cut or looks AI-made. Understands the whole source first, chooses the moment a funny friend would send you, plans it as a story, posts the idea, then edits without waiting. Every cut, effect, sound and b-roll needs a trigger and a reason. Takes over from funny-shorts-clip-selection and campaign-clip-editor for choosing and planning.
---

# Human clip mastery

Goal: a stranger stops, understands, stays to the end and wants to send it to one certain friend.

What decides (counted on 46 hits and 34 flops, `references/evidence.md`): **the moment and its story**, much more than speed, effects or the first second. So spend the time in that order: understand, choose, plan, cut, decorate, check.

`S` = the folder of this skill. Work in the project folder, one folder per video.

## Rules that always count

1. **Who wins when rules clash:** campaign and platform rules > the user's style files, newest first (`CLAUDE.md`, style guides) > this skill.
2. **Never ask, never wait.** Unclear? Take the most sensible option, write it into `DECISIONS.md` (or your message) and go on. Stop only when there is no footage at all.
3. **Idea first, then the video.** Post the idea in the fixed format, save it in `PLAN.md`, start editing at once.
4. **Never make somebody say or mean something they did not.**
5. **Be honest.** Say what you could not see, hear or test. Guesses are marked as guesses.
6. **Every effect has a trigger and a reason.** The best line and the real laugh get nothing on top.
7. **Words are never chopped.** The tool sets cut times for speech, you choose the words.
8. **Something new or no video:** what do we add that the original clip does not have?

## Set up (once per machine)

```bash
bash S/scripts/setup.sh          # ffmpeg, python packages, listening models (about 3 minutes, 1.8 GB)
```
A download is refused? Say which address must be allowed. Don't guess cut times by hand.

## Step 0. Read the job

- Brief, campaign rules, chat. Write down: allowed footage and times, must-show, banned, tags, length, format. `references/brief.md` has the form.
- The user's style files. In the user's repo: `CLAUDE.md`, the renderer notes and the used-clips list. Without a repo: `references/house-style.md`.
- The matching part of `references/niches.md`.
- Reference videos: `python3 S/scripts/measure.py ref.mp4 --out study`, then look at the sheet. Copy the thinking, not the template.

## Step 1. Analysis: understand everything (`references/analysis.md`)

```bash
python3 S/scripts/analyze.py FOOTAGE --out work
python3 S/scripts/scan.py work/<slug>
```
1. Read every `story.md` to the end and look at every sheet. `signals.md` shows where to look, it never decides.
2. Note every payoff, no scores yet. At least 10 candidates, at least 3 of them quiet ones.
3. For the best 5 and more: `card.py new`, fill in every line, look up every name, meme, song and game, `card.py check`.
4. No sentence for WHY FUN? Research more or drop it.

## Step 2. Selection: choose the moment (`references/selection.md`)

```bash
python3 S/scripts/pick.py new candidates.json      # fill in, then: table, duels, result
```
1. Throw out: loud but empty, long explanation, only for fans, posted everywhere, cruel, lists, used before.
2. Points as a filter: turn, second person, viewer can judge, stranger gets it, clear payoff (double), then the rest.
3. Best 5 in pairs, both orders: **which one would I send to a friend?** The pair winner beats the points. The better ending breaks a tie.
4. Several videos: different payoff types and shapes, a different story each.

## Step 3. Storymaking: plan it (`references/story.md`)

```bash
python3 S/scripts/story.py new story.json          # fill in
python3 S/scripts/story.py check story.json        # until READY
python3 S/scripts/story.py post story.json PLAN.md
```
1. Premise: X wants or thinks ..., BUT ..., SO ...
2. Story shape that is already in the footage (18 shapes with examples).
3. Three angles with three different hooks (23 patterns). Choose one, say why.
4. Beats: 0 to 1 s stop, 1 to 3 s promise, only the context that is needed, build with BUT and SO, quiet, payoff in the last quarter, out 1 to 3 s later.
5. The question in the viewer's head at the end of every beat. The next one opens before the last one is answered.
6. Three spots where people swipe, each with a real fix (never "add an effect").
7. Title = situation, never the ending. Nothing that begs.
8. What we add, in one sentence. One line people will repeat. One friend you would send it to.
9. Test 3 starts and 3 ends for hook and payoff with `look.py`.

**Post the idea in chat in this format, then edit right away:** premise, first frame and first words, beats with times, payoff, why they stop, why they stay, what we add, b-roll, title.

## Step 4. Cut

- Clips serve the story. A clip that does not push it goes out, also when it is funny.
- **Repo of the user:** specs and renderers of the project (`campaigns/dec20/camp.py`, `byb/tools/byb.py`, the script in `STREAMER_HALF.md`), `clean-cuts` skill, its `cuts` command before every render.
- **Anywhere else:** `plan.json` (`references/plan-format.md`), then
  ```bash
  python3 S/scripts/cut.py plan.json               # read the cut sheet aloud, fix every RISKY edge (references/cutting.md)
  python3 S/scripts/render.py cuts.json --out draft.mp4 --draft
  ```
- Emotion first, story second, rhythm third. Hard cuts are the default. A transition only when time, place or topic changes, or from the hook into the story.
- Pauses that are the joke stay, waiting goes. Vary the rhythm: quick, quick, hold.
- **Stranger read:** read only the words and the title from top to bottom. Who, where, what, why? Something missing goes back in before anything else is done.

## Step 5. Application: effects, sound, b-roll (`references/effects.md`)

1. Go through the beats and mark real triggers: words, story, face, object, background, sound, beat.
2. Take the row of the trigger table (33 rows). Then check the 11 "leave it alone" rows.
3. Write every effect into `story.json` with trigger and reason, `story.py check` again: no reason, same effect twice, closer than 1 s, or in the last 1.2 s before the payoff = refused.
4. Find the sound, song or picture by feeling:
   ```bash
   python3 S/scripts/catalog.py "awkward silence after a dumb line"
   ```
   The catalog (`references/catalog*.md`) has one line for every file of the user: meaning, feeling, when, when not, the second where it hits. `sfx-mastery` and `color-flash-sfx` say how loud and on which frame.
5. B-roll only with one job (show, prove, joke by contrast, hide a cut), on the exact word, 0.5 to 2 s, never on the payoff. Nothing fits = none.
6. Song by mood, instrumental under talk, payoff on its drop when it has one.
7. Captions: exact words, gone when nobody talks, away from the mouth.

## Step 6. Check (`references/final-check.md`)

```bash
python3 S/scripts/verify.py final.mp4 --story story.json --voice voice.wav
python3 S/scripts/blind.py viewer final.mp4 blind --story story.json
```
1. FIX lines solved, LOOK lines looked at.
2. The half-second sheet from left to right.
3. The AI giveaways list. One yes = fix it.
4. A fresh helper gets only `blind/pack` and tells the story. It does not get it? Fix the context, test again with a new helper.
5. Stop after three rounds and say what still bothers you.

## Step 7. Deliver

- The video, then in a few lines: the idea, title and description (`human-shorts-titles` skill and the campaign's tags), what you guessed, what the user should check by ear.
- The next best moment in one line.
- Never promise views. Never publish anything yourself.

## Step 8. Learn (`references/results-log.md`)

```bash
python3 S/scripts/results.py add results.csv story.json --video "03 - name" --channel NAME
```
The user sends numbers? Fill them in, `results.py report`, compare with the plan, tell what changed. At least 10 videos of the same channel before a rule changes. New file in the user's folders: `catalog.py --check FOLDER`, add a line. Every mistake that was found becomes a rule.

## Quick help

| User says | Usually | Go to |
|---|---|---|
| "boring" | wrong moment, or nothing turns | step 2 |
| "I don't get it" | a fact is missing | STRANGER line on the card, step 4 stranger read |
| "words are cut off" | cut time typed by hand | step 4, `cutting.md` |
| "weak hook" | starts at the beginning and not at the thing itself | story.md 4 and 5 |
| "flat ending" | goes on after the peak, or answers another question | story.md 6 |
| "looks AI" | effects without a reason, same recipe every time | final-check.md 2 |
| "same as the others" | nothing added | story.md 10 |

## Files

`references/`: analysis, selection, story, effects, house-style, final-check, evidence, results-log, niches, brief, cutting, plan-format, example, catalog (songs, sounds, images, popups + b-roll + effects + fonts).

`scripts/`: `setup.sh` | understand: `analyze.py` `scan.py` `look.py` `card.py` `measure.py` | choose and plan: `pick.py` `story.py` `catalog.py` | cut and render: `cut.py` `render.py` `export_style.py` | check: `verify.py` `check.py` `blind.py` | learn: `results.py` | `selftest.py` runs all of them once.
