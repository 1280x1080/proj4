# POP-DARTS EDIT PROMPT (ClipHouse × Popdarts) — full rules

Updated 2026-12-06. This file has every Pop-Darts rule in one place. The newest rules win when two rules disagree.

---

## 0. Latest client change (2026-12-07): batch variety

- **No duplicate clips in a batch.** Each video gets its own source windows. No source second may show up in two videos of the same batch.
- **No duplicate background music in a batch.** Each video gets a different song.
- Plan the batch first: list the scene cuts of every source, split them between the videos, then pick one song per video.
- If a source is blocked by the Drive quota, stop on it and split what you have. Never reuse a window to fill time.

## 1. Campaign (current = CHRISTMAS)

- **On-screen text (REQUIRED, the whole video):** `GET POPDARTS FOR CHRISTMAS`.
  - No discounts, no prices, no retailer claims on screen or in the caption. The Black Friday "50% off" line is OLD and must never be used again.
- **Caption / description:**
  - Mention **@popdartsgame**.
  - Include `#PopDartsChristmas #ClipHouse`.
  - Tie the gameplay to Christmas, for example "Add Popdarts to your Christmas list".
- **Title (when sending):**
  - Natural sentence case: only the first word, names and important words are capitalised.
  - One word may be in ALL CAPS for emphasis.
  - Ends with 💀.
  - Send it in its own code block.
- **Description (when sending):**
  - Two paragraphs of 2–3 sentences each that explain the video.
  - Then the `GET POPDARTS FOR CHRISTMAS` line and the tags.
  - Send it in its own code block.
- **Rule docs:**
  - Christmas SOP doc `1itd2CYV5_zWdVJnrPTzQe_AExFEWQBl-aYG7LAwS6h0`.
  - Old instructions folder `1_ZRXFYyaDWN_shR76-IO3yGIw9YrAdHj` (rulebook `1uHYradxBfmFHs0XS4i0uUsoeIgTvshDFNopdz9m461U`).

## 2. Hard rules (never break)

- **NO music.** Keep the original commentary and crowd audio only.
- **NEVER cut a word.**
  - Check word END times before every cut. Word times for all sources are in `scratchpad/data/pd_words.json`, made with faster-whisper small.en.
  - Example: "$10,000" ends at 211.04 s in `wcw26_5min`.
  - Never end a segment within about 1 s of a word start without checking where that word ends.
- **Never fake anything.** No invented results, quotes, scores or captions. "OH!" is only allowed where that is really what is said.
  - If a result is not clear on camera, do not claim it.
- **Never cover the throw, the players, the target or the score bug** with text.
- **Approved footage ONLY:**
  - 2025 National Championship folder `1ewUEw0yiJmcDpF_Kx3_gLc6fbUGm5fXd`.
  - 2026 West Coast Wildcard folder `1ec6zkObPtujyl8IVxEK4gbvstw0Am2o6`.
- **Spelling:** "Popdarts" on screen. The campaign line is "GET POPDARTS FOR CHRISTMAS".
- **Never deliver fewer videos than asked.**
- **Report render times** when sending.

## 3. Copy the famous Pop-Darts shorts (references, 2026-12-06)

The user's 5 most famous Pop-Darts videos are the style to COPY. Do not change how they cut, where they focus, or how they word their on-screen hooks and other texts.

Drive ids:
- r1 `1hJaQcBsChMT4mldv2NEzhgxeG5cwoBP4`
- r2 `1UTyGWQ8chEI3BmkDgsUfdkAz_V0fPvC9`
- r3 `1s3XhKmPOECpIaB1aejEgpUNBIRAu4-fD`
- r4 `1uMqGf5P13oqHkbssmbF7PKR5hZQFp8j7`
- r5 `1gausX7uNO8HLq6RPPITHRRsd95HOJBGW`

All five use the same West Coast Wild Card Vegas footage that we have.

### What all 5 do

- **Full 9:16 frame.** The wide table shot is cropped tall: players at the top, the table and target under them, the dark arena above. There are no white borders and no box.
- **The FULL throw is shown every time:**
  - wind-up → release → the whole flight → the landing → the bounce or settle.
  - One continuous shot. Never cut before the dart has landed and settled.
- **Live commentary and crowd audio**, no music.
- **One short hook at the top**, on screen for the whole video (or the intro), with 1–2 coloured words.
- **Small labels** at the spot they talk about ("GOOD ONE", "missed", "almost", "MISSED" with a red ✕).
- **Red markers** on the player or the darts: a down-arrow, a hand-drawn circle, or a curved arrow.

### Reference formats (copy the wording pattern; swap in only the true facts)

| Ref | Hook (exact pattern) | Structure |
|---|---|---|
| r1 | **THREE SHOTS. ONE WINNER!** (white) + **WHO HAD THE BEST SHOT?!** (green, smaller) | Intro composite of 3 throwers with labels **3RD / 2ND / 1ST** (red/orange with a white border, italic), about 1.5 s. Motion-blur whip. Black card "3RD" (yellow), then that throw in full. Card "2ND" (white outline), then that throw. Card "1ST" (yellow), then that throw. Ends on a reaction close-up with a hand-drawn RED circle. CTA at the bottom. |
| r2 | **THIS ONE SHOT ALMOST / STOLE THE TROPHY! 😱🏆** (white; SHOT yellow, STOLE red, TROPHY green) | CTA at the TOP, hook under it. One long continuous wide game. Tiny labels ("missed" in small green, "almost"). Ends with a close-up ZOOM on the darts and a hand-drawn red circle. |
| r3 | **WHAT A SHOT! / THAT WAS INSANE!** (italic; SHOT yellow, INSANE red with a white border) | The hook stays on screen the whole video. Opens on the celebration with a RED curved arrow on the player, then the continuous wide game, then the celebration. GREEN CTA text at the bottom. |
| r4 | **INTENSE FINAL ROUND 💀** (small, white, top-left) | Continuous wide game. "GOOD ONE" label at the dart. **COMEBACK SHOT / INCOMING** + a red down-arrow over the player who is behind. Red ✕ + **MISSED**. CTA in a WHITE BOX with black bold text at the bottom. |
| r5 | **WHO WINS THE THROW-OFF?!** (WINS yellow, THROW-OFF red) | **ROOKIE Vs CHAMPION** intro with red down-arrows on both players. **ROOKIE'S TURN! 🔥** with a red circle on that player, then the throw. **CHAMPION'S TURN!**, then the throw. Split-screen reactions, then the celebration. |

The refs ran the old Black Friday line; replace it with `GET POPDARTS FOR CHRISTMAS`. Keep the CTA's position and style from the ref you copy.

### Text style

- **Fonts: ONLY CapCut Montserrat and Lemon Milk Bold** (plus Lemon Milk Bold Italic). Files are in whop ai v2 and in `me-editing/public/fonts/`:
  - `Capcut Montserrat.ttf`
  - `LEMONMILK-Bold.otf`
  - `LEMONMILK-BoldItalic.otf`
- **Colours:**
  - Mostly white words.
  - Coloured key words: yellow `#ffd400`, red `#ff2a2a`, green `#3dff4f`, orange `#ff7a00`, blue `#2f8bff`.
- **WHITE-BORDERED text:** a coloured word with a thick white stroke, drawn behind the fill (`paint-order: stroke fill`), as on "INSANE", "STOLE" and "3RD".
- **Italic** (Lemon Milk Bold Italic) for hooks and rank labels, as in the refs.
- Dark drop shadow under all text so it reads on the bright table.

## 4. Throw sound + flash timing (2026-12-06, MUST BE IN SYNC)

Every throw gets this sequence:

```
RELEASE ─────────────── flight ───────────────▶ LANDING
  pew / laser sfx                              flash (green or red) + sfx
  └──────────── riser (starts at release) ────┘  ← the riser ENDS exactly here
```

1. **Pew or laser SFX at the moment the dart leaves the hand (release).**
   - Use `hd-pew.mp3`, Drive id `1efPfnOBJbITMJdzUgfLPYK2y-DrSzLxc`.
   - Or use `laser-shooting.mp3`, Drive id `1ePvJ9LWvSf57CeSpIinLzRhNh8VbjYGH`.
   - Both are in whop ai v2 › EDITING RESOURCES V2 › SFX. The pew's peak is at 0.02 s, so it starts on the release frame.
2. **Riser from the release to the landing: riser → hit/miss.** The riser must END right when the dart touches down, never before and never after.
   - File: `riser sfx.mp3`, id `1xhgtGkNw8HCztrlSoWPZhgnqT-I-GxOx`.
   - Its sound runs from 0.19 s to **1.78 s** (silent after 1.78 s).
   - Play the riser part that ends at 1.78 s: `startFrom = 1.78 − (landing − release)`. Start it on the release frame and stop it on the landing frame.
   - Volume builds 0.35 → 0.95 toward the landing.
3. **On the landing frame: the flash + the result SFX.**
   - **Landing** = the FIRST frame the dart touches anything (the target, the table or floor, another dart). That is "OVERALL LANDS", not when it stops bouncing.
   - **HIT / make** (on the target, T-knobber, wiggle nobber, scores): GREEN flash + `correct sfx.mp3` (id `1RAeZopoXOdkRSmNy9R59bQkhzX5pbQyH`) + `ding sfx.mp3` (id `1A3dKO-JyoXTUXFyc0GGeqZWYl3NRkuKb`).
   - **MISS** (hits the table or floor, not the target): RED flash + `windows-error-sound_9PcNR0C.mp3` (id `1ybnsb-fRtJUXmj-4O6a1jVSx4UcThBXo`).
   - Skip each file's silent lead-in so the sound lands on the frame:
     - correct: 0.073 s
     - ding: 0.135 s
     - windows error: 0.083 s
4. **Flash look:**
   - Lively, BRIGHT glow at FULL strength on the landing frame, then fading over about 0.5 s.
   - The colour is **brightest in the corners and edges, and the CENTRE still has colour** (radial gradient: centre about 30% → middle about 42% → edges 80–100%).
   - Add an inner edge glow and a screen-blended layer so it lights the picture up.
   - Green `rgb(40,255,70)`, red `rgb(255,30,30)`.
5. **How to find release and landing (do it for EVERY throw, never guess):**
   - Make 30 fps contact sheets (`ffmpeg … fps=30,crop=<player or table>,tile`), one for the thrower's arm and one for the table around the target.
   - Release = the frame the dart leaves the hand (arm at the top of the throw).
   - Landing = the first contact frame.
   - Darts fly about 0.9–1.0 s in this arena (thrown high).
   - Write both times into the project (`rel`, `land`).

### Measured throws (`wcw26_5min.mp4`, source seconds)

| Throw | Release (pew) | Landing (flash) | Result |
|---|---|---|---|
| Wiggle nobber, dart 1 (blue team) | 118.40 | 119.35 | miss (table) → red |
| Wiggle nobber, dart 2 (lands on top and wiggles) | ≈119.25 | 120.20 | hit → green |
| Championship, Mr. T (red) | 235.88 | 236.80 | lands upright next to the target → red |
| Championship, Slaymaker (blue) | 238.35 | 239.37 | hits the target → green |
| Championship, final throw (Slaymaker) | ≈249.62 | 250.60 | hit → green (close-up replay 252.3–254.7) |
| Cat Head Dad T-knobber | ≈44.1 | ≈45.0 | hit → green |
| Fan $10K #1 (lady) | ≈158.0 | ≈158.95 | miss → red |
| Fan $10K #2 (tank-top) | ≈214.0 | ≈214.95 | lands upright next to the target; not a T-knobber → red ("almost") |

Times marked ≈ still need a frame-by-frame check before use.

## 5. Footage notes (`me-editing/public/popdarts/`)

- **`wcw26_5min.mp4`** (2026 West Coast Wild Card, ESPN-style commentary, 1920x1080 at 59.94 fps). Best 9:16 crop of the wide table shot: centre x 960, y 560–626, crop height 853.
- **Cut AROUND the APL logo stingers and wipes:** about 43–44, 59, 66, 117, 124, 128, 139, 157, 207, 212, 220, 223, 234, 248, 257 s.
- **Key moments (seconds):**

  | Time (s) | Moment |
  |---|---|
  | 44–48.6 | Cat Head Dad T-knobber ("Oh, you got to be kidding me") |
  | 48.8–57.5 | Celebration (track the orange jersey) |
  | 117.9–123 | Wiggle nobber |
  | 129.3–133 | Interview: "the wiggle nobber that occurred… really rare play" |
  | 137.8–139.0 | "But I was definitely going for it" |
  | 154.3–161.5 | Fan $10K #1 |
  | 162–164 | Lady reaction |
  | 212.95–216.55 | Fan $10K #2 |
  | 216.6–219.5 | Tank-top reaction ("It's a good one") |
  | 235.0–240 | Championship: Mr. T, then Slaymaker |
  | 240–243.3 | Split-screen reactions |
  | 243.6–247.6 | Slaymaker celebration |
  | 249.0–251.9 | Final throw |
  | 252.3–254.7 | Close table replay |
  | 255–256.6 | Hug with Mr. T |
  | 258+ | Trophy |

- **`wcw26_reel1/2.mp4`:** vertical, with burned-in text. Crop cy≈1110 to drop the top text.
- **`e25_*.mp4`:** 2025 Nationals windows. "Mr. T" in the 2025 broadcast = Colton's dad Tyler (label it).
- **Not good enough (skip):** cluttered split-screen semis, the "snowy/stolen" top-down shot (jargon), the gun-show flex (no throw), fast-cut music reels.

## 6. How to build (pipeline)

- **Remotion comp:**
  - Code: `me-editing/src/pdref/PdRef.tsx` (`PdRef`, configs in `PDREFS`), registered in `src/Root.tsx`. 30 fps, 1080x1920.
  - Each config lists: `segs` (source ranges + crop keys `[t, cx, cy, H]`, cards, intro tri-composite, freeze), `throws` (`rel`, `land`, `ok`), `marks` (label / down-arrow / circle / curved arrow / ✕ MISSED), `hooks` (words with colour, white border, font), `cta`.
- **Assets:** sfx in `public/pdref/` (`hdpew`, `laser`, `riser`, `correct`, `ding`, `winerror`) and the user's curved arrow `arrow_v2_red.png`.
- **Render:**
  - `bin/render_list.sh Comp:popdarts/Name`.
  - Use `CONC=4` (only 4 CPU cores).
  - Use `MB=22` to keep files about 22 MB; the disk is nearly full.
  - Loudnorm I=-14.
- **Check:** make a contact sheet (fps 2) and look at every cut, label position and flash frame before sending.

## 7. History (old rules, kept for context)

- **Black Friday (Nov 2026, ENDED):** "POPDARTS IS UP TO 50% OFF FOR BLACK FRIDAY". Never use it again.
- **Older BYB-style Pop-Darts edits:** 3:4 box with white moving borders, one-word captions, camera-flash hook transition. These are replaced by the reference style above. Rules that still hold from then: full throws, hook first, no fake quotes, no music, never cut words.
