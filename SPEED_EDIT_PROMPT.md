# SPEED EDIT STYLE — MASTER PROMPT (user's words, in order)

Everything the user asked for this style, copied word for word (typos kept), followed by the settings that came out of it.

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
- **Pop-ups (updated 2026-12-06):** real HIGH-QUALITY images, not only emoji. Use them on words that have a logo (Google, YouTube, AdSense…), on money/objects ($20 bill, phone…) and on words that need emphasis. Search for the image (Wikimedia Commons first), remove the background (`rembg`, model `isnet-general-use`) and save it to `ref-texts/public/xs/pop/<project>/`. If the cut-out is bad (for example a flat banknote scan), use the clean image with rounded corners instead.
  - **Layer + spot:** BEHIND the captions, horizontally centred, with the centre slightly ABOVE the caption line (`y` ≈ 790 when `CAP_Y` is 850). They must never cover the campaign logo. Send thumbnails (`aspire/thumbs/`) so the user can say higher or lower.
  - **Animation (`mode='float'`):** ONLY float in and float out, both with an ease-out (cubic). In = rises about 110 px + fades in + scale 0.9→1 over 0.38 s. Out = rises about 80 px + fades out over 0.32 s. While on screen it floats smoothly up and down (sine, about 9 px). NO shake, NO rotation, NO overshoot pop.
  - **Sizes:** wide logos ≈ 520–560 box, round or square images ≈ 330–400.
  - **Sound:** one soft swoosh (`swoosh_user.mp3`) per pop.
- **Tracking images (updated 2026-12-06):** ONLY the user's (whop ai v2 › EDITING RESOURCES V2 › IMAGES › TRACKING IMAGES).
  - **Arrow = `curved red arrow with white outline v2.png`** (the new one).
    - It is BIG: width about 400–440 px.
    - The red part can be recoloured to fit the moment (`arrow_v2_{red,yellow,green,blue}.png`). The white glowing outline always stays white.
    - Placement is solved by `tools/xs/byb_overlays.py` (`arrow_fit`). It tests every direction (10° steps, normal and mirrored). The tip points at the head edge. Over the arrow's WHOLE life the tail must not cover the head or face, the captions or the campaign logo, and must not leave the 1080x1440 crop.
    - If the head fills the frame and nothing fits, zoom that shot out (V zoom about 0.86–0.9) or move the arrow to a wider shot.
    - Animation: fade in, swing into the final angle and slide in toward the head (ease-out), then a gentle pointing pulse, then fade out.
  - **Circle:** a CSS neon ring, as in the deagz ref (`EDITING STYLES/.../references`, circles at about 7 s).
    - It OUTLINES THE WHOLE HEAD (hair and chin included), not just the nose. The radius comes from the YuNet face-box width (`HEAD_R` ≈ 0.95 × box width). The centre is the face-box centre (so a turned head is still centred), raised 0.22 × box width. It follows the detected face every frame, lightly smoothed.
    - The ring is thin (≈ 3% of its diameter), with a white inner highlight line. Its glow stays tight ON the ring.
    - **Shadow:** the light comes from the TOP-LEFT, so a soft haze tinted with the ring colour (plus a little black) is cast UP-LEFT of the ring. It is strongest at the outline and fades with distance. It is ONLY outside the ring; the inside stays clean.
    - Colour fits the context (red / yellow / green / blue).
    - Pick a shot where the whole head fits (zoom out if needed). Pair the circle with Ding / Akward / Correct.
- **Caption height vs faces:** captions must NEVER cover the face. If the chin reaches the caption line in close-ups, move the captions DOWN together with their pop-ups (pops stay just above the captions) and the logo (keep the same caption→logo gap). Aspire sample: `SHIFT` 280 → `CAP_Y` 1130, pops `y` 1070, logo `y` 1495 (gap 365). The logo bottom must stay inside the crop (< 1680).
- **Campaign logo (when a campaign gives one):** horizontally centred, BELOW the captions (Aspire: `y` 1495 after the shift (1215 before), `w` 380, white logo with a dark drop shadow). It stays in the SAME position for the whole video and sits above pop-ups and video effects. Ending text and emoji are moved up so they never overlap it.
- **BYB / campaign music:** a phonk track with a real drop, synced so the drop lands on the payoff word. QUIET before the drop (`rel_db` −20 to −22) and louder only after it. For campaigns that say music must not drown the talking, use a small lift (+8 dB, not +12).
- **Title (when sending):** natural sentence case. Only the first word, names and important proper words are capitalised; one word may be in ALL CAPS for emphasis. Ends with 💀.
- **Description (when sending):** 2 paragraphs of 2–3 sentences each that explain the video, plus the required #/@ tags (campaign tags per platform).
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
| Tracking images (ONLY these) | `EDITING RESOURCES V2/IMAGES/TRACKING IMAGES/` → `circle.png`, `curved red arrow with white outline v2.png` (current arrow) |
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
| Tracking images | `ref-texts/public/xs/track/arrow_v2_{red,yellow,green,blue}.png` (current), `circle_v2_*.png`; circle is drawn in CSS (`TrackOverlays.tsx`) |
| Campaign pop images / logo | `ref-texts/public/xs/pop/aspire/`, `ref-texts/public/xs/aspire/logo_a.png` |
| Pop-ups / emoji | `ref-texts/public/xs/pop/` (goats, delly, sob, skull_c) |
| Transitions | `ref-texts/public/xs/vipfx/trans/purplegold/`, `.../bluegreen/` |
| Snow overlay | `ref-texts/public/xs/overlays/snow.mp4` |
| Song | `ref-texts/footage/byb/joyful_chess.mp3` |
| Source + vocal stem + words | `ref-texts/footage/byb/input_q.mp4`, `stem.wav`, `words.json` |
| Helvetica (title) | `ref-texts/public/fonts/helv/helvetica.woff2` (user's Helvetica Light upload) |
| Copied caption system in my project | `me-editing/src/xs/textStyle.tsx`, `pooriMath.ts`, `xsCaptions.tsx`, `me-editing/public/fonts/` |
| Style guide | `TEXT_STYLE_GUIDE.md` (user upload) + 4 preset sheets (sheet_fonts / vipfx / poori / se) |
| Finished videos | `proj4/byb/BYB_SPEED_byb1*.mp4` |
