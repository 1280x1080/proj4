---
name: campaign-clip-editor
description: Turn campaign footage into finished Shorts, Reels or TikToks. Finds the best moment, orders it to hook, hold and pay off, and cuts without chopping words. Use whenever the user sends campaign resources, stream VODs, podcasts or any raw footage to clip or edit, or says a clip is boring, confusing or badly cut. Any niche, strongest for streamers and entertainment. For choosing and cutting it takes over from funny-shorts-clip-selection.
---

# Campaign clip editor

Goal: a stranger stops scrolling in the first second, stays to the end, and has something to say about it.

That is decided in this order: **which moment** (most), **which order**, **where each cut lands**, **finish** (least). Spend your effort the same way. Half of the work should be done before the first render.

Three rules carry the rest:
1. **Payoff first.** Find the ending, then the shortest honest road to it.
2. **You pick words, the tool picks times.** Never type cut times for speech. That is how words get chopped.
3. **Nothing ships unheard.** Every video goes through `check.py` and through a stranger's eyes.

Work without stopping for approval unless the user asked to choose. Say in one line which clip you picked and why. Stop only when the footage or the brief is missing, or when every candidate fails the gates.

`S` below means this skill's folder. Make one working folder per campaign, outside the skill.

## 0. Set up (once per machine)

```bash
bash S/scripts/setup.sh
```
Installs what is missing and downloads the listening models (1.8 GB on disk, from GitHub, about 2 to 3 minutes). For Spanish, French, German or another European language run `setup.sh eu` once more. If a download is refused, tell the user which address to allow. Don't fall back to guessing cut times by hand.

Cloud sessions start on an empty machine. If setup had to download here, tell the user once: pasting `setup.sh` into the environment's "Setup script" box keeps everything ready for the next sessions.

## 1. Read the rules of the job

- Read the brief completely: documents, screenshots, the chat. Write `brief.json` as described in `references/brief.md`.
- Look for the user's own style and rules (`CLAUDE.md`, style files, reference videos). Then read `references/house-rules.md`. If they named a style, read its file in full.
- Look at reference videos the same way as footage (step 2) and note: how they open, length, how long pictures stay, how they end. Copy the thinking, not the effects.

## 2. Watch everything

Getting it: attached files as they are, Drive links with `gdown`, stream links with `yt-dlp`, only from sources the campaign allows. If a site is blocked, say which address the user has to allow in the environment's network settings. For a stream of several hours, scout first: download the sound alone (`yt-dlp -f bestaudio`), run `analyze.py` on it, choose the moments, then fetch only those minutes in full quality (`yt-dlp --download-sections "*1:12:00-1:16:00"`, one minute extra on each side) and analyse that file for the edit.

```bash
python3 S/scripts/analyze.py <footage folder or files> --out work        # --lang tl for Tagalog/Taglish
```

Then actually go through it:
1. `work/index.md`: all sources, duplicates, which ones are already edited.
2. **Every** `story.md`, to the end. For long recordings read part by part and note candidates as you go. Lines marked (?) with a "second listener" under them are unclear: two recognisers disagree. Before such a line, a name or slang goes into a hook, a caption or your reasoning, get more opinions with `look.py work/<source> --hear 32.2 36.0`.
3. **Every** contact sheet. Physical comedy, faces and visual jokes exist only there.

`index.md` lists the loudest reactions. It is a map, not a ranking. The best line of a stream is often the quiet one.

Speed, measured on 2 cores: short clips a bit less than their own length, long recordings 15 to 20 minutes per hour. More cores are faster. Commands are cut off after 10 minutes, so run anything longer in the background and check on it. Start with the part the brief names. Nothing is measured twice: run it again after adding files and only the new ones are done.

## 3. Find the moments

Read `references/picking.md` and the matching part of `references/niches.md`.

1. List payoffs from the whole footage: at least 8, or 1 per 10 minutes of a long recording. At least 3 must come from outside the loudest-reactions list.
2. For the best 4 to 6, look closely:
   ```bash
   python3 S/scripts/look.py work/<source> 72.0 101.5       # pictures + words + sound on one page
   ```
   Look at the image. Is there a face? Does it change? Is the line as good spoken as written?
3. Fill a candidate card for each in `picks.md`.
4. Three gates: payoff, stranger, brief. Fail one, drop it.
5. Head-to-head in pairs, both orders. The better **ending** wins ties.

## 4. Build the flow

Read `references/flow.md`. Write into `picks.md`, before touching the plan:

- The contract: what the hook asks, how the middle delays, what the payoff answers. All about the same thing.
- Three different openings. Choose one. Say why.
- The beats, joined by "but" or "so".
- The context ledger: for every beat, what must the viewer already know, and do they?

Then write `edit/<clip name>/plan.json`, one folder per video (`references/plan-format.md`). Each beat names words (`"say": "w47-w60"`) or, for moments without talking, seconds (`"time": [32.8, 37.4]`). Start and end beats at the `|w47` marks in the story sheet: those are natural gaps, where a cut hurts no word.

## 5. Cut

```bash
python3 S/scripts/cut.py plan.json
```

Read the cut sheet aloud, top to bottom, as if it were a script.
- Does it make sense with nothing but these words and what the pictures show?
- Every **RISKY** edge, and every tight edge that "sounds like" something else: fix it now (`references/cutting.md`).
- The hook's first word and the payoff's last word must be **clean** edges.
- Check "could also trim" and "kept a pause" notes. Decide each one.
- **"STOP, the plan points at the wrong words"**: the footage was analysed again and the word numbers moved. Use the new numbers it prints.

Repeat until the sheet reads like a story. This is cheap. Rendering is not.

## 6. The stranger test (before rendering)

The words on the cut sheet plus the title are all a viewer gets. If you can start a fresh helper agent, give it only the cut sheet text and the title, not the footage or your reasons. Otherwise put your notes away and answer from those words alone:

1. What is happening, and who wants what?
2. What question do I have after 3 seconds?
3. Where would I swipe away?
4. Was the question answered? Was it worth it?
5. What would I comment?

A wrong answer to 1, no question at 2, or "no" at 4 means: back to step 4. Don't explain it away.

## 7. Finish

Read `references/finishing.md`. The user's own style beats the built-in look; `export_style.py` hands the finished cuts to it.

```bash
python3 S/scripts/render.py cuts.json --out draft.mp4 --draft     # half size, quick
python3 S/scripts/check.py draft.mp4                              # also writes draft.sheet.jpg: the whole video, two pictures a second
```
Look at the sheet from left to right: is the speaker in frame, title readable, captions right and off the faces, important object visible, no face missing in the last picture? Fix names and numbers in `captions.fix`. Then sounds and music. Then the full render without `--draft`.

## 8. Check, fix, check again

```bash
python3 S/scripts/check.py final.mp4
```
- **FIX** lines: solve every one, render again.
- **LOOK** lines: look, then decide. One honest reason each.
- Open `final.sheet.jpg` again, then `final.joins.jpg`: the picture on both sides of each cut, with the sound under it. No half blinks, no doubled captions, no sound sliced at the red line.
- Watch it in your head at speed from `final.script.txt`: first second, second 5 to 8, the beat before the payoff, the last frame.

Then one last question: *if this were in my feed between two great videos, would I stay?* If not, name the weakest 3 seconds and fix those. Stop after three rounds and tell the user what still bothers you.

## 9. Deliver

Send the video, and in a few lines:
- **Why this clip:** the retell sentence and the comment you expect.
- **Title** (use the `human-shorts-titles` skill if available), **description**, **one pinned-comment question**.
- **Posting rules** from the brief: tags, phrases, paid label.
- Anything you are unsure about: a name you couldn't confirm, a rule only they can judge.
- The runner-up clip in one line, in case they want another.

Don't promise views.

## 10. Learn

Keep `clip-log.csv` in the campaign folder (in the repo if there is one, so it survives):

```
date,campaign,file,niche,payoff_type,opening_type,length_s,first_word_s,title,expected_comment,views,viewed_pct,avg_viewed_pct,likes,comments,notes
```
Add a row per delivered clip. When the user shares results, fill in the numbers and compare **within the same account**: which openings, lengths and payoff types beat the others? Below about 10 posts say "too early to tell". When a pattern holds, propose it as a new line for `references/house-rules.md`. Real results beat every rule in this skill.

## Quick fixes for common complaints

| User says | Usually means | Go to |
|---|---|---|
| "Words are cut off" | A hand-typed time, or another tool re-timed the ranges | 5, `cutting.md` |
| "It's boring" | Wrong moment, or 5 to 8 s is empty | 3, then the clock in `flow.md` |
| "I don't get it" | A missing fact, or a pronoun without its owner | context ledger |
| "Weak hook" | It starts at the beginning instead of at the best line | openings in `flow.md` |
| "Ending is flat" | It goes on after the peak, or the payoff answers another question | contract, endings |
| "Looks AI" | Even rhythm, effects without reason | `finishing.md` section 7 |
| "Too short / no context" | Setup was trimmed to save seconds | put back the one line it needs |

## Files

- `references/picking.md` how to find and choose the moment
- `references/flow.md` hook, order, pauses, payoff, two worked examples
- `references/cutting.md` clean cuts, pace, jump cuts, loud rooms, languages
- `references/niches.md` streamers, podcasts, stand-up, card breaks, sports, brands and more
- `references/brief.md` campaign rules, brief.json, paid label, honesty
- `references/finishing.md` framing, title, captions, zooms, sound, other styles
- `references/plan-format.md` every setting of plan.json
- `references/house-rules.md` this user's standing rules
- `references/research.md` evidence and sources
