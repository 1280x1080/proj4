---
name: color-flash-sfx
description: Use when adding whole-screen color flashes or sound effects (SFX) to any short-form edit (YouTube Shorts, Reels, TikTok, any campaign), to decide where they go, which color, how long, and how to sync them to spoken words, cuts and actions.
---

# Color flashes and SFX: where, which and when

Rules measured frame by frame from 5 reference edits that the user picked for their SFX and
flash timing: 38 strong flashes and their audio. They apply to **any** video or campaign; the
references just happened to be IRL clips. Numbers are at 60fps; convert to frames for other
frame rates.

A **color flash** here means a **whole-screen** tint (the full frame goes green, red, white and
so on for an instant), not coloring one object.

## The core idea

Flashes and SFX are **punctuation for what is being SAID and what is HAPPENING**. They land on
the one word or moment the viewer should feel. They don't land on a beat grid or a timer, and
not on every sentence.

## Step 1: Map the moments (before touching effects)

Get word-level timing: auto-captions in the editor give each word's start, or read it from the
waveform. Then list candidate moments and give each one a type:

| Type | What it looks like | Gets |
|---|---|---|
| **Keyword punch** | the word that carries the joke or claim: a name reveal ("ISHOWSPEED"), an answer ("YES!"), a bold claim ("I DON'T RACE", "I may be BIG"), a label ("CHINESE") | **colored flash + SFX** |
| **Impact** | a hit, slam, fall, collision, sudden move | **red (or white) flash + heavy SFX** |
| **Reaction** | "???", "OH MY GOD", a swear, a shocked face | colored flash + SFX, or SFX alone |
| **Scene / time / place jump** | a cut to a new location or a later moment ("after getting RKO") | **white flash + SFX** (the flash hides the jump cut) |
| **Hook / title card** | the opening title or text card popping in, the music drop | SFX (+ a flash if it's the first big moment) |
| **Cut to a new shot on a reaction word** | "OKAY", "LET'S GO" on a fresh angle | **SFX only** |
| **Action without dialogue** | someone falls, gets lifted, a zoom-blur or whip transition | **SFX only** |
| **Ending punchline** | the final caption or arrow reveal ("TOP SPEED: 2 MPH") | SFX (flash optional) |

Skip filler words, calm explanation, and the middle of sentences.

## Step 2: Pick which moments get a flash

- **Rate: about 1 flash every 5 seconds** (1.1–1.9 per 10s across the references; median gap
  5.2s; 90% of gaps are 1.9–12s). A 45s video has about 5–11 flashes.
- **Never closer than about 1s apart**, and not the same color twice within 3s.
- **The first flash comes early,** between 1.3s and 5s, on the hook's punch word or the music drop.
- **Something hits near the end:** a flash, or SFX on whoosh/blur transitions and the punchline,
  within the last ~5s.
- Spread them out unevenly. Cluster them where the story peaks and leave quiet stretches
  without any. Never space them on a fixed timer.
- When there are more candidates than slots, keep the strongest in this order: impact > keyword
  punch > scene jump > reaction.

## Step 3: Choose the color

0. **House rule (user 2026-12-29): word captions are only white / cyan / yellow / green, random. Never color a caption red to match a flash.** The flash color follows the meaning.
1. **If the captions highlight the keyword in a color, the flash uses that same color.** This
   held in every reference: green "ISHOWSPEED" got a green flash, red "I DON'T RACE" a red one,
   red "BIG" a red one. It links the word and the flash together.
2. If the captions aren't colored, pick by meaning:
   - **red:** impact, conflict, "no", danger, anger, a confrontational claim
   - **green:** yes, hype, a name reveal, a win, agreement
   - **yellow:** shock, confusion, loud chaos
   - **purple / pink: NEVER** (user 2027-01-01). Hit, blasted, lost = red + boom + fah
   - **blue / cyan:** cool, cold, calm surprise
   - **white:** scene, time or place jumps, and the biggest reveals. About 58% of reference
     flashes were white, so it's the default for transitions.
3. Mix colored and white. If almost every flash is white, the edit loses the word links.

## Step 4: Timing and shape of the flash

- **Starts exactly on the first frame of the keyword**, meaning the start of its first syllable.
  On a scene jump, it starts on the first frame of the new shot. Never before the word.
- **Instant on, with no fade-in.** It reaches full strength within 1–3 frames (≤50ms).
- **Holds about 0.1s, then fades out.** It is at about half strength by ~0.25s and gone by
  ~0.35s. The total visible length is about **200ms** (middle 50%: 150–235ms). Never hold it
  over 0.4s.
- **Strength:** colored flashes are heavy. The picture is still faintly visible through them,
  roughly 60–80% opacity. White transition flashes can briefly hit nearly full white.
- **Whole frame:** a full-screen color layer above the video but **below captions and the
  watermark**, so the keyword stays readable through the flash.
- If the user has a saved flash effect or script (for example in CapCut), use it and only change
  color, start frame and length. Otherwise use a full-frame solid color layer with an instant in
  and a quick fade out.

## Step 5: SFX timing and choice

- **A hit at 0.0s.** All 5 references open with an SFX on the very first frame.
- **Every flash gets an SFX** (about 85% in the references). The SFX starts on the same frame as
  the flash, up to about 2–5 frames (≤0.1s) after it. Never noticeably before.
- **Match the weight:**
  - impact, red flash, big white reveal → **deep boom / impact / bass hit**
  - colored keyword flash → **punchy hit, pop, or ding**
  - scene jump → **whoosh into a hit**
  - confusion / "???" → **awkward or comedic sound**
  - zoom-blur or whip transition → **whoosh**
- **SFX without a flash:** cuts to a new shot on a reaction word, physical actions (falls,
  lifts, slams), text or title cards popping in, blur transitions, and the ending punchline.
- **Density follows the energy.** Calm clips had about 0.5–1 loud hit per 10s and chaotic ones
  about 4–5. Raise it at peaks and drop it in setup stretches.
- **Sync to the word, not the sentence:** the SFX lands on the keyword's first syllable.
- **Keep speech audible.** Bass booms can sit under talking. Avoid long, bright SFX over
  important words, and lower SFX volume when someone is mid-sentence.
- If there's music, its drop or entry can land on the first flash (one reference brought the
  music in on its first red flash).
- **Vary the sounds.** Don't use the same SFX on back-to-back moments.

## Step 6: Check the export

After exporting, run:
```
python3 scripts/check_flash_sfx.py edited.mp4
```
It finds every whole-screen flash and loud hit and reports:
- each flash's time, length and color, and whether it has an SFX
- flash rate against the target of one every ~5s
- first flash too late, nothing hitting at the end
- flashes under 1s apart, the same color twice in a row
- flashes held too long, almost all white, no SFX at 0.0s

Then watch the flagged spots. The script checks timing and counts. It can't tell whether a flash
sits on the *right* word, so verify that against the captions.

## Common mistakes (what makes it look AI or amateur)

- Flashes on a fixed interval, or on every sentence.
- The flash or SFX landing **before** the word, or at the end of the sentence instead of on the
  keyword.
- Slow fade-ins; flashes longer than 0.4s.
- A random color that doesn't match the caption color or the meaning of the moment.
- The flash covering the captions.
- The same SFX over and over; SFX drowning out the punchline.

Source: the user's 5 reference edits (Dec 2026), measured automatically and confirmed by
looking at frames. Add more references to refine the numbers.
