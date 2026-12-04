# deagzzzshorts 1:1 Clone — Task Prompt + Style Spec (v2)

Goal: VVER2 must look and sound **1:1** like @deagzzzshorts. Every effect below has a Remotion + ffmpeg recipe, so nothing in this prompt needs After Effects, Topaz or Premiere.

---

## PART 0 — THE TASK

1. **Tutorial.** Watch https://www.youtube.com/watch?v=rKJALimK9mo and pull out every step it gives. The tutorial uses AE / Topaz / Premiere. Rebuild each effect with the Remotion + ffmpeg recipe in Part 5. If a step has no recipe there, write one and add it to Part 5.

2. **Channel study.** Go to https://www.youtube.com/@deagzzzshorts, pick its 3 most popular recent Shorts and break each one down frame by frame. Cover:
   - hook
   - text style: font, size, colour, glow, outline, animation, placement
   - captions
   - cuts and pacing
   - zooms and shakes
   - transitions
   - colour grade
   - SFX: which sound, and the exact timestamp
   - music and its volume
   - overlays and memes
   - how the video ends and loops

   **Measure, don't guess.**
   - Colours: sample from full-res frames (median of caption pixels).
   - SFX: find by waveform cross-correlation against the SFX library (Part 6.4), then check what is on screen at each hit.
   - Loudness: use ffmpeg `ebur128`.
   - Cuts: use scene detection.

3. **Gap list.** Our VVER2 style (analysis/VVER2_STYLE.md, tools/xs/build_xsf.py, src/xs/XSF.tsx, src/xs/textStyle.tsx) is an incomplete copy. Write a gap list of everything his edits do that ours doesn't, or does differently (Part 3 is the starting list; add anything new you find). Then:
   - update the VVER2 style and code to close every gap;
   - record the changes in analysis/VVER2_STYLE.md.

4. **Test edit.** Brief: https://docs.google.com/document/d/1b8Y0IhlJqFQN5U90zD6e-x6HaMatyFvu2IA43X4FhqQ/edit?tab=t.0
   - Use only the footage linked in the brief.
   - Pick the funniest **action** moment (not storytelling).
   - Structure: text hook → hook → buildup → payoff.

**Rules** (analysis/VVER2_CLONE_PROMPT.md, adjusted where the old rule broke 1:1 — see Part 4):
- No cut-off words. Lip sync on every talking shot. No stray clips.
- Text stays inside the frame (60 px safe margin, measured at the pop-bounce peak).
- Effects in the first second and the outro are done the deagzzz way (Part 4).
- Music sits under the voice by the deagzzz amount (Part 4).
- QA before sending:
  - lag.py
  - strayframes.py
  - loudness check (ebur128)
  - transcribe the final render and diff it against the source words
  - every flash/tint peak lands within 1 frame of its SFX peak

Send the draft video and the gap list **before** doing any redo.

---

## PART 1 — STYLE SPEC (tutorial + verified on the shorts)

### 1. Canvas
- **3:4 portrait at 60 fps.** Short1 is 1440×1920. Short2 and Short3 are 1080×1440. The tutorial comp is 1080×1440.
- **Render VVER2 at 1440×1920 (3:4), 60 fps.** This is the 1:1 change: do NOT adapt to 9:16.
  - All px values below are for 1080 width. Multiply them by 1.333 for 1440 width.

### 2. Face tracking, stabilisation, edge fill
- **X-only stabilisation** on the subject's nose (tutorial 02:34–02:58). Remotion: track the face per frame (Part 5.3), then counter-translate the shot in X only.
- **Motion Tile + Mirror Edges** so shake and zoom never show black edges. Remotion: draw the clip 3×3 mirrored behind itself (CSS `scaleX(-1)` / `scaleY(-1)` copies), or pad in ffmpeg with `pad` + `hflip`/`vflip`.

### 3. Pacing, freeze, slow-mo
- **Cut rate:** 0.5–0.85 shots/s, average 1.2–1.9 s per shot.
- **Freeze on last frame** to hold a reaction before a callout or punchline. Remotion: `<Img>` of the last frame.
- **Outro slow-mo**, Time Stretch 500% (20% speed) with frame blending and motion blur.
  - ffmpeg: `setpts=5*PTS,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1`
  - Mute the clip audio during slow-mo.

### 4. Grade and quality (Topaz + AE stack → ffmpeg)
Topaz Proteus 2× (Revert Compression 80, Improve Detail 100, Reduce Noise 25, Anti-Alias/Deblur −100, Recover Original Detail 20) becomes:

```
scale=2*iw:2*ih:flags=lanczos,
hqdn3d=1.5:1.5:3:3,
unsharp=7:7:0.35,
cas=strength=0.45,
eq=contrast=1.15:saturation=1.38:gamma=0.96,
colorbalance=rs=0.04:bs=-0.05:rm=0.03:bm=-0.04,
rgbashift=rh=-3:bh=3
```

- The last step adds the slight RGB fringe seen on every short.
- The post-Topaz AE layers (Fast Blur 1–1.5, then S_Sharpen 0.5–1.0, then BCC Unsharp radius 10) are already covered by `unsharp=7:7` + `cas`.

### 5. Typography (most recognisable part)
- **Font:** LEMON MILK Bold, all caps. Punctuation allowed: `? ! " *` only.
- **Bold Italic** goes on:
  - \*ACTION\* captions
  - hype / money words
  - outlined emphasis words
  - all captions in Short1
- **Size:** 60 px at 1080 w (80 px at 1440 w), cap-height about 4.2% of width.
- **Leading:** 1.02–1.12×.
- **Tracking:** 0.08 em at start, and it keeps growing while the caption is on screen (Part 6.1).
- **Placement:**
  - Speech captions: centre of frame, Y = 45–55%. Move to 60–69% only to clear a face.
  - Max 2 lines, about 22 characters per line, 2–7 words.
- **Effect stack (bottom → top):**
  1. **Vertical gradient fill** (S_Gradient): light top → saturated colour bottom, about 40 px span. Example: white top → #F9E504 bottom.
  2. **Bevel Alpha:** a thin bright rim just inside the glyph edge. It does NOT make the glyph bigger.
  3. **Tight shadow:** #000 at 100%, 135°, distance 10, softness 8.
  4. **Ambient halo:** #000 at 85%, distance 0, softness 200. A soft dark cushion that follows the letter outline and fades out.
  5. **Deep Glow:** own-colour glow, tight and bright on the letters, only a little into the surroundings.
  - No hard dark stroke and no 3D block extrude.
- **Accent style — colour + white border:** red fill (#E8282E / #F54F54) + 4 px white stroke drawn over the fill + red glow. Also used with yellow/green fill.
- **Accent style — transparent + colour border:** fill off, 4–5 px stroke in its own colour, plus glow and shadow.
- **Hue shift:** Master Hue animates 0° → +165° over the layer's life on hype words, e.g. yellow → green → cyan.
- **Palette** (sampled from the shorts):

| Colour | Values |
|---|---|
| White | #FFFFFF |
| Yellow | #F9E504 / #FDF814 / #FCDF15 |
| Green | #1CFB14 / #25FB27 / #72FE08 (rim #E6FD14) |
| Red | #FF2E16 / #FB1502 (rim #F46F1B) |
| Cyan | #2CF2FF / #45EBF9 |
| Pink | #FF4DF0 / #FD19D3 |

  Use no colour outside this list.

### 6. Text animations
- **Speech words** fade in one by one, each over about 6 frames at 60 fps (0.08–0.12 s), with a tiny blur/scale settle.
- **Caption entrance:** scale 90% → 100% over 20 frames, Easy Ease.
- **Caption exit:**
  - Hard cut when the scene cuts.
  - When the scene continues and a new caption is about to come: opacity 100% → 0% over 17 frames, Easy Ease.
- **Fade Up Characters** (letter by letter, 0.4–0.6 s) on \*ACTION\* captions and punchlines.
- **Pop-bounce** on impact words: 40% → 150% → 90% → 100% at 0 / 83 / 183 / 250 ms, Easy Ease.
- **Impact shake** (S_Shake): amplitude 0.30 → 0 over about 1 s, 20 Hz, with motion blur. Remotion: sin-based translate/rotate plus a matching CSS blur.
- **Organic float** (BCC Camera Shake): translation 2, rotation 2, speed 70. A subtle drift on text and pre-comps.
- **Face-tracked text:** name tags and \*ACTION\* words / ??? ride the subject's head every frame (Part 5.3).

### 7. Transitions, flashes, camera
- **White flash:** a white solid placed 1 frame before the cut, opacity 100% → 0% over 14 frames with a steep exponential ease-out (`exp(-10t)`).
- **Colour flash** (red / green / yellow / pink full-frame wash):
  - Hit frame: peak opacity, full saturation and a heavy blur.
  - Then exponential decay over 0.40–0.50 s.
  - The peak frame must equal the SFX peak (MISTAKES doc).
- **B&W + blur entrance:** the shot starts desaturated and blurred, and returns to colour and sharpness over 0.55–0.60 s, cubic ease-out.
- **Pre-comp push-in:** scale 102% → 110% over about 1.5 s with a front-loaded exponential ease-out, motion blur, and a subtle camera shake.
- **VHS glitch bars** on time-skip cuts.

### 8. Overlays and callouts
- **Circular spotlight:** everything outside an ellipse around the subject drops to 50% brightness. The ellipse is face-tracked.
- **Curved red sticker arrow** (#EE1B24): 5–7 px white outline, glow and shadow, rotated to point at the subject.
- **Name tag:**
  - Glowing coloured name, yellow italic gradient (or red / cyan).
  - A matching glowing 3D ▼ under it.
  - Tracked above the head.
- **Outro:**
  - 5× slow-mo of the final reaction with warm highlight bloom and darkening.
  - A large Apple emoji (😭 💀 ❤️‍🩹 💸) with warm glow above the final \*ACTION\* caption (red/orange gradient).
  - Fade to black over about 0.4 s.

### 9. Audio, music, SFX, export
- **Music:** slowed phonk / funk or meme-suspense beds, synced so the beat drop hits the outro slow-mo start.
- **Loudness:**
  - Masters are hot: about −11.5 LUFS integrated, LRA 4–6.
  - Music-only parts are about 3–4 dB under the speech parts.
  - Measure with `ebur128` and match it.
- **SFX:** targeted, never filler.
  - Peaks sit about level with the voice peaks (the SFX file plays at roughly 0 dB into a hot mix).
  - Full map in Part 6.4.
- **Export:** H.264, 60 fps, 40 Mbps target, 2-pass (or CRF 14), AAC 192k.

---

## PART 2 — QUANTITATIVE TABLE (unchanged; measured on the 3 shorts)

| | Short 1 | Short 2 | Short 3 |
|---|---|---|---|
| Format | 1440×1920 / 60 / 56.78 s | 1080×1440 / 60 / 59.92 s | 1080×1440 / 60 / 59.00 s |
| Shots | 47 (1.21 s each) | 32 (1.87 s each) | 36 (1.64 s each) |
| Loudness | −11.8 LUFS | −11.6 LUFS (music only −14.3) | −11.3 LUFS |
| Caption Y | 45–55% | 46–54% | 45–54% (60–69% to dodge faces) |

---

## PART 3 — GAP LIST (VVER2 vs deagzzz) — fix plans made 1:1

1. **Gradient:** left→right per-letter pale gradient. **Fix:** 180° vertical (light top → saturated bottom).
2. **Shadow:** hard 3D block + dark stroke. **Fix:** tight shadow (135°, dist 10, soft 8, 100%) + ambient halo (soft 200, 85%) + tight own-colour glow.
3. **Shine bar:** sliding white shine band. **Fix:** remove it (not in any short).
4. **Accent words:** no white-stroke accent. **Fix:** add `outline` style (colour fill + 4 px white stroke over fill) and `hollow` style (transparent fill + colour stroke).
5. **Italic:** italic is forced off. **Fix:** per-line and per-word italic. Default italic on \*ACTION\*, hype and outlined words.
6. **Size and palette:** size 53 with pastel colours. **Fix:** size 60 at 1080 w (80 at 1440 w), tracking 0.08 em growing over life, Part 1.5 palette only.
7. **Reveal and exit:** words hard-pop and there's no exit. **Fix:**
   - per-word fade over 6 frames
   - caption scale 0.90 → 1.0 over 0.33 s
   - float
   - cut on scene cut, otherwise fade out over 0.28 s
8. **Missing animations:** no pop-bounce, shake or hue-shift. **Fix:** add `anim: 'pop' | 'shake' | 'hue' | 'fadeup'`.
9. **White flash:** it's a posterised frame. **Fix:** white solid, `exp(-10t)` over 0.23–0.35 s, with camera-flash SFX on its peak.
10. **Colour flash:** no blur, red tail 0.7 s. **Fix:** blur + full saturation on the hit frame, 0.45 s decay, peak synced to the vine-boom SFX.
11. **B&W entrance:** 0.29 s linear. **Fix:** 0.55 s cubic ease-out, plus exponential push-in 102% → 110% and camera float.
12. **Spotlight:** none. **Fix:** add `spotlight` fx (50% dim outside a tracked ellipse).
13. **Arrow:** only a thin circle. **Fix:** add `arrow` fx (curved red sticker arrow, white outline, glow, pop-in).
14. **Name tag:** small fixed white text. **Fix:** add `label` fx (coloured glowing name + glowing ▼, head-tracked).
15. **Freeze / slow-mo:** none. **Fix:** add `freeze` and `slowmo` helpers in build_xsf.py (ffmpeg minterpolate).
16. **Grade:** light eq + cas. **Fix:** the Part 1.4 chain as the DEAGZZZ_GRADE default.
17. **Canvas:** 1080×1920 (9:16). **Fix:** 1440×1920 (3:4), 60 fps.
18. **Caption position:** title on top, captions in the lower third. **Fix:** captions in the centre (45–55%). No separate title bar; the hook is a centred typed title or a tracked name tag.
19. **Outro:** no end card, no slow-mo. **Fix:** 5× slow-mo + bloom + emoji + \*ACTION\* caption + 0.4 s fade to black.
20. **SFX:** auto-SFX off, few sounds. **Fix:** the Part 6.4 map, peaks synced to visual peaks.
21. **Loudness:** −14 LUFS, music −10…−15 dB under voice. **Fix:** −11.5 LUFS, music-only about 3.5 dB under speech.
22. **Action words / ???:** fixed position. **Fix:** head-tracked, sitting just above the head and following head + zoom (Part 5.3). Shown only while that person is on screen.

---

## PART 4 — OLD STANDING PREFERENCES vs 1:1 (what changed)

The old VVER2 preferences broke 1:1 in 5 places. They are now set to what deagzzz does:

| Old rule | 1:1 rule (new) |
|---|---|
| No effect in the first second | Hook effects allowed from frame 0: typed title, tracked name tag, colour flash at ~1.0–1.5 s. |
| Title on top, captions bottom | Captions centred at 45–55%. |
| No end card (loop) | Slow-mo + emoji + caption + fade to black. |
| −14 LUFS, music −10…−15 dB | −11.5 LUFS, music-only ~3.5 dB under speech. |
| 1080×1920 | 1440×1920, 3:4. |

Kept (they don't conflict with 1:1):
- no cut-off speech
- lip sync and word snapping
- no stray clips
- text inside the frame
- CRF 14 intermediates

---

## PART 5 — REMOTION / FFMPEG RECIPES (so every step is doable)

1. **Text** is an SVG `<text>` per word:
   - The fill is a `linearGradient` (vertical).
   - **Bevel rim:** a second `<text>` with `stroke` = light colour at 2× width, `clipPath` = the glyph, blurred 1 px. This keeps the rim inside, so the glyph doesn't grow.
   - **White-border accent:** CSS `-webkit-text-stroke: 4px #fff` drawn over the fill.
   - **Hollow:** `color: transparent` + stroke in its own colour.
   - **Shadow + halo + glow** as CSS filters on the word wrapper, in this order:
     - glow: `drop-shadow(0 0 1.5px light) drop-shadow(0 0 4px colour@45%)`
     - tight shadow: `drop-shadow(8px 10px 5px #000F)`
     - ambient halo: `drop-shadow(0 0 13px #0008)`
     - (px values at 80 px font size)
   - **Tracking:** `letterSpacing = 0.125 + 0.06·easeOutCubic(min(1, t/1.1 s))` em, applied to the whole caption so it widens from its centre.
2. **Pop / shake / hue / fade-up:** interpolate scale keyframes, sin translate + `blur()`, `filter: hue-rotate()`, and per-character opacity.
3. **Face / head tracking:**
   - Sample the source at 30 fps.
   - Detect the head top: the top of the person mask (rembg isnet) or the dark-cap blob. Reject outliers (hand over head), interpolate, and smooth with a 9-tap moving average.
   - Save keyframes `[t, x, y]` in source px.
   - Per output frame, map through the shot's crop/zoom transform (`out = offset + src·scale`).
   - Use this for tags, ???, \*ACTION\* words, spotlight and stabilisation.
4. **Flashes:**
   - Colour flash = an `AbsoluteFill` colour layer in `mix-blend-mode: color` + `multiply` + `screen`, with a matching `blur()` on the footage.
   - White flash = a white solid.
   - Peak frame = the SFX peak: start the SFX at `peakTime − sfxPeakOffset`, where the offset is measured from the file envelope.
5. **B&W entrance:** `grayscale()` + `blur()` + `brightness()` interpolated over 33–36 frames.
6. **Slow-mo / freeze:** ffmpeg minterpolate clip, or `<Img>` freeze frame.
7. **Spotlight:** a radial-gradient mask layer at 50% black outside a tracked ellipse.
8. **Arrow / ▼:** inline SVG paths with a white stroke, glow and a drop shadow.

---

## PART 6 — VERIFIED MEASUREMENTS (from our own frame/audio study of the refs)

### 6.1 Tracking
The caption's width keeps growing about 5% over about 1 s, fast first and then slower (ease-out), centred. This runs for the caption's whole life, not just the fade-in.

### 6.2 Word fade
About 6 frames at 60 fps. Words appear in their final position (the line is laid out for the full caption).

### 6.3 Glow / shadow
- The glow is mostly ON the letters: green letters get a yellow-green edge (#E6FD14), red letters an orange edge.
- The aura into the background is small.
- The shadow is dark and offset down-right, plus a softer dark halo following the outline.

### 6.4 SFX map
Found by waveform cross-correlation of the whop EDITING RESOURCES SFX against all reference audio, then checked on screen.

| SFX | Used with | Examples |
|---|---|---|
| vine boom / "shock sfx" | full-frame red/green colour wash | LN0j 22.86 s, nI2C 40.83 s, P 14.88 s |
| camera flash | white-out flash and photo pop-up | P 7.04 s, rgeu 14.96 s / 35.71 s |
| rizz sfx | red ???, clown emoji, sus moment | LN0j 1.94 s, R8qk 12.14 s, rgeu 6.39 s |
| swoosh | scene change, lead-in before a hit, into the outro | P 2.40 s / 20.02 s, LN0j 32.35 s |
| meme bonk | \*NOTE\* text pops in | rgeu 26.31 s |
| fahhh (+808 boom) | bad pick / fail | LN0j 43.35 s / 43.82 s |
| mogged | black transition | AyMk 23.92 s |

Levels: the SFX file gain in the mix is about −2 … +4 dB, and its peak is roughly equal to the voice peaks.

### 6.5 Action words
Action words (\*THINKING\*, ???, \*BARK\*) sit just above the head and follow it every frame. They hide when the shot cuts to another person.
