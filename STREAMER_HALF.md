# STREAMER HALF

Editing style for short vertical videos (Shorts, Reels, TikTok). Two POVs of the same moment, one on top and one below. The on-screen title sits exactly on the line where they meet.

This file is complete: rules, all numbers, two real examples and the full render script. Follow it from top to bottom and you get the same edit.

```
 0    +----------------------+
      |      TOP POV         |   main person (facecam)
      |                      |
      |       caption        |   one word at a time, CapCut Montserrat
      | WHITE  LINE  1       |   title line 1 ends just above the cut line
cut --+----------------------+-- nothing is drawn here, the two pictures touch
line  | YELLOW  LINE  2  :'( |   title line 2 starts just below the cut line
      |                      |
      |     BOTTOM POV       |   gameplay, or the 2nd person's facecam
      |                      |
1920  +----------------------+
```

## 1. The rules in short
1. 1080x1920, 30 fps, 20 to 25 seconds. No bars, no border, no gap between the halves.
2. Both halves show the **same moment**, synced by sound.
3. Title font is **Bebas Neue**. Two lines, one above the cut line and one below it.
4. Line 1 normal words are **white**. Line 2 normal words are **yellow `rgb(251,255,0)`**.
5. Important words use one of **3 highlight colours**: red, lime or cyan. They keep their colour in both lines.
6. The title stays on screen the whole video. It never moves, and effects never cover it.
7. Order: Swoosh IN, hook with riser, camera flash, story, payoff. No end card.

## 2. What you need
**Tools:** ffmpeg, Python 3, `pip install numpy opencv-python pillow faster-whisper`

**Files**, all found by file name in the folders you list under `assets`:

| File | Used for | Where |
|---|---|---|
| `BebasNeue-Regular.otf` | on-screen title | whop ai v2 > EDITING RESOURCES V2 > FONTS (also free on Google Fonts) |
| `CapcutMontserrat.ttf` | captions | private pack. If it is missing, Montserrat Bold is the closest |
| `riser sfx.mp3`, `camera flash sfx.mp3`, `akward sfx.mp3`, `ding sfx.mp3` | sounds in every video | EDITING RESOURCES V2 > SFX, or the private pack |
| `kaching-sound-fx.mp3`, `money sfx.mp3`, `shock sfx.mp3`, `metal-gear-solid-alert-sound-effect.mp3`, `slap-sound-effect-funny-memes.mp3` | sounds for special moments | EDITING RESOURCES V2 > SFX |
| `Ts Pmo.mp3` | background music | songs folder |
| `capcut_nightview_sharpen.py` + `capcut_nightview.cube` | Night View + Sharpen filter, on every video | repo `anims/capcut_nightview_sharpen/` |
| `popup_punch.py` + the pop-up images | aggressive pop-ups | repo `anims/capcut_popup_punch/`, images: EDITING RESOURCES V2 > IMAGES > IMAGE POP UPS |
| `cuts.py` | measures every cut | repo `.claude/skills/clean-cuts/scripts/` |
| `1f62d.png` | emoji in the title | Apple emoji as a square see-through PNG, named by its code (1f62d = 😭, 1f480 = 💀) |

**Footage:** the full stream recording of each person, 1080p or better. Never use a finished Short as the source.

## 3. Pick the layout

| | A: facecam + gameplay | B: two streamers |
|---|---|---|
| Use when | the action happens in the game | two people talk or react |
| Top | streamer facecam, 1080x**800** | main person's facecam, 1080x**960** |
| Bottom | gameplay, 1080x**1120** | other person's facecam, 1080x**960** |
| Cut line (`split`) | y = **800** | y = **960** |
| Caption centre (`caption_y`) | y = **1060**, on the gameplay | y = **835**, on the top person's chest |

- Top is always the person the title is about.
- In layout A, both halves can come from one recording (facecam corner + game).
- **Who talks must be clear without sound** (blind viewers 2026-12-27: "who is saying which line?"): the word stands in the half of the speaker (`caption_y` top, `caption_y_low` bottom), and each person gets a name label (`labels`, top y 88, bottom y 1540) for the first 1.5 s.
- **Show the game when they talk about it.** The bottom half does not have to stay on one facecam: while the top person talks about something in the game, the bottom shows the game, then it goes back to the friend for the answer. Build it once with ffmpeg as one bottom file with the same clock (`campaigns/dec30_set10/specs/half/make.py`).
- Three people in the call: the one with the punchline is seen, from that person's own recording. Check who really talks: voice pitch (a man about 110 to 150 Hz, a woman about 180 to 280 Hz), loudness of the line in every recording, lips.
- If the caption would cover a mouth or important game text, move `caption_y`. Keep the caption at least 25 px away from the title.

## 4. Make the video, step by step
Save the script from section 14 (run this next to this file):
```bash
sed -n '/^```python$/,/^```$/p' STREAMER_HALF.md | sed '1d;$d' > streamer_half.py
```

**Step 1. Choose the moment.** One clear story that a stranger understands without context. It needs a strong reaction and a payoff.

**Step 2. Sync the two recordings** (skip if both halves use the same file). `120` = a second in recording A where **both people talk** in the next 40 seconds:
```bash
python3 streamer_half.py sync A.mp4 B.mp4 120
```
You normally get **two** numbers, because each person hears the other one late over the call.
- Sound comes from A (normal case): use the **lowest** number as `offset` of B. Then B's lips match B's voice.
- Sound comes from B (`"audio": "bottom"`): use the **other** number.
- Then check it: make stills while B talks. The mouth must be open on open sounds and closed on m, b and p.

**Step 3. Get the word times** (example: second 120 to 170). Then read `words.json` and fix wrong words and names by hand:
```bash
python3 streamer_half.py words A.mp4 words.json 120 170
```
One entry is `[start, end, "word"]`, in seconds of recording A. A scream can be written as `[21.70, 22.36, "ahhh!"]`. Whisper is often wrong on screams and quiet words, so check those on the sound wave. If person B is quiet in recording A, run `words` on recording B and use: time in A = time in B minus `offset`.

**Step 4. Choose the cuts** (`segments`, section 8). Follow the clean-cuts skill (`.claude/skills/clean-cuts/SKILL.md`): the last word is heard completely, then 0.25 s of break, then the cut. Never change the meaning. If somebody goes on talking inside the break, write the segment as `[start, end, voice_off]`: the voice stops there, the picture stays.

**Step 5. Find the crops** (section 5). **Step 6. Write the title** (section 6). **Step 7. Plan the sounds** (section 10).

**Step 8. Write `spec.json`** (copy an example from section 13).

**Step 9. Check the cuts and stills first**, then render once:
```bash
python3 streamer_half.py cuts   spec.json
python3 streamer_half.py still  spec.json 0.5,3,8,15,20
python3 streamer_half.py render spec.json
```

**Step 10.** Go through the checklist in section 12.

## 5. Crops
`crop` = `[x, y, width, height]` in pixels of the source recording. The script scales it until the half is filled and cuts off the rest from the middle, so nothing is ever stretched.

- Facecam: only the camera picture. No stream border, chat, alerts or game around it. Go 2 to 4 px inside the edge.
- Head in the upper middle of the half. Eyes about 35 to 45 % from the top. The title covers about 85 px on each side of the cut line, so no mouth or chin there.
- Shape: top A = 1.35 : 1, bottom A = 0.96 : 1, both halves in B = 1.125 : 1.
- Gameplay: character and action in the middle. Leave out the facecam and game logos when you can.
- `zooms`: a slow push into something important, at most 1 or 2 per video. Zoom to about 80 to 85 % of the crop. It eases in and out over 0.25 s.

## 6. The title (Bebas Neue)

### Position
- Two lines, centred left to right. The cut line runs through the middle of the gap between them.
- Bottom of the line 1 letters = cut line minus half the gap. Top of the line 2 letters = cut line plus half the gap. Gap = 25 % of the font size.

### Font
- `BebasNeue-Regular.otf`. This font only has capital letters.
- Size **92**. If a line is wider than **980 px**, both lines get smaller together until it fits. Normal result: 75 to 92. Under 70, make the text shorter.
- Black outline, 8.5 % of the size (about 7 px). No shadow, no box, no glow.
- Emoji: once, at the end of line 2, 82 % of the font size.

### Colours

| What | Colour | Write it as |
|---|---|---|
| Line 1 normal word | white `rgb(255,255,255)` | `word` |
| Line 2 normal word | yellow `rgb(251,255,0)` | `word` |
| Red highlight | `rgb(240,30,40)` | `*word` |
| Lime highlight | `rgb(130,255,20)` | `^word` |
| Cyan highlight | `rgb(110,235,255)` | `%word` |
| Emoji | | `{1f62d}` |

### Which word gets which colour
- **Cyan = who.** The streamer's name.
- **Red = the bad, crazy or shocking part.** steal, 39, scammed, lost.
- **Lime = the win, the money or the twist.** V-Bucks, regretted, won.
- 2 or 3 highlights in the whole title, at most 2 per line, each colour once.
- Every line keeps at least 2 normal words, so the white and the yellow can be seen.
- Never highlight small words (the, and, to, it).

### Words
- One sentence that runs over both lines. Line 1 has 3 to 5 words, line 2 has 4 to 7.
- Say what happens, but not how it ends. It must be true.
- No full stop, no hashtag, no quotes.

Good:
```
Bro tried to *steal from
%Sydeon and instantly ^regretted it {1f62d}

%Sydeon's *39 year old sister
still gets ^V-Bucks for Christmas {1f62d}
```

## 7. Captions
- CapCut Montserrat, size 64. **One word at a time**, exactly when it is said.
- Black outline 5 px and two soft shadows.
- Colours change at random: yellow `rgb(253,254,27)`, cyan `rgb(7,253,253)`, green `rgb(130,255,20)`. Only these three, never red, never white (user 2026-12-24). Never the same one 3 times in a row.
- **All lowercase, no punctuation at all** (user 2026-12-23): no apostrophe, comma, point or star. `I'm` = `im`, `y'all` = `yall`, `f*ck` = `fck`. Names too. The script does it by itself. The title keeps its capitals.
- A word stays until the next word. In a pause it leaves 0.14 s after it ends.
- Animation "Color Bounce", 0.18 s: the word starts blurred sideways at 87 % width, grows to 109 % and settles at 100 %.

## 8. Structure
**The whole video is 15 to 25 s** (user 2026-12-23), unless the campaign rules ask for another length. Keep only the most entertaining segments.

| Part | Length | What |
|---|---|---|
| Hook | 2 to 3 s | the strongest reaction or line, taken from later in the clip. Starts exactly on the scream or first word |
| Camera flash | 0.3 s | lies over the cut from the hook to the story, and over every later cut where the talk, the scene or the time changes |
| Story | 12 to 18 s | from the beginning, in the right order. Pauses are cut out |
| Payoff | 2 to 4 s | the joke, win or answer. Stop right after it |

- The first segment is always the hook. The second one starts the story.
- 4 to 6 segments. Every cut is one of two kinds, and the script wants to know which: a change of topic, scene or time gets a camera flash (`camera_flash`), a pause taken out of the same talk is a plain cut without effect and sound (`jumps`).
- The hook may show the moment again later, but it must not give away the ending.
- Everything plays at **1.05x speed**, picture and sound. The voice gets 5 % higher, the music does not.

## 9. Effects
Only these. Every one covers both halves, but never the title or captions. Exact values per frame are in the script.

| Effect | When | How |
|---|---|---|
| **Swoosh IN** | first 0.5 s | each half slides down into place from 46 % of its height, with blur, and goes from 1.87x bright to normal |
| **Camera flash** | hook to story, and every cut where the topic, scene or time changes | 0.3 s, flickers and peaks at 6.8x brightness. It starts 0.15 s before the cut, so the cut hides inside it |
| **Colour flash** | special moments | whole screen turns to the colour at 80 %, then fades out evenly. Green and purple 0.5 s, red 0.42 s |
| **Night View + Sharpen** | always, on all footage (user 2026-12-24) | CapCut filter replica. Dark footage: `"light": 1.1` to `1.3` on that half lifts it first |
| **Aggressive pop-up** | 1 or 2 per video, on a reaction or a crazy line | image with background fills one half, swoosh in 0.3 s, fade out 0.6 s, its sound on the first frame. The other half and the title stay free |

Colour flashes:
- **Green `rgb(170,247,0)`** = win, yes, money, sweet moment
- **Red `rgb(255,0,0)`** = danger, shock, loss
- **Purple `rgb(161,20,222)`** = funny smack or hit
- About one per 5 s, never less than 1 s apart, none inside the hook.
- Strongest frame = first syllable of the key word, or the frame of the hit. Never before it.

## 10. Sound
**`level`** = loudest part of the sound compared with the normal voice, in dB. 0 = as loud as the voice.

| Sound | When | Level |
|---|---|---|
| `akward sfx.mp3` or `ding sfx.mp3` | always, 0.03 s after the first frame, on the Swoosh IN. Awkward for funny or fail, ding for nice | **+2** |
| `riser sfx.mp3` | under the whole hook. Stretched so that its end is the first frame of the camera flash | 0 |
| `camera flash sfx.mp3` (second 0.10 to 0.40) | starts with the camera flash | **+8** |
| `kaching-sound-fx.mp3` + green | win, "nice", money | -6 |
| `money sfx.mp3` + green, first 0.6 s | bribe, deal | -7 |
| `shock sfx.mp3` + red | shocking word | -6 |
| `metal-gear-solid-alert-sound-effect.mp3` + red | somebody notices something | -3 |
| `slap-sound-effect-funny-memes.mp3` + purple | funny smack | -2 |
| `ding sfx.mp3` + green | sweet or wholesome line | -8 |
| `akward sfx.mp3`, no flash | right after a joke, in the pause | -4 |

- The first three are made by the script. The others go into `events`.
- Every sound needs a reason: something is seen or said at that moment. 2 to 3 sounds per 10 s.
- All sounds stay under the voice, except the opening sound and the camera flash.
- If a word is spoken at the same time, go 2 to 4 dB lower or move the sound into the next pause.
- Not the same sound twice in a row.
- The loudest part of the sound lands on the strongest frame of the flash. The script does this, and it skips silence at the start of a file.

**Music:** `Ts Pmo.mp3` from its start, 11 dB under the voice, fades out over the last 0.4 s. If you cannot hear it on a phone, use -9.

**Voice:** low rumble cut under 80 Hz, light compression. The final mix is about **-14 LUFS**, peak under -1 dB.

## 11. Export
MP4, H.264, 1080x1920, 30 fps, CRF 16 (at most 14 Mbit/s), light noise removal, AAC 192k. A 25 s video takes about 1.5 minutes with 4 CPU cores.

## 12. Check before sending
- [ ] 15 to 25 s long
- [ ] Cut line runs exactly between title line 1 and line 2
- [ ] Title is Bebas Neue, line 1 white, line 2 yellow, 2 or 3 highlights
- [ ] Title readable on a phone, not over a mouth
- [ ] Both people: lips match their voice
- [ ] Hook starts right on the reaction. Riser ends where the camera flash starts
- [ ] Every caption word is right and shows when it is said
- [ ] `cuts` says "cuts ok": no cut-off words, 0.25 s break, camera flash on every change
- [ ] Story makes sense without context
- [ ] Every flash has its sound on the same frame, none before the word
- [ ] Music can be heard, every word is clear
- [ ] 1 or 2 pop-ups, never over something important
- [ ] Captions only yellow, cyan, green

**Mistakes that already happened**

| Mistake | Fix |
|---|---|
| 2nd person's lips half a second early | wrong number from `sync`. Use the lowest one (section 4, step 2) |
| wrong person in the bottom half | the one who SAYS the best line must be seen. Not sure who talks: compare the loudness of the line in every recording (it is relatively louder in the speaker's own one) and look at the lips frame by frame |
| facecam moved between two moments of one stream | look at every segment, not only the first one. Cut every part with its own crop and join them into one file per person |
| Captions of the 2nd person up to 1 s early | they were quiet in recording A. Take their word times from recording B (step 3) |
| Music not hearable | it was 20 dB under the voice. Use -11 |
| Camera flash not hearable | keep it at +8 and never lower it when somebody talks |
| Ding too late | the file starts with 0.14 s of silence. The script skips it |
| Purple word on purple flash | make that word white |
| Awkward or ding missing at the start | it always stays, also with a riser |

## 13. Three real examples
Example C is the newest one (with the clean-cuts rules, filter and pop-ups): copy that one. A and B are older, their cuts are shorter than the rule, so the script stops and tells you the right end.
Times are seconds in the source file. `at` = moment in the source, `seg` = which segment it is in (the first one is 0).

### Example A: facecam + gameplay (22 s)
Story: Sydeon gets asked for a bribe while a thief sneaks into her base. She screams, smacks him and locks the base.
```json
{
 "out": "example_a.mp4",
 "assets": ["/path/to/fonts", "/path/to/sfx", "/path/to/songs", "/path/to/emoji"],
 "split": 800,
 "top": {"file": "a_syd.mkv", "crop": [0, 768, 419, 310]},
 "bottom": {"file": "a_syd.mkv", "crop": [447, 130, 906, 940]},
 "segments": [[21.66, 24.45], [12.1, 15.55], [16.35, 27.0], [29.0, 31.15], [33.4, 35.2], [37.2, 39.4]],
 "zooms": [
  {"half": "bottom", "from": 22.75, "to": 24.5, "crop": [593, 220, 733, 760]}
 ],
 "words": "words.json",
 "title": ["Bro tried to *steal from", "%Sydeon and instantly ^regretted it {1f62d}"],
 "caption_y": 1060,
 "seed": 5,
 "music": {"file": "Ts Pmo.mp3", "start": 0, "level": -11},
 "opening_sfx": "akward sfx.mp3",
 "events": [
  {"at": 18.78, "seg": 2, "flash": "green", "sfx": "money sfx.mp3", "length": 0.6, "level": -7},
  {"at": 21.5, "seg": 2, "flash": "red", "sfx": "metal-gear-solid-alert-sound-effect.mp3", "level": -3},
  {"at": 33.54, "seg": 4, "flash": "purple", "sfx": "slap-sound-effect-funny-memes.mp3", "level": -2},
  {"at": 38.72, "seg": 5, "flash": "green", "sfx": "kaching-sound-fx.mp3", "level": -6}
 ]
}
```

### Example B: two streamers (24 s)
Story: Sydeon tells QuarterJade that her 39 year old sister gets V-Bucks for every occasion. The sound comes from the top person.
```json
{
 "out": "example_b.mp4",
 "assets": ["/path/to/fonts", "/path/to/sfx", "/path/to/songs", "/path/to/emoji"],
 "split": 960,
 "top": {"file": "b_syd.mkv", "crop": [40, 767, 350, 311]},
 "bottom": {"file": "b_qj.mkv", "crop": [22, 468, 378, 336], "offset": -0.571},
 "segments": [[23.35, 26.6], [14.1, 21.9], [28.25, 30.4], [35.82, 47.85]],
 "zooms": [
  {"half": "bottom", "from": 40.2, "to": 42.4, "crop": [49, 474, 323, 287]}
 ],
 "words": "words.json",
 "title": ["%Sydeon's *39 year old sister", "still gets ^V-Bucks for Christmas {1f62d}"],
 "caption_y": 835,
 "seed": 11,
 "music": {"file": "Ts Pmo.mp3", "start": 0, "level": -11},
 "opening_sfx": "ding sfx.mp3",
 "events": [
  {"at": 21.17, "seg": 1, "sfx": "akward sfx.mp3", "level": -4},
  {"at": 37.44, "seg": 3, "flash": "green", "sfx": "kaching-sound-fx.mp3", "level": -6},
  {"at": 40.98, "seg": 3, "flash": "red", "sfx": "shock sfx.mp3", "level": -6},
  {"at": 46.92, "seg": 3, "flash": "green", "sfx": "ding sfx.mp3", "level": -8}
 ]
}
```

### Example C: facecam + gameplay with pop-ups (24 s)
Story: Sydeon catches John with a gun in murder mystery. The round starts, Sydeon asks again why John has it, everybody looks for the murderer, they win.
```json
{
 "out": "md.mp4",
 "assets": ["/path/to/fonts", "/path/to/sfx", "/path/to/songs", "/path/to/emoji", "/path/to/popups", "anims/capcut_nightview_sharpen", "anims/capcut_popup_punch", ".claude/skills/clean-cuts/scripts"],
 "split": 800,
 "top": {"file": "md.mkv", "crop": [0, 768, 419, 310], "light": 1.25},
 "bottom": {"file": "md.mkv", "crop": [450, 60, 900, 933], "light": 1.12},
 "segments": [[0.6, 3.53], [4.7333, 7.6033], [8.8333, 10.4373, 10.1533], [11.6667, 14.6057, 14.3217], [15.8333, 22.9733], [24.2, 28.44], [29.6667, 33.5217, 33.2367]],
 "title": ["%Sydeon caught Masayoshi", "with a *GUN in ^murder ^mystery {1f62d}"],
 "caption_y": 1060, "seed": 33, "words": "words.json",
 "music": {"file": "Ts Pmo.mp3", "start": 0, "level": -11},
 "opening_sfx": "akward sfx.mp3",
 "camera_flash": [4, 5, 6], "jumps": [2, 3],
 "events": [
  {"at": 12.4467, "seg": 3, "flash": "green", "sfx": "ding sfx.mp3", "level": -5},
  {"at": 16.9733, "seg": 4, "sfx": "metal-gear-solid-alert-sound-effect.mp3", "level": -7},
  {"at": 22.2333, "seg": 4, "flash": "red", "sfx": "fahhh sfx.mp3", "level": 0, "length": 1.1},
  {"at": 28.22, "seg": 5, "popup": "speed trying not to scream.jpeg", "sfx": "vine-boom.mp3", "level": -4},
  {"at": 31.2067, "seg": 6, "flash": "green", "sfx": "kaching-sound-fx.mp3", "level": -4},
  {"at": 32.6867, "seg": 6, "popup": "squid game celebration.jpeg", "sfx": "correct sfx.mp3", "level": -6}
 ]
}
```

### All fields
| Field | Meaning |
|---|---|
| `out` | name of the finished video |
| `assets` | folders with fonts, sounds, songs, emoji and footage |
| `split`, `caption_y` | cut line and caption position (section 3) |
| `top`, `bottom` | `file`, `crop`, `light` (1.1 to 1.3 for dark footage), for the second recording `offset`, and `mirror`: numbers of the segments in which this half is flipped left-right (against duplicate detection, never with text or logos in the picture) |
| `audio` | `"top"` (normal) or `"bottom"`: whose sound is used |
| `segments` | `[start, end]` or `[start, end, voice_off]` in the order they play. The first one is the hook |
| `camera_flash`, `jumps` | numbers of the segments that start with a camera flash (a change) / with a plain cut (same talk). Segment 1 gets riser + flash by itself |
| `caption_y_low` | caption position for the person in the BOTTOM half (1118 with split 960). In the words file such a word gets a 4th value: `[5.25, 5.31, "I", "low"]`. So every word stands in the half of the person who says it |
| `hook_flash` | `false` = the video starts with the story itself and the first cut is the same talk: no riser and no flash on segment 1 (put 1 into `jumps`) |
| `labels` | `[{"seg": 2, "from": 11.0, "to": 13.3, "text": "*ALT + F4 closes the game*", "y": 88}]` short fixed text for one missing fact or a time jump ("*19 minutes later*"), at most about 28 letters. At the top (`y` 88): the bottom is covered by the Shorts title and buttons |
| `zooms` | `half`, `from`, `to`, `crop` |
| `words`, `caption_colors`, `seed` | word file, fixed colour for a word (write it in lowercase), another number = other random colours |
| `title` | the two lines with `*` `^` `%` marks |
| `music` | `file`, `start`, `level` |
| `opening_sfx` | awkward or ding |
| `events` | `at`, `seg`, `sfx`, `level`, and if wanted `flash` (green, red, purple), `popup` (image name, `half`: top or bottom) and `length` in seconds |

## 14. The script
Save it as `streamer_half.py` (command in section 4). It writes helper files into `_tmp` next to the spec.

```python
#!/usr/bin/env python3
"""Streamer Half renderer.
  python3 streamer_half.py sync A.mp4 B.mp4 120        -> clock difference B - A, checked from second 120 on
  python3 streamer_half.py words A.mp4 out.json 20 60  -> word times from second 20 to 60 (faster-whisper)
  python3 streamer_half.py render spec.json            -> the video
  python3 streamer_half.py still spec.json 1.5,9.9     -> single frames to check before rendering
  python3 streamer_half.py cuts spec.json              -> only the clean-cuts check (full last word + 0.25 s, camera flash when the context changes)
Needs: ffmpeg, python3, numpy, opencv-python, pillow (words also needs faster-whisper)."""
import sys, os, json, re, random, subprocess
from multiprocessing import Process
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, SPEED, SR = 1080, 1920, 30, 1.05, 48000
ff = lambda *a, **k: subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True, **k)
def pcm(f, ss=0, t=None, sr=SR, ch=2, af='aresample=async=1:first_pts=0', pre=()):
    o = subprocess.run(['ffmpeg', '-v', 'quiet', *pre, '-ss', str(ss), '-i', f, *(['-t', str(t)] if t else []), '-vn', '-af', af, '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(o, np.float32); return x.reshape(-1, ch) if ch > 1 else x

if sys.argv[1] == 'sync':
    a, b, t0 = pcm(sys.argv[2], sr=8000, ch=1), pcm(sys.argv[3], sr=8000, ch=1), int(float(sys.argv[4])); q = a[t0 * 8000:(t0 + 30) * 8000]; n = 1 << int(np.ceil(np.log2(len(b) + len(q))))
    c0 = int(np.abs(np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(q, n)), n)[:len(b)]).argmax()) / 8000 - t0; got = []             # rough: 30 s against the whole file
    for t in range(t0, t0 + 40):                                                # fine: every 2 s window, +-1.5 s around the rough result
        q = a[t * 8000:(t + 2) * 8000]; lo = int((t + c0 - 1.5) * 8000); w = b[max(0, lo):max(0, lo) + len(q) + 24000]
        if len(q) < 16000 or len(w) < len(q) + 24000 or lo < 0: continue
        m = 1 << 17; c2 = np.concatenate([[0], np.cumsum(w.astype(np.float64) ** 2)]); r = np.abs(np.fft.irfft(np.fft.rfft(w, m) * np.conj(np.fft.rfft(q, m)), m)[:len(w) - len(q) + 1]) / np.sqrt((c2[len(q):] - c2[:-len(q)]) * (q ** 2).sum() + 1e-9); i = int(r.argmax())
        print('second %d   offset %+.3f   match %.2f' % (t, lo / 8000 + i / 8000 - t, r[i])); got += [lo / 8000 + i / 8000 - t] if r[i] > .45 else []
    ok = [g for g in got if sum(abs(g - h) < .04 for h in got) > 1]             # seen in 2+ windows
    if ok: print('offset for the spec: %.3f  (lowest one)   other one: %.3f' % (np.median([g for g in ok if g < min(ok) + .04]), np.median([g for g in ok if g > max(ok) - .04])))
    else: print('no clear match: pick a second where both streams have the same talk')
    sys.exit()
if sys.argv[1] == 'words':
    from faster_whisper import WhisperModel
    a, b = float(sys.argv[4]), float(sys.argv[5]); s, _ = WhisperModel('medium.en', device='cpu', compute_type='int8').transcribe(np.array(pcm(sys.argv[2], a, b - a, 16000, 1)), word_timestamps=True, condition_on_previous_text=False)
    json.dump([[round(float(w.start) + a, 2), round(float(w.end) + a, 2), w.word.strip()] for z in s for w in z.words], open(sys.argv[3], 'w'), indent=0); sys.exit()

# ---------------------------------------------------------------- spec
SP = json.load(open(sys.argv[2])); HERE = os.path.dirname(os.path.abspath(sys.argv[2])); TMP = os.path.join(HERE, '_tmp'); os.makedirs(TMP, exist_ok=True)
FILES = {}
for root in [HERE] + SP.get('assets', []):
    for d, _, fs in os.walk(root):
        for f in fs: FILES.setdefault(f, os.path.join(d, f))
def asset(n):
    if n not in FILES and not os.path.exists(n): sys.exit(f'missing file: {n} (put it next to the spec or add its folder to "assets")')
    return FILES.get(n, n)
VEND = [s[2] if len(s) > 2 else None for s in SP['segments']]; SEG = [s[:2] for s in SP['segments']]      # [start, end] or [start, end, voice off]
E = list(np.cumsum([0] + [b - a for a, b in SEG])); LEN = E[-1] / SPEED; NF = int(LEN * FPS); SPLIT = SP['split']
def out(at, seg): return (E[seg] + at - SEG[seg][0]) / SPEED                    # source time -> time in the finished video
HOOK_CUT = out(SEG[1][0], 1); FLASH0 = HOOK_CUT - 0.15                          # camera flash: 0.15 s before the cut to 0.15 s after it
HF = SP.get('hook_flash', True)                                                 # false = the first cut is the same talk: no riser and no camera flash there
CF = [FLASH0] * HF + [out(SEG[i][0], i) - .15 for i in SP.get('camera_flash', [])]     # more camera flashes: segment numbers where the scene or the topic changes
EV = [dict(e, t=out(e['at'], e['seg'])) for e in SP['events']]
A0 = max(0, min(a for a, _ in SEG) - 1); A1 = max(b for _, b in SEG) + 1

# ---------------------------------------------------------------- title: Bebas Neue, the cut line runs exactly between line 1 and line 2
WHITE, YELLOW, RED, LIME, CYAN = (255, 255, 255), (251, 255, 0), (240, 30, 40), (130, 255, 20), (110, 235, 255)
def title():
    rows = []
    for i, ln in enumerate(SP['title']):
        r = []
        for w in ln.split(' '):
            m = re.fullmatch(r'\{([0-9a-f-]+)\}', w)
            r.append(('emoji', m[1], None) if m else (w[1:], None, dict(zip('*^%', (RED, LIME, CYAN)))[w[0]]) if w[0] in '*^%' else (w, None, YELLOW if i else WHITE))
        rows.append(r)
    size = 92
    while True:
        f = ImageFont.truetype(asset('BebasNeue-Regular.otf'), size); sp = f.getlength(' '); wid = lambda w: size * .84 if w[0] == 'emoji' else f.getlength(w[0].upper())
        tot = [sum(map(wid, r)) + sp * (len(r) - 1) for r in rows]
        if max(tot) <= 980 or size < 40: break
        size -= 1
    bb = f.getbbox('H', anchor='ls'); cap = -bb[1]; gap = round(size * .25); st = max(5, round(size * .085)); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    base = [SPLIT + cap // 2] if len(rows) == 1 else [SPLIT - gap // 2, SPLIT + gap // 2 + cap]                                   # baselines
    for r, t, y in zip(rows, tot, base):
        x = (W - t) / 2
        for w in r:
            if w[0] == 'emoji':
                h = round(size * .82); e = Image.open(asset(w[1] + '.png')).convert('RGBA').resize((h, h), Image.LANCZOS); im.alpha_composite(e, (round(x), round(y - cap / 2 - h / 2)))
            else: d.text((x, y), w[0].upper(), font=f, fill=w[2] + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255), anchor='ls')
            x += wid(w) + sp
    print('title size', size); return np.asarray(im)

# ---------------------------------------------------------------- captions: CapCut Montserrat, one word at a time, "Color Bounce"
CAPC = [(253, 254, 27), (7, 253, 253), (130, 255, 20)]                          # ONLY yellow, cyan, green, random per word (user 2026-12-24)
def clean(w):
    """caption text (user 2026-12-23): all lowercase, no apostrophes, commas or any other punctuation. $ % and the point inside a number stay, a dash becomes a space."""
    w = re.sub(r'(?<=\d)\.(?=\d)', '\x00', re.sub(r'[-\u2013\u2014/]', ' ', str(w)))
    return re.sub(r'\s+', ' ', re.sub(r'[^\w\s$%\x00]|_', '', w)).strip().replace('\x00', '.').lower()
def one_word(caps, cols, seed=7):
    """user 2026-12-29: never two words at once. A caption with several words is split (time shared by word length), and every caption ends when the next one starts"""
    r = random.Random(seed); caps = sorted(caps, key=lambda c: c[0]); o = []; last = []
    for i, c in enumerate(caps):
        t0, t1, ws = c[0], c[1], c[2].split(); nx = caps[i + 1][0] if i + 1 < len(caps) else 1e9
        if nx > t0: t1 = min(max(t1, t0 + .14 * len(ws)) if len(ws) > 1 else t1, nx)
        n = [len(w) + 2 for w in ws]; t = t0
        for k, w in enumerate(ws):
            e = t0 + (t1 - t0) * sum(n[:k + 1]) / sum(n); col = c[3] if k == 0 else r.choice([x for x in cols if x != last[-1]]); last.append(col); o.append((t, e, w, col, *c[4:])); t = e
    for i in range(1, len(o)):                                                  # very fast talk: every word stays at least 0.1 s, the next one comes a moment later
        a, b = o[i - 1], o[i]
        if b[0] - a[0] < .1: o[i] = (a[0] + .1, max(b[1], a[0] + .2), *b[2:])
    return [(c[0], min(max(c[1], c[0] + .1), o[i + 1][0]) if i + 1 < len(o) else c[1], *c[2:]) for i, c in enumerate(o)]
def captions():
    o = []; last = []; rng = random.Random(SP.get('seed', 7)); wd = json.load(open(asset(SP['words'])))
    for i, (a, b) in enumerate(SEG):
        ws = [w for w in wd if w[0] >= a - .02 and w[0] < (VEND[i] or b) - .05]
        for j, (s, e, txt, *low) in enumerate(ws):                                 # 4th value "low" = the person in the bottom half says it: the word stands there (caption_y_low)
            t0 = out(max(s, a), i); nx = out(ws[j + 1][0], i) if j + 1 < len(ws) else out(b, i); t1 = min(out(min(e, b), i) + .14, nx)
            if nx - t0 > .85: t1 = min(t1, t0 + .67)
            txt = clean(txt)
            if not txt: continue
            c = rng.choice([c for c in CAPC if not (len(last) > 1 and last[-1] == last[-2] == c)]); last.append(c)
            o.append((t0, max(t1, t0 + .11), txt, c, SP.get('caption_y_low', 1118) if low and low[0] else SP['caption_y']))
    return one_word(o, CAPC, SP.get('seed', 7))
def labels():
    """spec "labels": [{"seg": 1, "from": 20.0, "to": 21.4, "text": "*19 minutes later*", "y": 1700}]  short fixed text (a time jump, one missing fact), max about 28 letters"""
    return [(out(l['from'], l['seg']), out(l['to'], l['seg']), l['text'], tuple(l.get('color', CAPC[2])), l.get('y', 1700)) for l in SP.get('labels', [])]
CACHE = {}
def word(txt, col, ms):
    if (txt, col) not in CACHE:
        f = ImageFont.truetype(asset('CapcutMontserrat.ttf'), 64); b = f.getbbox(txt, stroke_width=5); w, h = b[2] - b[0] + 80, b[3] - b[1] + 80
        t = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(t).text((40 - b[0], 40 - b[1]), txt, font=f, fill=col + (255,), stroke_width=5, stroke_fill=(0, 0, 0, 255)); o = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for dx, dy, bl, al in ((1, 2, 4.2, .62), (0, 1, 1.9, .30)):             # two soft shadows
            s = Image.new('L', (w, h), 0); s.paste(t.split()[3], (dx, dy)); z = Image.new('L', (w, h), 0); o = Image.alpha_composite(o, Image.merge('RGBA', (z, z, z, s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v: int(v * al)))))
        CACHE[txt, col] = Image.alpha_composite(o, t)
    im = CACHE[txt, col]
    sx = np.interp(ms, [0, 17, 33, 50, 67, 83, 100, 117, 133, 150, 167, 183], [.865, .88, .93, 1, 1.06, 1.088, 1.08, 1.06, 1.04, 1.02, 1.005, 1]); bl = np.interp(ms, [0, 33, 67, 100, 117], [22, 16, 8, 2, 0])
    if abs(sx - 1) > 1e-3: im = im.resize((round(im.width * sx), im.height), Image.BICUBIC)
    a = np.asarray(im).astype(np.float32)
    if bl > .2: p = a.copy(); p[..., :3] *= a[..., 3:] / 255; p = cv2.GaussianBlur(p, (0, 0), sigmaX=float(bl), sigmaY=.01); p[..., :3] = np.clip(p[..., :3] * 255 / np.maximum(p[..., 3:], 1e-3), 0, 255); a = p
    return a
def paste(dst, a, x, y):
    h, w = a.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h); s = a[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); al = s[..., 3:] / 255
    dst[y0:y1, x0:x1] = (dst[y0:y1, x0:x1] * (1 - al) + s[..., 2::-1] * al).astype(np.uint8)

# ---------------------------------------------------------------- CapCut effects, measured values
SWOOSH = np.array([(0, .463, .1396, .0195, 1.869), (.017, .204, .1026, .0165, 1.869), (.033, .134, .0804, .0126, 1.857), (.05, .1, .0663, .0108, 1.851), (.067, .071, .0557, .0095, 1.827), (.1, .051, .0452, .0086, 1.797), (.117, .036, .037, .0075, 1.773), (.133, .024, .0313, .0059, 1.744),
    (.15, .016, .0255, .006, 1.703), (.167, .01, .0205, .0046, 1.658), (.183, .006, .0166, .004, 1.617), (.2, .004, .0134, .0036, 1.578), (.217, .003, .0105, .003, 1.537), (.233, .003, .0081, .0028, 1.494), (.25, .002, .006, .0026, 1.452), (.283, .001, .0032, .002, 1.366), (.3, 0, 0, .0015, 1.33), (.35, 0, 0, .0005, 1.215), (.4, 0, 0, 0, 1.121), (.45, 0, 0, 0, 1.043), (.5, 0, 0, 0, 1)])
def swoosh(im, t):                                                              # time, slide down, blur y, blur x (parts of the height), brightness
    sl, by, bx, g = [float(np.interp(t, SWOOSH[:, 0], SWOOSH[:, i])) for i in (1, 2, 3, 4)]; h, w = im.shape[:2]; o = im.astype(np.float32)
    if sl: o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, sl * h]]), (w, h), borderMode=cv2.BORDER_REFLECT)
    if by or bx: o = cv2.GaussianBlur(o, (0, 0), sigmaX=max(bx * h, .01), sigmaY=max(by * h, .01), borderType=cv2.BORDER_REFLECT)
    return np.clip(o * g, 0, 255).astype(np.uint8)
CAMFLASH = [(1.787, 4), (1.893, 6), (1.299, 2.7), (2.116, 6.8), (2.89, 10.1), (2.123, 6.5), (2.848, 9.4), (2.475, 8), (.884, 1.2), (2.543, 9), (5.01, 9.5), (6.431, 14.4), (6.756, 15.9), (5.992, 12.4), (4.169, 7.2), (1.564, 2.1), (1, 0), (1, 0)]   # brightness x, + per 1/60 s
FLASH = dict(green=((170, 247, 0), .5), red=((255, 0, 0), .417), purple=((161, 20, 222), .5))
def flash_alpha(t, dur):                                                        # t = 0 on the strongest frame
    t += 1 / 60; return 0 if t < 0 or t >= dur else .8 * t * 60 if t <= 1 / 60 else max(0, .8 * (dur - 1 / 60 - t) / (dur - 2 / 60))

# ---------------------------------------------------------------- Night View filter + aggressive pop-up (files from the user's "CapCut Animations Replicated")
NV = SP.get('filter', 'nightview') == 'nightview'                               # ON for every video (user 2026-12-24)
if NV: sys.path.insert(0, os.path.dirname(asset('capcut_nightview_sharpen.py'))); from capcut_nightview_sharpen import apply as nightview     # needs capcut_nightview.cube next to it
if any(e.get('popup') for e in SP['events']): sys.path.insert(0, os.path.dirname(asset('popup_punch.py'))); from popup_punch import prepare as popup_fit, frame_at as popup_frame
POPS = {}
def popup(f, h): return POPS.setdefault((f, h), popup_fit(cv2.imread(asset(f)), W, h)) if (f, h) not in POPS else POPS[f, h]                       # the whole image stays visible

# ---------------------------------------------------------------- picture
def box(n):                                                                     # only this part of the source is needed (crop + zooms + 8 px): makes everything much faster
    v = cv2.VideoCapture(asset(SP[n]['file'])); c = np.array([SP[n]['crop']] + [z['crop'] for z in SP.get('zooms', []) if z['half'] == n], float)
    x0, y0 = [max(0, int(c[:, i].min()) - 8) // 2 * 2 for i in (0, 1)]; x1, y1 = [min(int(v.get(3 + i)), int((c[:, i] + c[:, i + 2]).max()) + 8) for i in (0, 1)]; return x0, y0, (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
def prepare(n):                                                                 # a keyframe every half second, so jumping is fast
    s = SP[n]; x, y, w, h = box(n); key = f"{s['file']}|{s.get('offset', 0)}|{A0}|{A1}|{x},{y},{w},{h}"; kf = f'{TMP}/{n}.txt'
    if not (os.path.exists(kf) and open(kf).read() == key): ff('-ss', A0 + s.get('offset', 0), '-i', asset(s['file']), '-t', A1 - A0, '-an', '-vf', f'fps=60,crop={w}:{h}:{x}:{y}', '-c:v', 'libx264', '-preset', 'fast', '-crf', 12, '-g', 30, '-keyint_min', 30, '-sc_threshold', 0, '-pix_fmt', 'yuv420p', f'{TMP}/{n}.mp4'); open(kf, 'w').write(key)
LOOK = np.hstack([1.04 * (1.06 * np.eye(3) - .02), np.full((3, 1), 128 - 128 * 1.04)])                                         # contrast 1.04, colour 1.06
LEAK = {}
class Half:
    def __init__(s, name, h):
        s.name = name; s.c = SP[name]; s.h = h; s.v = cv2.VideoCapture(f'{TMP}/{name}.mp4'); s.p = -1; s.f = None; s.o = box(name)[:2]; s.z = [z for z in SP.get('zooms', []) if z['half'] == name]
    def crop(s, st):
        r = np.array(s.c['crop'], float)
        for z in s.z:
            k = np.clip(min((st - z['from']) / .25, (z['to'] + .25 - st) / .25), 0, 1); k = k * k * (3 - 2 * k); r = r + (np.array(z['crop'], float) - r) * k
        return r
    def get(s, st, t, seg=-1):
        for q in LEAK.get(s.name, []):                                            # the recording jumps to another scene right at a cut: hold the right picture
            if q['s0'] <= st < q['s1'] + .05: st = cuts.held(q, st)
        i = max(0, int((st - A0) * 60 + 1e-6))
        if i < s.p or i > s.p + 40: s.v.set(cv2.CAP_PROP_POS_FRAMES, i); s.p = i - 1
        while s.p < i:
            ok, f = s.v.read(); s.p += 1
            if ok: s.f = f
        x, y, w, h = s.crop(st); x -= s.o[0]; y -= s.o[1]; k = max(W / w, s.h / h); M = np.float32([[k, 0, W / 2 - (x + w / 2) * k], [0, k, s.h / 2 - (y + h / 2) * k]])
        o = cv2.warpAffine(s.f, M, (W, s.h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if seg in s.c.get('mirror', ()): o = np.ascontiguousarray(o[:, ::-1])       # flipped left-right in these segments (against duplicate detection), starts and ends on a cut
        if not NV: o = cv2.transform(o, LOOK); o = cv2.addWeighted(o, 1.6, cv2.GaussianBlur(o, (0, 0), 1.3), -.6, 0)   # contrast + colour, then sharpen
        elif s.c.get('light', 1) != 1: o = cv2.LUT(o, np.clip(255 * (np.arange(256) / 255) ** (1 / s.c['light']) + .5, 0, 255).astype(np.uint8))   # light > 1 lifts dark footage first
        if t < .5: o = swoosh(o, t)
        for f0 in CF:
            if 0 <= t - f0 < .3: g, l = CAMFLASH[int((t - f0) * 60 + 1e-6)]; o = np.clip(o.astype(np.float32) * g + l, 0, 255).astype(np.uint8)
        if NV: o = nightview(o, W, line=False)
        for e in EV:
            if e.get('popup') and e.get('half', 'bottom') == s.name and 0 <= t - e['t'] < 1: o = popup_frame(o, popup(e['popup'], s.h), t - e['t'])
            if e.get('flash'):
                c, d = FLASH[e['flash']]; a = flash_alpha(t - e['t'], d)
                if a: o = (o * (1 - a) + np.array(c[::-1], np.float32) * a).astype(np.uint8)
        return o
def frame(k, top, bot):
    t = k / FPS; te = t * SPEED; i = min(int(np.searchsorted(E, te + 1e-9, 'right')) - 1, len(SEG) - 1); st = SEG[i][0] + te - E[i]
    can = np.vstack([top.get(st, t, i), bot.get(st, t, i)]); paste(can, TITLE, 0, TY)
    for a, b, txt, col, cy in CAPS:
        if a <= t < b: w = word(txt, col, int((t - a) * FPS + 1e-6) * 1000 / FPS); paste(can, w, round(W / 2 - w.shape[1] / 2), round(cy - w.shape[0] / 2)); break
    for a, b, txt, col, y in LABS:
        if a <= t < b:
            w = word(txt, col, int((t - a) * FPS + 1e-6) * 1000 / FPS)
            if w.shape[1] > W - 20: w = cv2.resize(w, (W - 20, round(w.shape[0] * (W - 20) / w.shape[1])), interpolation=cv2.INTER_AREA)   # never wider than the screen
            paste(can, w, round(W / 2 - w.shape[1] / 2), round(y - w.shape[0] / 2))
    return can
def work(a, b, p):
    top, bot = Half('top', SPLIT), Half('bottom', H - SPLIT)
    q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', p], stdin=subprocess.PIPE)
    for k in range(a, b): q.stdin.write(frame(k, top, bot).tobytes())
    q.stdin.close(); q.wait()

# ---------------------------------------------------------------- sound
rms = lambda x, n=2400: 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(len(x) // n, -1) ** 2).mean(1)) + 1e-7)      # dB per 50 ms
def level(x): d = rms(x); return float(np.median(d[d > d.max() - 25]))
def points(x):                                                                  # first audible moment, first strong hit, loudest moment (s)
    e = np.abs(x[:len(x) // 240 * 240]).max(1).reshape(-1, 240).max(1); return [float(np.argmax(e >= k * e.max())) * .005 for k in (.06, .6, .9)]
def sound(o):
    A = SP.get('audio', 'top'); src = pcm(asset(SP[A]['file']), A0 + SP[A].get('offset', 0), A1 - A0); parts = []
    for (a, b), ve in zip(SEG, VEND):
        x = src[int((a - A0) * SR):int((b - A0) * SR)].copy(); n = len(x)
        if ve: k = int((ve - a) * SR); x[k:k + 1440] *= np.linspace(1, 0, len(x[k:k + 1440]))[:, None]; x[k + 1440:] = 0     # voice off, the picture stays for the break
        x[:576] *= np.linspace(0, 1, 576)[:, None]; x[-720:] *= np.linspace(1, 0, 720)[:, None]; parts.append(x)
    np.concatenate(parts).tofile(TMP + '/v.f32')
    v = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', TMP + '/v.f32', '-af', f'highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,asetrate={SR}*{SPEED},aresample={SR}', '-f', 'f32le', '-'], capture_output=True).stdout
    v = np.frombuffer(v, np.float32).reshape(-1, 2); V = level(v); N = int(LEN * SR); mix = np.zeros((N, 2), np.float32); mix[:min(N, len(v))] = v[:N]
    m = SP['music']; x = pcm(asset(m['file']), m.get('start', 0), LEN * SPEED, af=f'atempo={SPEED}', pre=('-stream_loop', '-1'))[:N].copy(); x *= 10 ** ((V + m.get('level', -11) - level(x)) / 20); x[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]; mix[:len(x)] += x
    def put(x, t, lv):                                                          # lv = loudest 50 ms of the sound compared with the normal voice
        x = x.copy(); x *= 10 ** ((V + lv - rms(x).max()) / 20); i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); x = x[:max(0, N - i)]; mix[i:i + len(x)] += x
    x = pcm(asset(SP['opening_sfx'])); put(x, .03 - points(x)[0], 2)                                                          # awkward or ding on the Swoosh IN
    if HF: x = pcm(asset('riser sfx.mp3')); end = (np.where(np.abs(x).max(1) > .05)[0][-1] + 1) / SR; L = min(FLASH0, 1.95 * end); x = pcm(asset('riser sfx.mp3'), t=end, af=f'atempo={end / L:.5f}')[:int(L * SR)]; put(x, FLASH0 - len(x) / SR, 0)   # stretched (at most to double length): its end = first frame of the camera flash
    x = pcm(asset('camera flash sfx.mp3'), .10, .30); [put(x, f0, 8) for f0 in CF]
    for e in EV:
        if not e.get('sfx'): continue
        x = pcm(asset(e['sfx'])); s, h, l = points(x); p = s if not e.get('flash') else l if l - s <= .06 else h if h - s <= .15 else s
        if e.get('length'): x = x[:int((e['length'] + s) * SR)].copy(); n = min(len(x), int(.2 * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
        put(x, e['t'] - p, e.get('level', -6))
    mix.tofile(TMP + '/m.f32'); ff('-f', 'f32le', '-ac', 2, '-ar', SR, '-i', TMP + '/m.f32', '-af', 'loudnorm=I=-14:TP=-2:LRA=11', '-ar', SR, o)

if __name__ == '__main__':
    if sys.argv[1] == 'render' and not 15 <= LEN <= 25 and not SP.get('len_ok'): sys.exit('STOP: %.1f s. Videos must be 15 to 25 s: keep only the most entertaining segments (or "len_ok": "why" when the campaign asks for another length)' % LEN)
    sys.path.insert(0, os.path.dirname(asset('cuts.py'))); import cuts; A = SP[SP.get('audio', 'top')]   # clean-cuts skill: cuts.py
    for n in ('top', 'bottom'):
        o = SP[n].get('offset', 0); LEAK[n] = [dict(s0=a + o, s1=b + o) for a, b in SEG]; cuts.hold(asset(SP[n]['file']), LEAK[n]); LEAK[n] = [{k: v - o for k, v in q.items()} for q in LEAK[n] if len(q) > 2]
    if sys.argv[1] in ('render', 'cuts'):
        bad = cuts.check(asset(A['file']), [dict(s0=a + A.get('offset', 0), s1=b + A.get('offset', 0), vend=v and v + A.get('offset', 0)) for (a, b), v in zip(SEG, VEND)], [[w[0] + A.get('offset', 0), w[1] + A.get('offset', 0), w[2]] for w in json.load(open(asset(SP['words'])))], SPEED, flashes=[1] * HF + SP.get('camera_flash', []), jumps=SP.get('jumps', []))
        if bad: sys.exit('STOP, bad cuts:\n' + '\n'.join(bad))
        if sys.argv[1] == 'cuts': sys.exit('cuts ok, %.1f s' % LEN)
    if min(A0 + SP[n].get('offset', 0) for n in ('top', 'bottom')) < 0: sys.exit('one source starts too late for this offset: choose a later moment')
    ps = [Process(target=prepare, args=(n,)) for n in ('top', 'bottom')]; [p.start() for p in ps]; [p.join() for p in ps]
    TITLE = title(); ys = np.where(TITLE[..., 3].any(1))[0]; TY = int(ys[0]); TITLE = TITLE[TY:ys[-1] + 1]; CAPS = captions(); LABS = labels(); print('length %.1f s, hook ends at %.2f s' % (LEN, HOOK_CUT))
    if sys.argv[1] == 'still':
        top, bot = Half('top', SPLIT), Half('bottom', H - SPLIT)
        for s in sys.argv[3].split(','): cv2.imwrite(f'{HERE}/still_{s}.jpg', frame(int(float(s) * FPS), top, bot))
        sys.exit()
    ps = [Process(target=work, args=(NF * j // 4, NF * (j + 1) // 4, f'{TMP}/p{j}.mp4')) for j in range(4)] + [Process(target=sound, args=(TMP + '/a.wav',))]
    [p.start() for p in ps]; [p.join() for p in ps]; open(TMP + '/l.txt', 'w').write(''.join(f"file 'p{j}.mp4'\n" for j in range(4)))
    ff('-f', 'concat', '-safe', 0, '-i', TMP + '/l.txt', '-i', TMP + '/a.wav', '-vf', 'hqdn3d=1:1:2:2', '-c:v', 'libx264', '-preset', 'medium', '-crf', 16, '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-r', FPS, '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', os.path.join(HERE, SP['out']))
    print('done', SP['out'])
```
