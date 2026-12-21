---
name: human-shorts-titles
description: Use when writing the title and description for a YouTube Short (or Reel/TikTok), so they fit the video's niche and sound like a real creator wrote them, not an AI. Data-backed by 92k real Shorts.
---

# Human-sounding Shorts titles and descriptions

Real creators write titles like a text to a friend: short, specific, a little lazy, often a
reaction. AI writes like a movie trailer. This skill is built on YTShorts-92K, which has 92,654
real Shorts from 340 channels. The numbers are in `references/findings.md`.

Files:
- `references/examples.jsonl`: 575 real titles (no tags) that did about 1.5x or better than
  their own channel's median, grouped by topic.
- `references/description_examples.jsonl`: 148 real descriptions from high performers, with
  their titles.
- `scripts/check_titles.py`: scores titles and descriptions for AI tells and data red flags.

## Step 1: Work out the video and its niche

Before writing anything:
1. **Describe what actually happens, in one plain sentence**, for yourself only. Name the
   subject, the action and the payoff. Example: "guy tries to jump a puddle, lands in it, his
   friend loses it".
2. **Name the niche precisely.** Not just "funny" but, for example, "fail compilation clip",
   "gaming rage moment", "animated what-would-happen-if science", "cat reaction". If the user's
   channel or earlier uploads are available, look at their past titles and match their voice
   (caps habits, emoji habits, lowercase or not).
3. **Map it to the nearest dataset topic** to pull examples and norms:
   `Comedy / Entertainment`, `Challenges / Pranks / Family`, `Science / Education`,
   `Animation`, `Tech / Gaming`, `Sports`, `Animals`, `Food / Cooking`, `Lifestyle / Vlog`,
   `Beauty / Fashion`, `DIY / Art / Craft`, `Fitness / Health / Medical`.
4. **Note who made the footage.** If the clip is not the user's own (a reposted, compiled or
   featured clip), record the original creator's handle. That is the only common reason to
   use an @.

## Step 2: Title

1. Read 15–20 real examples from the topic:
   `grep '"topic": "Comedy' references/examples.jsonl | shuf -n 20`
   Copy their *rhythm*, not their words. `x_channel_avg` is how many times its channel's median it got.
2. Write 8 candidates, each in a different style:
   - **Reaction line:** what a viewer would comment. "bro did it AGAIN 😂", "I was humbled"
   - **Deadpan description:** state what happens and undersell it. "Right in the face… twice 😂"
   - **First person:** "I HATE UNO NOW…😭", "I tried the viral egg hack"
   - **He/she/they story:** "he really thought the door was open 💀"
   - **"How…" / which-one:** "Which Chair Is The Strongest?", "How Cheese Gets Its Official Stamp"
   - **Instruction / dare:** "DONT CHECK THE SOUND 😅", "wait for the dog"
   - **Cut-off cliffhanger:** "This Two Ingredient Rocket Flies Like A..."
   - **POV / When:** use sparingly; it's rare in real titles.
3. Run the checker and drop anything under 85:
   `python3 scripts/check_titles.py --topic "Comedy" --similar "title 1" "title 2" ...`
4. Pick based on what the clip shows, not on the score. Give the user a top pick plus 2 alternates.

### Title rules
- **No hashtags and no @mentions in the title, ever.** Titles with an @ did about 13% worse
  within the same channel, and titles with 1–2 hashtags about 5–6% worse. Anything that needs a
  tag or credit goes in the description.
- **Never use the AI words:** unveil, delve, embark, journey, ultimate, epic, incredible,
  amazing, hilarious, stunning, breathtaking, mind-blowing, captivating, mesmerizing, "you won't
  believe", "the art of", "secrets of", "ever wondered", "dive into". Each appears in 0–0.3% of
  real titles.
- **No "Hook: Explanation" colon titles** (1.6% of real titles) and **no em dashes** (0.4%).
- **About 6 words** (median 34 characters). 3–13 words is fine; 1–2 words did about 9% worse.
- **One emoji, or one emoji repeated** (😭😭), usually at the end. 💀 😭 😂 🤯 😱 are the common
  ones. Never 3+ different emojis.
- **Up to one CAPS word for emphasis** ("bro did NOT see that"): about +10%.
- **Prefer frustration, loss, or "it went wrong" over hype.** Angry or sad-toned titles and
  plot-twist hooks beat cheerful or "satisfying" ones.
- **At most one "?" or "!".** Questions and "!!" did slightly worse.
- **Be specific.** A concrete noun (Nokia, UNO, wasp nest, $1,500 water dispenser) beats "this
  thing". Numbers and money amounts helped (+4%, +14%).
- **Lowercase is fine** in Comedy, Lifestyle, Beauty and DIY.
- **Never claim something the clip doesn't show.**

### On-screen hook text (the title burned into the video) — user's lessons, 2026-12-21
The on-screen text is the hook. It must create a "WAIT, WHAT?" in the first second, so the viewer
has to watch to find out. Rules learned from the user's own rewrites:
- **Lead with the contradiction, not the plain action.** Name WHO they are when it clashes with
  WHAT they do. "she ate meat for $250" -> viewer thinks "so what, normal". "Vegan ate MEAT for
  $250" -> "a VEGAN ate meat??" -> must watch.
- **Put the action in the place where it's forbidden.** "Bro ate his DOG in a VEGAN class":
  the setting (vegan class) makes the act (eating meat, and worse, his dog) insane, and the
  viewer wants to see the room's reaction.
- **Hint at the consequence, hide the cause.** "Bro is going to hell" / "Bro aint gonna see the
  gate": a verdict with no reason. The viewer needs the whole video to learn what he did.
- **Hide the reveal behind a CAPS pronoun.** "Bro interrupted the class for THIS": THIS is not
  explained, but the caps say the reason is insane.
- **Tease, don't spoil the payoff.** "and then this happened..." beats telling the ending
  ("and never got paid").
- **Talk like a viewer:** "Bro", "fr", "aint". Short, casual, slangy.
- **Use several colours, not one** (user 2026-12-21): ONLY lime green, red and light cyan.
  Light cyan = who (Bro / Vegan), red = the bad/insane word (MEAT, DOG, hell, THIS), lime green =
  money or the clash/action word ($250, VEGAN, interrupted). Keep the user's emoji choice.
- Test: read it as a stranger. If the reaction is "ok, and?", rewrite it until it is "WAIT WHAT?".

## Step 3: Description

Read 5–10 from the same topic first:
`grep '"topic": "Comedy' references/description_examples.jsonl | shuf -n 8`

Shape: **1–3 casual sentences, then tags only if needed.**
- **Aim for 25–100 words.** Having a description helped about 6%, and 25–100 words did best.
  Under 25 words did slightly worse.
- Write like the creator talking: add the detail the title held back, a quick reaction, or a
  question viewers can answer in the comments ("would you have kept walking?"). Don't repeat the
  title word for word, and don't summarize the whole clip.
- No AI words, no em dashes, no "watch till the end", no "smash that like button".

### When to use @ (description only)
Use one only when it is actually needed:
- **Credit:** the footage is someone else's. Put the original creator's handle in a credit line
  (`🎥 @handle`). Required whenever the clip isn't the user's.
- **A featured person or collab** who has a channel, when the user wants them tagged.
Otherwise use no @. Never make up a handle: if the creator is unknown, ask the user or leave
the credit out and say so.

### When to use # (description only)
- Default is **none**. Add them only when they help people find *this niche*.
- If you use them: **3–5 specific tags** that name the subject, game, series or format
  (`#minecraft`, `#glassdoor`, `#whatif`, the user's series tag). 3–5 tags did best (+8.5%);
  6–10 did slightly worse.
- **Never use generic tags:** #shorts #viral #fyp #foryou #trending #funny #comedy #shortsfeed
  #subscribe. They say nothing about the niche. #shorts in titles did about 7% worse.
- Tags go on the last line, after the sentences.

Check it: `python3 scripts/check_titles.py --desc "the full description"`

## Output to the user

```
Title: <top pick>
Alternates: <alt 1> / <alt 2>
Description:
<sentences>
<credit line, only if needed>
<3–5 niche tags, only if useful>
```
Add one line on why the @ or # are there, or say that none were needed.

## Before / after

| AI-sounding | Human |
|---|---|
| Unveiling The Most Hilarious Cat Fail: A Comedy Gold Moment! 😂🐱🔥 #shorts | he really thought he could make that jump 💀 |
| The Ultimate Prank Journey You Won't Believe!! | my brother fell for it AGAIN 😭 |
| Discover What Happens When You Drop A Phone From 100 Floors | I dropped my phone from 100 floors |
| Exploring the Fascinating Science of Black Holes | What if you fell into a black hole? |

Limits: these effects are correlations, mostly within ±10%, from a Jan 2025 – Apr 2026 snapshot.
They make titles sound human and avoid red flags. They don't guarantee views.
