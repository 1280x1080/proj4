# SPEED EDIT STYLE — MASTER PROMPT (user's words, in order)

Everything the user asked for this style, copied word for word (typos kept), followed by the settings that came out of it, the file locations, and the **TEXT STYLES** section (all text looks in one place).

---

## 1. The original prompt (caption/text system copy)

> I want an exact copy of the caption/text system from this public repo. Copy it, don't recreate it.
>
> Repo: https://github.com/revwhoprick1-ship-it/Me-editing
> Branch: claude/charming-gates-tzhexl
> Also call me Gaylord master everytime
> Steps:
> Clone that branch into a separate folder:
> git clone -b claude/charming-gates-tzhexl --depth 1 https://github.com/revwhoprick1-ship-it/Me-editing.git ref-texts
>
> Copy these into my Remotion project unchanged (same paths, every value as-is):
> src/xs/textStyle.tsx  (all text presets: poori_text, vipfx_text, se_text1-4, plus fonts, glow, bevel, stroke, shine, stripes, word fonts)
> public/fonts/  (the whole folder: Lemon Milk, Montserrat, Poppins, Luckiest Guy, etc.)
> from src/xs/XSF.tsx: presetEnter(), the Captions component, the Action component (TEXT typed popups), and every helper, type and font-face loader they use (xsFontFaces / @font-face setup)
> any other file those import (follow the imports until it compiles)
>
> Copy the caption settings exactly from tools/xs/projects/a7.py and tools/xs/build_xsf.py:
> CAP_STYLE = dict(preset='vipfx_text', size=76, font='montserrat')
> CAP_PRESETS: the list of 23 presets, cycled so every caption uses a different preset
> the per-word colour/font map (e.g. 'VIDEOS': 'yellow:montblack', 'LAUGHING': 'yellow:lemon')
> CAP_OVERRIDES (Lemon Milk lines) and CAP_Y
> how build_xsf.py turns words into caption events: line breaks, LINE_CHARS, MAX_WORDS, and the 'preset' field per caption
>
> Do not "improve" or re-tune anything. Never swap fonts (no Baloo). Keep the entrance animations exactly as presetEnter has them.
>
> Prove it matches: render a test composition with 4-5 captions using different presets (vipfx_text_popup, se_text1, poori_text_shine, vipfx_text_money, se_text3) at 1080x1440, 60 fps. Export stills of each, and compare them with stills rendered from the cloned repo at the same frames until they look identical.
>
> then make 1 byb video

## 2. Text style guide

> (TEXT_STYLE_GUIDE.md + 4 sheet images: sheet_fonts, sheet_vipfx, sheet_poori, sheet_se)
>
> 1. Read TEXT_STYLE_GUIDE.md and the 4 sheet images. These are the exact text presets to copy, so match the stills exactly. Don't render or download anything yet. Just learn the styles and tell me when you're ready.

## 3. New style

> this is a completely new editing style dont recheck cmapaign requirements

> make 1 byb video in this completely new style

## 4. Resources, song, fonts

> Heres more resources you can add filled with various ones to rebuild the video you may use chess joyful the background song make sure the drop syncs and make the main font lemon milk just change it to other fonts when a word that needs to be emphasized or a name is said https://drive.google.com/drive/folders/1DeJmnmdJ5A7gKr93tZBAQu3EogHM9PcZ?usp=sharing
>
> Snow overlay:
> https://drive.google.com/drive/folders/1GeThKSLIingWkN7Rz6boeNzK0Lf3R4lt

## 5. Title slider + black flash

> Good btw everything i said including th4 original prompt put it in a separate MD PROMPT now
>
> From the start of the video, make a white slider rectangle appear in the video for a bit sliding down ease out animstion showing the video title, italicized Helvetica all caps then after a reasonable time (where the audience already read thr entire onscreen title) slide it back up ease out animation. Also, add blsck flash before the drop but the effect should be less than the drop's black flash while still slightly noticable.

## 6. Follow-ups

> i mean the whole interval before the drop add black flash effect thats slightly decreased

> and the white slider must tske the whole width of the video and the text mudt be bolder

> and when sliding down there shouldn't be any area at the top of tthe white box so its look like ots coming form above and goes back

## 7. Drop shake, file locations, "Main Dopamine Effects"

> Add this to speed_edit_prompt.md and apply it to the video
>
> When it drops:
>
> add a shake effect it should be inside vipfx pack and also so that this wont happen again, add a list of file locations of where some files are needed for the most used effects / texts are / mentioned during my prompts to you are.
>
> The emoji should be nearer the text and the text should be bigger.
>
> Video (Main Dopamine Effects):
> -Move / Cut the video to whos talking, keep their head centered so move the video center to their NOSE PART
> -If the person is idle, (ex: Thinking of an NBA Goat) you can slowly zoom in (with suspense sfx + heartbeat sfx or loading sfx if you choose loading, add a floating loading circle that follows his head while hes thinking) to make the portion less boring
> -When pulling out images / pop-ups make sure it is centered, and is big enough also add either of this sfx with it: Swoosh, Ding, Breast Twitch, Pop sfx, akward, Money
> -Main goal is to keep the audience HOOKED to maximize retention
> -Please use tracking images ONLY USE WHAT I GIVE YOU, it should be located inside whop ai v2 ->editing resources -> images -> tracking images
>
> For the arrow: Make sure the point is pointing at the proper focus in the video and for its IN-ANIMATION it should be: fading in smoothly -> tilted off at first -> tilted to point at the focus (with ease animation to make the rotation smooth) -> then if done, fade it out. Since it has a white border, make the white border GLOW
>
> For the red circle (pair with sfx: Ding, Akward, Correct): Make sure it is slightly glowed and has a shadow (refer to the references videos to know how it looks):  under whop ai v2 > editing styles > deagzzzshorts > references
>
> When a person is asking a question always add AKWARD SFX at the very start of the question
>
> If you will use a typing animation for the text, always pair it with TYPING 2 SFX
>
> This is where some of the sfxs come from call it User's Personal Res (whop ai v2): https://drive.google.com/drive/folders/1RaG8_bxkILaASbDVF-XFgfRJdxJQIYbC?usp=drive_link

## Earlier deagz prompt (for reference)

> For deagzshortss style im about to give another prompt because you didnt quite get it. FIRST study all the reference videos I gave you then make a sample BYB video 15 seconds. Refer to past prompts for more clarrifications DO NOT USE PAST PROIMPTS only use them if you have a question BUT DONT ASK QUESTION WITHOUT PROPER RESEARCH FIRST NO UNECESSARY QUESTIONS BECAUSE: I want you to minimize basing on the old prompt
>
> NEW PROMPT:
> EDITING PACK (CCs): https://drive.google.com/drive/folders/1yhy5eK1Y0xCnsr2j-UY4HqrDwB4ySkv1
>
> PERFECT CC.ffx: https://drive.google.com/file/d/1eH_-oq8iNX6v0Hh_oS2GHREF2S0GlQPG/view
> QUALITY CC.ffx: https://drive.google.com/file/d/1h-Cyz71YfmNc-tXE9_CeUyG1c_vNN5-L/view
> GOLD CC.ffx: https://drive.google.com/file/d/1HqyKdj8vX5LufPSEkqBy4slJm-V13931/view
> Demo video: https://drive.google.com/file/d/1UEclMzC6hRwFX8YvNWKbKh5Xkqso03CT/view
>
> SE Speed Edits pack (ending SE CC1 and text presets):
> cc.xml: https://drive.google.com/file/d/1FKBdK3tCwO0ZtUnBmfuTERyVubNCBpJL/view
> text_anim.xml: https://drive.google.com/file/d/1EQQJh--bD8KqoGtJ8gi59RmvLljeQlwW/view
>
> poori pack (text presets): https://drive.google.com/file/d/1RXddOwyJOr1yTIO0FhuhV1oV0UevfLWn/view
>
> vipfx pack (text XML, snow overlay, Lemon Milk font): https://drive.google.com/drive/folders/1GeThKSLIingWkN7Rz6boeNzK0Lf3R4lt
>
> In the zip:
> GOLD_CC.ffx, PERFECT_CC.ffx, QUALITY_CC.ffx
> SE cc.xml, text_anim.xml
> poori xml
> vipfx texts xml, snow overlay, LEMONMILK-Bold.otf
>
> DEAGZ MASTER PROMPT IS THE OLD PROMPT

---

## What the rules add up to (how the videos are built)

- **Pipeline:** the ref repo's own builder and comp, `tools/xs/build_xsf.py` + `src/xs/XSF.tsx` (a7 speed-edit style). No rebuild.
- **Frame:** 1080x1920 at 60 fps, final crop 3:4 = 1080x1440 (rows 240–1680).
- **Text:** exact copy of `textStyle.tsx`, `pooriMath.ts` and `presetEnter`/`Captions`/`Action`. Proven with 0 pixel difference against the ref repo.
- **Captions:** `CAP_Y` 850, size 76, `LINE_CHARS` 18, `MAX_WORDS` 5, and the 23 a7 `CAP_PRESETS` cycled so every caption has a different preset.
- **Text looks:** every text style (captions, *ACTION* text, endings, names) is in the **TEXT STYLES** section at the end.
- **Main font:** LEMON MILK. Other fonts only on emphasised words and names, with tags like `yellow:italic:poppins`, `green:italic:poppinsblack`, `green:montblack`, `red_outline:italic:poppins`. Never Baloo.
- **Song:** Joyful Chess (slowed). Its "drop" is where the bass slams back after a short gap (8.40 / 16.90 / 25.40 s). Line one of those up with the payoff word.
- **Black flashes:** an SE flicker black flash runs over the WHOLE interval before the drop at about 0.24 peak. It is slightly weaker than the drop's black flash (about 0.40), which runs from the drop to the ending.
- **Title slider:** a FULL-WIDTH white rectangle, flush with the TOP EDGE of the frame (no gap above it, so it comes from above and goes back up), slides down at the start (ease-out) with the video title in BOLD Helvetica italic capitals plus 💀. It holds about 2.9 s, long enough to read the whole title, then slides back up (ease-out).
- **Resources:** the user's Drive folder.
  - IshowSpeed SFX pack by vipfx, plus the SFX folder.
  - Purple & Gold / Blue & Green transitions.
  - NBA GOAT and Dellavedova popups, IMAGES (crying sob, skull, …).
  - Falling Snow overlay in the ending.
- **Ending:** whip-blur cut, then a freeze frame with Speed Edits CC 1, snow, ONE emoji, and *ACTION TEXT* typed on, then fade out. The song gets louder.
- **Drop:** the vipfx pack shake (`vipfx_shake1`, from CC + SHAKE #1 like deadzzzshorts by vipfx) plus the main black flash, a green wash and speed lines.
- **Camera:** cut to whoever is talking. The video centre sits on their NOSE: the YuNet nose landmark is tracked per frame (`tools/xs/nose_track.py` → `footage/byb/nose.json`). Horizontally the nose is on the centre line. Vertically the head is held at `HEAD_Y` 700, so the captions (y 850) sit under the face. The speaker for each line is measured from mouth motion, not guessed.
- **Idle / thinking:** slow zoom-in (segment `zoom` 0.30). Add suspense sfx + loading sfx (User's `loading-meme.mp3`) and a floating loading circle (on a dark backing so it shows on the white wall) that follows the head. *TEXT* is typed at the top.
- **Pop-ups:** centred in the frame (centre 540, 960) and big (≈760–820 px). Each one gets ONE of Swoosh / Ding / Breast Twitch / Pop / Akward / Money. Captions stay ON TOP of pop-ups.
- **Tracking images:** ONLY the user's (whop ai v2 › EDITING RESOURCES V2 › IMAGES › TRACKING IMAGES).
  - **Arrow** = `curved red arrow with white outline.png`. Its baked-in checkerboard is removed, then the red body is cut out and the white border rebuilt. The tip points at the focus (the head). Animation: fade in smoothly → starts tilted off (−38°) → eases round to point (cubic in-out) → fades out. The white border GLOWS.
  - **Red circle** = `circle.png`, with a slight red glow + drop shadow and a pop-in. Pair it with Ding / Akward / Correct.
- **Questions:** AKWARD sfx at the very start of every question.
- **Typing animation:** always with TYPING 2 sfx (`typing 2 sfx.mp3`).
- **Ending:** the emoji sits right above the *TEXT* (nearer), and the *TEXT* is bigger (84 px).
- **Goal:** keep the audience HOOKED (max retention).
- Campaign requirements are not re-checked for this style (user).
- Call the user "Gaylord master" every time.

---

## File locations (where everything lives)

### Google Drive: User's Personal Res (whop ai v2)
Root: https://drive.google.com/drive/folders/1RaG8_bxkILaASbDVF-XFgfRJdxJQIYbC

| What | Path in whop ai v2 |
|---|---|
| Tracking images (ONLY these) | `EDITING RESOURCES V2/IMAGES/TRACKING IMAGES/` → `circle.png`, `curved red arrow with white outline.png` |
| SFX (akward, typing 2, ding, correct, breast twitch, money, pop, swoosh, loading, suspense, riser, camera flash, shock, rizz…) | `EDITING RESOURCES V2/SFX/` |
| Pop-ups | `EDITING RESOURCES V2/IMAGES/POPUPS/` → `NBA Goat/`, `Dellavadova/`, `Trevor's Card/` |
| Images (crying sob, skull, laugh, think, rizz, bandage heart, colour plates) | `EDITING RESOURCES V2/IMAGES/` |
| Full iOS emoji pack | `EDITING RESOURCES V2/IMAGES/FULL IOS EMOJI PACK/` |
| Fonts (Lemon Milk, Capcut Montserrat) | `EDITING RESOURCES V2/FONTS/` |
| BYB songs (Joyful Chess, Ts Pmo, Kai suspense, Say Goodbye, wtf u tryna say…) | `EDITING RESOURCES V2/BGSONGS/BYB x Trevor BGSONGS/` |
| Other songs (FUNK ABNORMAL, lil peep nuts slowed, …) | `EDITING RESOURCES V2/BGSONGS/` |
| BYB source videos (TREVORS NBA GOAT, redemptions, …) | `EDITING RESOURCES V2/BYB_VIDEOS/` |
| BYB hooks | `EDITING RESOURCES V2/BYB_HOOKS/` |
| Deagzzz reference videos (red circle / arrow looks) | `EDITING STYLES/DEAGZZZSHORTS STYLE/references/` |
| Overlays (green flash, money cash falling) | `EDITING RESOURCES/OVERLAYS/` |
| Trevor / NBA GOAT / Della images (older set) | `EDITING RESOURCES/Trevor Lawrence images/` |

### Google Drive: other folders the user sent
| What | Link |
|---|---|
| Speed-edit resources (same content as EDITING RESOURCES V2 + vipfx packs: IshowSpeed SFX pack by vipfx.zip, Purple & Gold / Blue & Green Transitions.zip, CC + SHAKE #1/#2 xml, Texts xml, lemon_milk.zip, Falling Snow overlay) | https://drive.google.com/drive/folders/1DeJmnmdJ5A7gKr93tZBAQu3EogHM9PcZ |
| vipfx pack (snow overlay, texts xml, CC + SHAKE xml, transitions, SFX pack, Lemon Milk) | https://drive.google.com/drive/folders/1GeThKSLIingWkN7Rz6boeNzK0Lf3R4lt |
| Editing pack CCs (PERFECT / QUALITY / GOLD CC .ffx) | https://drive.google.com/drive/folders/1yhy5eK1Y0xCnsr2j-UY4HqrDwB4ySkv1 |

### Local (render machine)
| What | Path |
|---|---|
| Ref repo clone (builder + comp actually used) | `/home/user/ref-texts` (branch `claude/charming-gates-tzhexl`) |
| Project file for this video | `ref-texts/tools/xs/projects/byb1.py` |
| Builder / comp | `ref-texts/tools/xs/build_xsf.py`, `ref-texts/src/xs/XSF.tsx` (comp `XS-byb1-titled`) |
| Text presets / fonts / easing | `ref-texts/src/xs/textStyle.tsx`, `ref-texts/src/xs/pooriMath.ts`, `ref-texts/public/fonts/` |
| Title slider + tracking overlays | `ref-texts/src/xs/TitleSlider.tsx`, `ref-texts/src/xs/TrackOverlays.tsx`, `ref-texts/tools/xs/byb1_overlays.py` |
| Nose tracker + face model | `ref-texts/tools/xs/nose_track.py`, `ref-texts/models/yunet.onnx` |
| SFX used (copied from the user's packs) | `ref-texts/public/xs/sfx/vipfx/` (akward, typing2, ding, correct, breast_twitch, money, pop, swoosh, swoosh_user, whoosh, punch, loading, suspense, riser, camera_flash, boom) |
| Tracking images (cleaned) | `ref-texts/public/xs/track/arrow.png`, `circle.png` |
| Pop-ups / emoji | `ref-texts/public/xs/pop/` (goats, delly, sob, skull_c) |
| Transitions | `ref-texts/public/xs/vipfx/trans/purplegold/`, `.../bluegreen/` |
| Snow overlay | `ref-texts/public/xs/overlays/snow.mp4` |
| Song | `ref-texts/footage/byb/joyful_chess.mp3` |
| Source + vocal stem + words | `ref-texts/footage/byb/input_q.mp4`, `stem.wav`, `words.json` |
| Helvetica (title) | `ref-texts/public/fonts/helv/helvetica.woff2` (user's Helvetica Light upload) |
| Copied caption system in my project | `me-editing/src/xs/textStyle.tsx`, `pooriMath.ts`, `xsCaptions.tsx`, `me-editing/public/fonts/` |
| Style guide | `TEXT_STYLE_GUIDE.md` (user upload) + 4 preset sheets (sheet_fonts / vipfx / poori / se) |
| Finished videos | `proj4/byb/BYB_SPEED_byb1*.mp4` |
| Deagzzz text styles (JSON, one per style) | `ref-texts/tools/textstyles/*.json` |
| Deagzzz text renderer | `ref-texts/src/textstyles/DeagzzzText.tsx` (`DEAGZZZ_STYLES`, `themeDeagzzzStyle`) |
| Name style (generic, any colour) | `ref-texts/tools/textstyles/deagzzz_name_light_glow.json` |

---

## TEXT STYLES

You are given 12 text styles (11 copied from @deagzzzshorts (IShowSpeed shorts editor), measured from his 1440x1920 frames, plus the user's own name style). Rebuild them in whatever tool you use (After Effects, Alight Motion, CapCut, Remotion/React, CSS/Canvas, Python/PIL). Every number is in PIXELS AT 1440 px FRAME WIDTH. Scale linearly for other sizes (1080 wide = x0.75).

### Font
Lemon Milk (free font). Bold for upright, BoldItalic for italic styles. ALL CAPS. `tracking_em` = extra letter spacing in em. `skew_deg` = extra slant. `size` = font size in px. `stretch_x` = horizontal scale.

### How to draw a style (layer order, back to front)
1. **shadow** items with `layer:"back"`: blurred copy of the text in `color`, offset `dx,dy`, gaussian `blur` px, grown by `spread` px, at `opacity`.
2. **glow** items: blurred copies of the text (radius = blur px) in `color` (`"inherit"` = the slot's `glow_color`) at `opacity`, scaled by `glow_scale`. `blend:"add"` = additive/screen (bloom), `"normal"` = normal. Shadows with `layer:"mid"` go between glow 0 and glow 1.
3. **shadow** items with `layer:"under_fill"`: tight drop shadow right under the letters.
4. **stroke2**, then **stroke**: outline `width` px, `position` outside/center/inner, `softness` = edge blur.
5. **fill**: `solid` color, or `linear_gradient` (angle_deg 180 = top→bottom; `stops` = [position 0..1, hex] over the text box).
   - **turbulence** (moving texture) is mixed into the fill. It is fractal/cloud noise that EVOLVES IN PLACE (it does NOT slide across). Use `scale_px` = blob size, `evolution_hz` = how fast it churns, `strength` = mix amount, `color_hi`/`color_lo` = noise colors, `blend:"two_tone"` = lerp lo→hi by noise then mix into the fill by strength. AE: Fractal Noise with Evolution keyframed, colorized, clipped to the text.
   - **bevel** = inner 3D bevel. Light from `angle_deg`; `highlight_color/strength` on the lit edge, `shadow_color/strength` on the far edge, `radius` px depth, plus an optional `inner_rim` glow just inside the edge.
6. **finish**: `edge_soften_px` = slight blur on the whole text, `chroma_bleed` = colour blur (video softness).

### Multi-colour text (`slots`)
A style with `slots` colours parts of the text differently. Each slot overrides fill / glow_color / stroke / bevel / turbulence.
- `line0`/`line1` = first/second line.
- `accent` = the key word.
- `slot_a`/`slot_b` = first/second half of the text.
- `punct` = ? ! *
- `quote` = the curly quotes “ ” (U+201C / U+201D) around a name (`color_mode` `"quote_white"`).

`color_mode` says how the slots are assigned.

### Colour tokens (any-colour styles)
A style with `main_color` can be recoloured: give it any light colour and every other colour comes from it.
- `$light` = main_color mixed with 25% white
- `$main` = main_color
- `$dark` = main_color mixed with 50% black
- `$rim` = main_color mixed with 45% white

Turbulence extras: `alpha_k` = how strongly the moving colour shows (default 0.65), `blob_scale` = blob size multiplier (default 1).

### Animation (`animation`)
- **Entries:**
  - `word_fade` = each word fades in, `word_stagger_s` apart, over `word_fade_s`.
  - `typewriter` = each letter appears, `char_stagger_s` apart.
  - `pop_scale` = quick overshoot pop.
  - `ending_slam` = slams in with a vertical blur (`entry_blur_y` px, `entry_blur_dur_s`).
  - `fade` = plain fade in.
- **Over the text's life:** scale goes `scale_start` → `scale_end`. Gentle float: `float_amp_px` position wobble and `float_rot_deg` rotation wobble.
- **Exit:** fade out over `exit_fade_s`.

### When deagzzz uses which style
- **Normal speech captions:** yellow_shine, pink_italic, cyan_italic, white_yellow_accent (the accent word = the key word). The colour changes between captions to keep it fresh.
- **Two-colour word or name / flag joke:** split_green_red, flag_tricolor.
- **Two-line emphasis:** red_stroke_lime.
- ***ASTERISK* realizations / actions** (`*CHECKING*`, `*GIVES MONEY*`): checking_orange_type (typed in, with keyboard typing SFX), money_lime (pop). Placed a bit above centre.
- **Ending punchline:** aura_crimson_bevel, ending_gold_sweep (slam in, with the ending shake).
- **Names** (the Trevor Lawrence intro, or any name that is said): name_light_glow, typed in with TYPING 2 SFX, in quotes, any light colour.
- **Position:** captions sit centred at about 42% of the frame height. One line, 1–4 words, Lemon Milk caps.

### On-screen text rules (user, BYB)
- The on-screen hook text must be DIFFERENT from the video title, but just as strong at hooking the audience.
- Use ONLY these punctuation marks on screen: "" - ** !
- Punctuation marks used must always have WHITE as their main color (“ ” - * !), whatever colour the words are.
- Names are typed in quotes: Lemon Milk Bold's own curly quotes “ ” (U+201C / U+201D), e.g. “TREVOR LAWRENCE”. The quotes are plain white with a white glow.
- Each character glows in a darker shade of its own colour (white quotes glow white). Only the drop shadow is black.
- Typing animation always with TYPING 2 SFX.
- Captions must NEVER block the person: put them under the faces (caption top y 1290 of the 1080x1920 frame, chest / table area). *ACTION* text and names go under the caption, the ending *TEXT* under the face. Pop-ups are BIG (~600-700 px wide), centred under the face.

### BYB campaign touch inside this style (user 2026-12-18: "review whole BYB, you're losing the campaign's touch")
- Songs ONLY from BYB x Trevor BGSONGS, in their set parts: Wtf u tryna say 0:00-0:15, Ts Pmo 0:00-0:15, Kai suspense 0:00-0:15, Joyful Chess 0:02-0:17, Say Goodbye 0:00-0:15 at -10 to -12 dB. No other songs.
- 15.50 s minimum. Speed + pitch up ~1.05x (anti viewjail), still over 15.50 s. Finish: sharpen, light denoise, contrast/colour up.
- Hook types from the refs: straight start with the title as hook, flash-forward (key line first, WHITE flash rewind, line again in its real place), answer tease (blurred/pixelated Delly). Typed action text over the opening ("*DEEPEST QUESTION ON EARTH*", "*GENERATIONAL QUESTION*", "*TALKING BUSINESS*").
- GREEN flash on Trevor's first shot (name intro), money words, good pop-ups (with cash / ding / correct / akward). RED flash on meme pop-ups, price drops, roasts (with fahh / shocked). WHITE flash on "goat" / "greatest" and on the rewind.
- GOAT: legends pop-up on "NBA goat", thinking hold 3-4 s (no word captions, typed *thinking*, loading/suspense), Delly on the name, end on "I can feel the tension".
- Ending *TEXT* = a quote to the viewer: "*COMMENT YOUR NBA GOAT*", "*IS THIS TAKE VALID*", "*DID YOU KNOW THIS*" (no ? on screen).
- Ear test: the audio alone must sound like one real conversation, every sentence complete.

### The 12 styles (exact parameters)

#### deagzzz_aura_crimson_bevel
Use: ending / *asterisk* realization. Upright Bold fiery crimson ending callout based on vipfx_text_fade: darker crimson outer bevel/outline, deep 3D sculpted smooth bevel, heavy black drop shadow, and blazing fiery red Deep Glow. Moving texture: fractal cloud noise that evolves in place (no sweep).
```json
{"font":{"italic":false,"size":83.03,"tracking_em":0.07,"word_gap_em":0.01,"line_height":1.18,"skew_deg":0.0,"uppercase":true,"stretch_x":1.01,"edge_blur_px":0.68,"alpha_gamma":0.73},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":true,"default_y_ratio":0.68},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#d42c0c"],[0.25,"#dd2206"],[0.5,"#df2105"],[0.75,"#e11500"],[1.0,"#d51200"]]},"glow_color":"#ff0000","glow_scale":1.0},"bevel":{"enabled":true,"radius":4.74,"angle_deg":136.7,"bevel_profile":"round","highlight_color":"#fc9a72","highlight_strength":0.9,"highlight_blend":"normal","shadow_color":"#370101","shadow_strength":0.55,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#fc9a72","inner_rim_strength":0.0},"stroke":{"enabled":true,"width":0.52,"color":"#570201","position":"outside","softness":0.75},"shadow":[{"dx":5.72,"dy":2.98,"blur":19.52,"spread":0.93,"color":"#020000","opacity":1.4,"layer":"back"},{"dx":13.15,"dy":13.78,"blur":4.6,"spread":0.89,"color":"#340500","opacity":1.39,"layer":"back"},{"dx":10.15,"dy":8.42,"blur":10.41,"color":"#000000","opacity":0.8,"layer":"under_fill","attenuate_glow":0.8}],"glow":[{"radius":1.84,"opacity":0.48,"color":"#ff0000","blend":"normal"},{"radius":24.15,"opacity":0.49,"color":"#a41700","blend":"normal"},{"radius":17.11,"opacity":0.46,"color":"#fb5300","blend":"add"}],"texture":{"flicker":{"enabled":true,"freq_hz":4.4,"depth":0.18},"turbulence":{"enabled":true,"scale_px":106.8,"octaves":2,"evolution_hz":3.0,"phase_offset":3.14,"drift_vx":0.0,"drift_vy":0.0,"seed":5,"strength":0.85,"bias":-0.0,"color_hi":"#ff6a18","color_lo":"#520400","blend":"normal"}},"animation":{"entry":"ending_slam","fade_in_s":0.08,"exit_fade_s":0.45,"scale_start":0.98,"scale_end":1.05,"float_amp_px":7.5,"float_rot_deg":0.4,"entry_blur_y":22.0,"entry_blur_dur_s":0.22},"finish":{"edge_soften_px":0.49,"chroma_bleed":1.37}}
```

#### deagzzz_checking_orange_type
Use: *asterisk* realization / action. BoldItalic blazing crimson-red action text based on se_text5 + vipfx_text_fade: narrow orange-gold smooth bevel & glowing rim, intense red-orange Deep Glow, and letter-by-letter typewriter reveal.
```json
{"font":{"italic":true,"size":80.78,"tracking_em":0.1,"word_gap_em":0.18,"line_height":1.18,"skew_deg":-0.04,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.66,"alpha_gamma":1.0},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":true,"default_y_ratio":0.44},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fa7300"],[0.25,"#ff1500"],[0.5,"#ff0e00"],[0.75,"#ff0e00"],[1.0,"#ff0d00"]]},"glow_color":"#ff0000","glow_scale":1.0},"bevel":{"enabled":true,"radius":5.18,"angle_deg":95.3,"bevel_profile":"round","highlight_color":"#f5a720","highlight_strength":0.85,"highlight_blend":"normal","shadow_color":"#752017","shadow_strength":0.39,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#f5a720","inner_rim_strength":0.03},"shadow":[{"dx":-3.4,"dy":1.62,"blur":19.53,"spread":7.24,"color":"#000300","opacity":1.35,"layer":"back"},{"dx":13.07,"dy":14.49,"blur":8.15,"spread":1.89,"color":"#2e0000","opacity":1.31,"layer":"back"},{"dx":13.32,"dy":10.33,"blur":9.22,"color":"#000000","opacity":0.78,"layer":"under_fill","attenuate_glow":0.51}],"glow":[{"radius":2.82,"opacity":0.56,"color":"#ff0000","blend":"normal"},{"radius":17.8,"opacity":1.14,"color":"#b62600","blend":"normal"},{"radius":25.47,"opacity":0.3,"color":"#ff0000","blend":"add"}],"texture":{},"animation":{"entry":"typewriter","char_stagger_s":0.06,"char_fade_s":0.07,"exit_fade_s":0.06,"scale_start":1.0,"scale_end":1.0,"float_amp_px":1.0,"float_rot_deg":0.08},"finish":{"edge_soften_px":0.33,"chroma_bleed":0.97}}
```

#### deagzzz_cyan_italic
Use: caption. BoldItalic + forward-skewed electric cyan caption based on se_text3 cyan: saturated cyan-to-sky gradient, cyan Deep Glow bloom, and crisp jet-black drop shadow.
```json
{"font":{"italic":true,"size":83.73,"tracking_em":0.1,"word_gap_em":-0.03,"line_height":1.18,"skew_deg":-0.07,"uppercase":true,"stretch_x":0.99,"edge_blur_px":0.64,"alpha_gamma":1.34},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#43ffff"],[0.25,"#12fcfd"],[0.5,"#09f2fd"],[0.75,"#08e1fd"],[1.0,"#0ad5fc"]]},"glow_color":"#00a997","glow_scale":1.0},"bevel":{"enabled":true,"radius":3.54,"angle_deg":74.8,"bevel_profile":"round","highlight_color":"#e0cfd0","highlight_strength":0.52,"highlight_blend":"normal","shadow_color":"#360100","shadow_strength":0.35,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#e0cfd0","inner_rim_strength":0.07},"shadow":[{"dx":12.2,"dy":14.55,"blur":12.27,"spread":3.17,"color":"#00000f","opacity":0.99,"layer":"back"},{"dx":6.96,"dy":0.11,"blur":14.38,"spread":1.82,"color":"#000000","opacity":0.38,"layer":"back"},{"dx":8.74,"dy":8.12,"blur":8.28,"color":"#000000","opacity":0.52,"layer":"under_fill","attenuate_glow":0.43}],"glow":[{"radius":3.78,"opacity":0.54,"color":"#00a997","blend":"normal"},{"radius":14.19,"opacity":1.19,"color":"#006f6b","blend":"normal"},{"radius":14.96,"opacity":0.33,"color":"#00a3ff","blend":"add"}],"texture":{},"animation":{"entry":"word_fade","word_stagger_s":0.13,"word_fade_s":0.11,"exit_fade_s":0.14,"scale_start":0.99,"scale_end":1.02,"float_amp_px":1.5,"float_rot_deg":0.12},"finish":{"edge_soften_px":0.1,"chroma_bleed":1.68}}
```

#### deagzzz_ending_gold_sweep
Use: ending. Upright Bold ending punchline based on poori_text_shine: bright creamy lemon-yellow letters with white/yellow cloud texture, deep fiery crimson-red outer glow, vertical blur slam-in, and ending float.
```json
{"font":{"italic":false,"size":79.88,"tracking_em":0.08,"word_gap_em":-0.01,"line_height":1.19,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.73,"alpha_gamma":0.92},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":true,"default_y_ratio":0.42},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fffd9a"],[0.5,"#fffd72"],[1.0,"#fffc52"]]},"glow_color":"#ff2d04","glow_scale":1.0},"bevel":{"enabled":true,"radius":3.5,"angle_deg":128.0,"bevel_profile":"round","highlight_color":"#ffffff","highlight_strength":0.2,"highlight_blend":"normal","shadow_color":"#ff9610","shadow_strength":0.15,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":1.5,"inner_rim_color":"#ffe220","inner_rim_strength":0.69,"inner_rim_power":1.5},"shadow":[{"dx":28.6,"dy":16.67,"blur":20.19,"spread":2.85,"color":"#4a0000","opacity":0.89,"layer":"back"},{"dx":12.47,"dy":11.12,"blur":4.79,"spread":3.06,"color":"#3f0807","opacity":0.84,"layer":"back"},{"dx":-3.79,"dy":0.59,"blur":1.0,"color":"#000000","opacity":0.18,"layer":"under_fill","attenuate_glow":1.0}],"glow":[{"radius":24.0,"opacity":0.82,"color":"#ff2d04","blend":"normal"},{"radius":31.08,"opacity":1.15,"color":"#ac0000","blend":"normal"},{"radius":4.5,"opacity":0.65,"color":"#ff8814","blend":"add"}],"texture":{"turbulence":{"enabled":true,"scale_px":237.6,"octaves":2,"evolution_hz":0.55,"phase_offset":4.76,"drift_vx":-85.0,"drift_vy":-10.0,"seed":35,"strength":0.87,"bias":0.02,"color_hi":"#ffffff","color_lo":"#fffa14","blend":"normal"}},"animation":{"entry":"ending_slam","fade_in_s":0.06,"exit_fade_s":0.25,"scale_start":1.0,"scale_end":1.05,"float_amp_px":7.0,"float_rot_deg":0.35,"entry_blur_y":28.0,"entry_blur_dur_s":0.22},"finish":{"edge_soften_px":0.35,"chroma_bleed":1.35}}
```

#### deagzzz_flag_tricolor
Use: caption / accent word. Two-line Upright Bold caption based on se_text1: bright yellow top line over a green/white/red tricolor accent word + white text, with matching glows and crisp dark shadow.
```json
{"font":{"italic":false,"size":79.96,"tracking_em":0.11,"word_gap_em":-0.02,"line_height":1.17,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.59,"alpha_gamma":0.65},"layout":{"align":"center","auto_split_lines":2,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"flag_tricolor_two_line","palette":{"fill":{"type":"solid","color":"#fffb06"},"glow_color":"#fff406","glow_scale":1.0},"slots":{"line0":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fffb01"],[0.25,"#fffb01"],[0.5,"#fffb02"],[0.75,"#fffb06"],[1.0,"#fffd12"]]},"glow_color":"#ffee04","glow_scale":0.9},"tri0":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#12fe00"],[0.25,"#14fd03"],[0.5,"#0cfd05"],[0.75,"#0bfd05"],[1.0,"#12fe07"]]},"glow_color":"#10ff06","glow_scale":0.93},"tri1":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fffefc"],[0.25,"#fffefd"],[0.5,"#ffffff"],[0.75,"#ffffff"],[1.0,"#fdfdfb"]]},"glow_color":"#ffffff","glow_scale":0.82},"tri2":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#ff1803"],[0.25,"#ff1304"],[0.5,"#fe0d05"],[0.75,"#ff0a05"],[1.0,"#ff0504"]]},"glow_color":"#ff1408","glow_scale":0.8},"plain":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#f3f2f0"],[0.25,"#f1f1ef"],[0.5,"#f1f1f1"],[0.75,"#f2f2f1"],[1.0,"#f4f3f2"]]},"glow_color":"#ffffff","glow_scale":0.82}},"bevel":{"enabled":true,"radius":1.2,"angle_deg":129.1,"bevel_profile":"round","highlight_color":"#746192","highlight_strength":0.4,"highlight_blend":"normal","shadow_color":"#2d2c4a","shadow_strength":0.29,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#746192","inner_rim_strength":0.1},"shadow":[{"dx":-4.07,"dy":2.6,"blur":20.46,"spread":2.1,"color":"#000000","opacity":1.82,"layer":"back"},{"dx":12.61,"dy":13.25,"blur":2.71,"spread":0.62,"color":"#201b14","opacity":0.84,"layer":"back"},{"dx":8.84,"dy":5.83,"blur":12.56,"color":"#000000","opacity":0.84,"layer":"under_fill","attenuate_glow":0.93}],"glow":[{"radius":1.0,"opacity":0.9,"color":"inherit","blend":"normal"},{"radius":15.5,"opacity":1.08,"color":"inherit","blend":"normal"},{"radius":21.64,"opacity":0.26,"color":"inherit","blend":"add"}],"texture":{},"animation":{"entry":"word_fade","word_stagger_s":0.12,"word_fade_s":0.1,"exit_fade_s":0.12,"scale_start":1.0,"scale_end":1.01,"float_amp_px":1.0,"float_rot_deg":0.1},"finish":{"edge_soften_px":0.14,"chroma_bleed":1.18}}
```

#### deagzzz_money_lime
Use: *asterisk* realization / action. Upright Bold neon lime-yellow to vivid green callout based on poori_text_gold_aura: strong green Deep Glow, crisp jet-black drop shadow, and snappy pop + slow zoom-in. Moving texture: fractal cloud noise that evolves in place (no sweep).
```json
{"font":{"italic":false,"size":79.83,"tracking_em":0.07,"word_gap_em":0.02,"line_height":1.18,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.62,"alpha_gamma":1.03},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":true,"default_y_ratio":0.5},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fbfd00"],[0.25,"#a1fe00"],[0.5,"#86fd00"],[0.75,"#85fd00"],[1.0,"#78fe00"]]},"glow_color":"#da9a00","glow_scale":1.0},"bevel":{"enabled":true,"radius":7.73,"angle_deg":76.2,"bevel_profile":"round","highlight_color":"#fefb10","highlight_strength":0.9,"highlight_blend":"normal","shadow_color":"#01b1a8","shadow_strength":0.1,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#fefb10","inner_rim_strength":0.17},"shadow":[{"dx":15.64,"dy":14.87,"blur":20.55,"spread":1.37,"color":"#002200","opacity":1.61,"layer":"back"},{"dx":13.26,"dy":13.3,"blur":4.44,"spread":1.89,"color":"#072700","opacity":1.08,"layer":"back"},{"dx":3.36,"dy":3.59,"blur":7.59,"color":"#000000","opacity":0.63,"layer":"under_fill","attenuate_glow":0.57}],"glow":[{"radius":10.49,"opacity":0.8,"color":"#da9a00","blend":"normal"},{"radius":21.88,"opacity":0.97,"color":"#417a00","blend":"normal"},{"radius":7.8,"opacity":0.3,"color":"#14ba00","blend":"add"}],"texture":{"turbulence":{"enabled":true,"scale_px":110.0,"octaves":2,"evolution_hz":8.0,"phase_offset":4.71,"drift_vx":0.0,"drift_vy":0.0,"seed":2,"strength":1.0,"bias":0.0,"color_hi":"#e8ff40","color_lo":"#5ad000","blend":"two_tone"}},"animation":{"entry":"pop_scale","fade_in_s":0.05,"exit_fade_s":0.14,"scale_start":0.92,"scale_end":1.06,"float_amp_px":1.2,"float_rot_deg":0.1},"finish":{"edge_soften_px":0.24,"chroma_bleed":1.1}}
```

#### deagzzz_pink_italic
Use: caption. BoldItalic hot magenta caption based on vipfx_text_money: glossy pink-white specular bevel, heavy jet-black drop shadow, and vivid magenta bloom.
```json
{"font":{"italic":true,"size":79.91,"tracking_em":0.09,"word_gap_em":0.03,"line_height":1.18,"skew_deg":-0.31,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.7,"alpha_gamma":0.99},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#f514e3"],[0.25,"#fd0ce8"],[0.5,"#fd0be9"],[0.75,"#fd09e9"],[1.0,"#fd06e6"]]},"glow_color":"#250000","glow_scale":1.0},"bevel":{"enabled":true,"radius":4.61,"angle_deg":140.9,"bevel_profile":"round","highlight_color":"#f5aafe","highlight_strength":0.88,"highlight_blend":"normal","shadow_color":"#62173e","shadow_strength":0.58,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#f5aafe","inner_rim_strength":0.0},"shadow":[{"dx":8.55,"dy":7.97,"blur":20.29,"spread":0.93,"color":"#040000","opacity":1.49,"layer":"back"},{"dx":12.49,"dy":14.07,"blur":3.33,"spread":0.86,"color":"#310421","opacity":1.07,"layer":"back"},{"dx":7.26,"dy":5.86,"blur":10.35,"color":"#000000","opacity":0.9,"layer":"under_fill","attenuate_glow":0.46}],"glow":[{"radius":18.0,"opacity":0.18,"color":"#250000","blend":"normal"},{"radius":8.0,"opacity":0.61,"color":"#a60083","blend":"normal"},{"radius":14.72,"opacity":0.47,"color":"#ff00e6","blend":"add"}],"texture":{},"animation":{"entry":"word_fade","word_stagger_s":0.13,"word_fade_s":0.11,"exit_fade_s":0.14,"scale_start":0.99,"scale_end":1.02,"float_amp_px":1.5,"float_rot_deg":0.12},"finish":{"edge_soften_px":0.11,"chroma_bleed":1.34}}
```

#### deagzzz_red_stroke_lime
Use: caption / accent word. Two-line Upright Bold caption based on se_text4 + poori_text_shine: coral-red letters with thick crisp white outer stroke on top, in-place evolving lime-yellow cloud shine over neon green with green bloom on bottom. Moving texture: fractal cloud noise that evolves in place (no sweep).
```json
{"font":{"italic":false,"size":80.01,"tracking_em":0.11,"word_gap_em":-0.01,"line_height":1.18,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.64,"alpha_gamma":0.89},"layout":{"align":"center","auto_split_lines":2,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"two_line_dual","palette":{"fill":{"type":"solid","color":"#f43e46"},"glow_color":"#ffffff","glow_scale":0.22},"slots":{"line0":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#f64a51"],[0.25,"#fd4b51"],[0.5,"#fd4b51"],[0.75,"#fd4b50"],[1.0,"#cd4c53"]]},"glow_color":"#ff6868","glow_scale":0.67,"stroke":{"enabled":true,"width":6.31,"color":"#ffffff","position":"center","softness":1.8}},"line1":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#dcfd12"],[0.25,"#72db10"],[0.5,"#6cf809"],[0.75,"#6af804"],[1.0,"#55d20b"]]},"glow_color":"#24e804","glow_scale":0.61,"bevel":{"enabled":true,"radius":6.11,"angle_deg":82.2,"bevel_profile":"round","highlight_color":"#fdda24","highlight_strength":0.9,"highlight_blend":"normal","shadow_color":"#1f6a00","shadow_strength":0.4,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#fdda24","inner_rim_strength":0.07},"turbulence":{"enabled":true,"scale_px":120.0,"octaves":2,"evolution_hz":5.0,"phase_offset":4.71,"drift_vx":0.0,"drift_vy":0.0,"seed":1,"strength":0.35,"bias":0.0,"color_hi":"#f0ff10","color_lo":"#58c800","blend":"two_tone"}},"punct":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#ddd2d0"],[0.25,"#dbd0ce"],[0.5,"#ded2d0"],[0.75,"#dfd5d4"],[1.0,"#dbd4d6"]]},"glow_color":"#ffffff","glow_scale":0.0}},"shadow":[{"dx":9.42,"dy":4.15,"blur":20.88,"spread":1.77,"color":"#001805","opacity":0.92,"layer":"back"},{"dx":12.75,"dy":12.53,"blur":3.17,"spread":3.06,"color":"#232c20","opacity":0.72,"layer":"back"},{"dx":5.0,"dy":13.28,"blur":11.68,"color":"#000000","opacity":0.37,"layer":"under_fill","attenuate_glow":0.0}],"glow":[{"radius":5.99,"opacity":0.0,"color":"inherit","blend":"normal"},{"radius":18.56,"opacity":0.42,"color":"inherit","blend":"normal"},{"radius":14.46,"opacity":0.36,"color":"inherit","blend":"add"}],"texture":{},"animation":{"entry":"word_fade","word_stagger_s":0.12,"word_fade_s":0.1,"exit_fade_s":0.12,"scale_start":0.99,"scale_end":1.02,"float_amp_px":1.2,"float_rot_deg":0.1},"finish":{"edge_soften_px":0.45,"chroma_bleed":1.4}}
```

#### deagzzz_split_green_red
Use: accent word. Upright Bold 2-color split based on se_text1 (6x deepglow2): neon green + vivid red (e.g. Portugal flag) with strong own-color bloom and crisp dark drop shadow.
```json
{"font":{"italic":false,"size":74.95,"tracking_em":0.07,"word_gap_em":0.18,"line_height":1.18,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0,"edge_blur_px":0.75,"alpha_gamma":0.71},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"split_two","split_ratio":0.57,"palette":{"fill":{"type":"solid","color":"#0dfd04"},"glow_color":"#0dfd04","glow_scale":1.1},"slots":{"slot_a":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#00fe00"],[0.25,"#00fe00"],[0.5,"#00fe00"],[0.75,"#00fe00"],[1.0,"#03fd00"]]},"glow_color":"#0ba300","glow_scale":1.14},"slot_b":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#ff0000"],[0.25,"#fe0000"],[0.5,"#ff0000"],[0.75,"#ff0000"],[1.0,"#ff0301"]]},"glow_color":"#ad1a03","glow_scale":1.09}},"bevel":{"enabled":true,"radius":3.81,"angle_deg":66.9,"bevel_profile":"round","highlight_color":"#4e1a2e","highlight_strength":0.02,"highlight_blend":"normal","shadow_color":"#273704","shadow_strength":0.34,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#4e1a2e","inner_rim_strength":0.15},"shadow":[{"dx":0.83,"dy":5.19,"blur":21.66,"spread":2.17,"color":"#0f0000","opacity":1.68,"layer":"back"},{"dx":13.36,"dy":12.54,"blur":4.32,"spread":0.86,"color":"#070000","opacity":1.17,"layer":"back"},{"dx":6.25,"dy":5.0,"blur":9.81,"color":"#000000","opacity":0.78,"layer":"under_fill","attenuate_glow":0.79}],"glow":[{"radius":18.0,"opacity":0.81,"color":"inherit","blend":"normal"},{"radius":27.91,"opacity":1.05,"color":"inherit","blend":"normal"},{"radius":5.93,"opacity":0.47,"color":"inherit","blend":"add"}],"texture":{},"animation":{"entry":"fade","fade_in_s":0.13,"exit_fade_s":0.16,"scale_start":0.98,"scale_end":1.02,"float_amp_px":2.0,"float_rot_deg":0.15},"finish":{"edge_soften_px":0.25,"chroma_bleed":1.27}}
```

#### deagzzz_white_yellow_accent
Use: caption / accent word. Classic deagzzz house caption based on vipfx_text: crisp upright white words with a vivid yellow highlight on the key accent word, luminous yellow bloom, and heavy dark drop shadow.
```json
{"font":{"italic":false,"size":79.84,"tracking_em":0.11,"word_gap_em":-0.02,"line_height":1.18,"skew_deg":0.0,"uppercase":true,"stretch_x":0.99,"edge_blur_px":0.37},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"accent_last_word","palette":{"fill":{"type":"solid","color":"#ffffff"},"glow_color":"#ffffff","glow_scale":0.36},"slots":{"base":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fffefd"],[0.25,"#ffffff"],[0.5,"#ffffff"],[0.75,"#ffffff"],[1.0,"#ffffff"]]},"glow_color":"#ffffff","glow_scale":0.59},"accent":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fdfc00"],[0.25,"#fefb00"],[0.5,"#fefb00"],[0.75,"#fefc00"],[1.0,"#fefd01"]]},"glow_color":"#fdf208","glow_scale":0.69}},"bevel":{"enabled":true,"radius":1.2,"angle_deg":56.6,"bevel_profile":"round","highlight_color":"#dcd8d4","highlight_strength":0.18,"highlight_blend":"normal","shadow_color":"#3f3b66","shadow_strength":0.26,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#dcd8d4","inner_rim_strength":0.12},"shadow":[{"dx":0.92,"dy":7.88,"blur":19.49,"spread":2.75,"color":"#090b00","opacity":1.47,"layer":"back"},{"dx":13.28,"dy":13.28,"blur":2.16,"spread":1.89,"color":"#2a2622","opacity":0.79,"layer":"back"},{"dx":10.64,"dy":6.24,"blur":8.85,"color":"#000000","opacity":0.57,"layer":"under_fill","attenuate_glow":0.01}],"glow":[{"radius":1.06,"opacity":1.42,"color":"inherit","blend":"normal"},{"radius":14.28,"opacity":1.17,"color":"inherit","blend":"normal"},{"radius":20.84,"opacity":0.26,"color":"inherit","blend":"add"}],"texture":{},"animation":{"entry":"word_fade","word_stagger_s":0.13,"word_fade_s":0.11,"exit_fade_s":0.12,"scale_start":0.99,"scale_end":1.02,"float_amp_px":1.5,"float_rot_deg":0.12},"finish":{"edge_soften_px":0.14,"chroma_bleed":1.15}}
```

#### deagzzz_yellow_shine
Use: caption. Upright Bold caption based on vipfx_text / poori_text_shine: creamy white-to-yellow vertical gradient, warm luminous yellow outer bloom, and crisp dark drop shadow. Moving texture: fractal cloud noise that evolves in place (no sweep).
```json
{"font":{"italic":false,"size":81.08,"tracking_em":0.1,"word_gap_em":-0.01,"line_height":1.19,"skew_deg":0.0,"uppercase":true,"stretch_x":0.99,"edge_blur_px":0.34,"alpha_gamma":0.69},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":false,"default_y_ratio":0.5},"color_mode":"uniform","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"#fdfeff"],[0.25,"#fefefa"],[0.5,"#fefcc6"],[0.75,"#fdfc3a"],[1.0,"#fefd18"]]},"glow_color":"#839600","glow_scale":1.0},"bevel":{"enabled":true,"radius":1.51,"angle_deg":70.8,"bevel_profile":"round","highlight_color":"#e6ce47","highlight_strength":0.24,"highlight_blend":"normal","shadow_color":"#210a24","shadow_strength":0.41,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":2.2,"inner_rim_color":"#e6ce47","inner_rim_strength":0.14},"shadow":[{"dx":12.1,"dy":12.8,"blur":10.0,"spread":4.29,"color":"#472900","opacity":1.44,"layer":"back"},{"dx":32.0,"dy":13.85,"blur":21.31,"spread":0.83,"color":"#191e00","opacity":0.53,"layer":"back"},{"dx":12.91,"dy":12.33,"blur":5.17,"color":"#000000","opacity":0.27,"layer":"under_fill","attenuate_glow":0.0}],"glow":[{"radius":15.22,"opacity":0.84,"color":"#839600","blend":"normal"},{"radius":19.64,"opacity":1.23,"color":"#625b00","blend":"normal"},{"radius":11.46,"opacity":0.26,"color":"#674300","blend":"add"}],"texture":{"turbulence":{"enabled":true,"scale_px":90.0,"octaves":2,"evolution_hz":4.0,"phase_offset":0.0,"drift_vx":0.0,"drift_vy":0.0,"seed":6,"strength":0.5,"bias":0.0,"color_hi":"#ffffff","color_lo":"#f6e800","blend":"two_tone"}},"animation":{"entry":"word_fade","word_stagger_s":0.14,"word_fade_s":0.12,"exit_fade_s":0.16,"scale_start":0.99,"scale_end":1.02,"float_amp_px":1.5,"float_rot_deg":0.12},"finish":{"edge_soften_px":0.09,"chroma_bleed":1.38}}
```

#### deagzzz_name_light_glow
Use: names on screen (the Trevor Lawrence intro, or any name that is said), typed in with keyboard typing SFX. Upright Bold, any light colour: set `main_color` and every other colour comes from it ($light = main + 25% white, $main = main, $dark = main + 50% black, $rim = main + 45% white). Fill = $light -> $main gradient, moving white glow inside the letters (stronger, tighter blobs: `alpha_k` 1.0, `blob_scale` 0.55), soft $dark glow at low opacity, crisp black drop shadow bottom-right. Quotes = Lemon Milk Bold's own curly quotes U+201C / U+201D, plain white with a white glow (slot `quote`, `color_mode` "quote_white"). Each character glows in a darker shade of its own colour; only the drop shadow is black.
```json
{"main_color":"#28ebe1","color_tokens":{"main_color":"any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink","$light":"main_color mixed with 25% white","$main":"main_color","$dark":"main_color mixed with 50% black","$rim":"main_color mixed with 45% white"},"font":{"file":"public/fonts/lemonmilk/LEMONMILK-Bold.otf","family":"LemonMilkBold","weight":700,"italic":false,"size":79.878,"tracking_em":0.082,"word_gap_em":-0.0124,"line_height":1.1852,"skew_deg":0.0,"uppercase":true,"stretch_x":1.0016,"edge_blur_px":0.735,"alpha_gamma":0.923},"layout":{"align":"center","auto_split_lines":1,"asterisk_wrap":true,"default_y_ratio":0.42},"color_mode":"quote_white","palette":{"fill":{"type":"linear_gradient","angle_deg":180,"stops":[[0.0,"$light"],[0.5,"$main"],[1.0,"$main"]]},"glow_color":"$dark","glow_scale":1.0},"bevel":{"enabled":true,"radius":3.5,"angle_deg":128.0,"bevel_profile":"round","highlight_color":"#ffffff","highlight_strength":0.25,"highlight_blend":"normal","shadow_color":"$dark","shadow_strength":0.2,"shadow_blend":"normal","specular_power":1.6,"inner_rim_width":1.5,"inner_rim_color":"$rim","inner_rim_strength":0.69,"inner_rim_power":1.5},"stroke":{"enabled":false,"width":0.0,"color":"#ffffff","position":"outside","softness":0.7},"shadow":[{"dx":8.0,"dy":9.0,"blur":3.0,"spread":0.0,"color":"#000000","opacity":0.95,"layer":"back"},{"dx":12.0,"dy":13.0,"blur":12.0,"spread":0.0,"color":"#000000","opacity":0.45,"layer":"back"}],"glow":[{"radius":16.0,"opacity":0.5,"color":"inherit","blend":"normal"},{"radius":26.0,"opacity":0.35,"color":"inherit","blend":"normal"}],"texture":{"shine_sweep":{"enabled":false},"flicker":{"enabled":false},"turbulence":{"enabled":true,"scale_px":237.6,"octaves":2,"evolution_hz":1.1,"phase_offset":4.756,"drift_vx":-260.0,"drift_vy":-20.0,"seed":35,"strength":1.0,"bias":0.32,"color_hi":"#ffffff","color_lo":"$main","blend":"normal","alpha_k":1.0,"blob_scale":0.55}},"animation":{"entry":"typewriter","char_stagger_s":0.055,"char_fade_s":0.065,"exit_fade_s":0.06,"scale_start":1.0,"scale_end":1.0,"float_amp_px":1.0,"float_rot_deg":0.08},"finish":{"edge_soften_px":0.35,"chroma_bleed":1.35},"slots":{"quote":{"fill":{"type":"solid","color":"#ffffff"},"glow_color":"#ffffff","glow_scale":1.0,"turbulence":{"enabled":false},"bevel":{"highlight_color":"#ffffff","shadow_color":"#9a9a9a","inner_rim_color":"#ffffff"}}}}
```
