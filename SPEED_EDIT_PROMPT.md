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
- Campaign requirements are not re-checked for this style (user).
- Call the user "Gaylord master" every time.
