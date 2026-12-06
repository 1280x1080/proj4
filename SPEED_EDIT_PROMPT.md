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
> Prove it matches: render a test composition with 4-5 captions using different presets (vipfx_text_popup, se_text1, poori_text_shine, vipfx_text_money, se_text3) at 1080x1440, 30 fps. Export stills of each, and compare them with stills rendered from the cloned repo at the same frames until they look identical.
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
- **Frame:** 1080x1920 at 30 fps (30fps ONLY, drawing + final file, user rule 2026-12-06), final crop 3:4 = 1080x1440 (rows 240–1680).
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
- **Pop-ups (updated 2026-12-06):** real HIGH-QUALITY images, not only emoji. Use them on words that have a logo (Google, YouTube, AdSense…), on money/objects ($20 bill, phone…) and on words that need emphasis. Search for the image using the try-order in **Image / logo / meme / trend research directory** below (Wikimedia Commons first, then backups), remove the background (`rembg`, model `isnet-general-use`) and save it to `ref-texts/public/xs/pop/<project>/`. If the cut-out is bad (for example a flat banknote scan), use the clean image with rounded corners instead.
  - **HIGH-QUALITY ONLY (hard limit, check every file before using it):**
    - **Format order:** SVG/vector first (render it at ≥ 1000 px), then transparent PNG, then JPG/WebP only when nothing better exists.
    - **Minimum size:** the source must be at least 2× the size it is shown at on screen. Never upscale a small image. Hard floor: 800 px on the long side for photos and 600 px for logos/icons. Reject thumbnails and `/mobile/` or preview URLs; ask for the `original` or full-size file (e.g. Commons `?width=900+`, kym-cdn `/original/`).
    - **Reject the file if it has:** a watermark, stock-site overlay or site URL; visible JPEG blocks/blur/noise; pixelated edges; a fake "transparent" checkerboard baked in; cropped-off parts; low contrast that won't read on video; or an outdated/wrong version of a logo (always use the brand's CURRENT official logo unless the story is about an old one).
    - **After background removal:** zoom in on the edges. No halos, leftover background, chewed edges or missing parts. If the cut-out is bad, try another model or source, or use the clean image with rounded corners.
    - **Final check:** look at the image at its on-screen size in a test still before rendering. If it looks soft or cheap, swap it for a better source from the try-order below.
    - **ONLY exception:** a lower-quality file may be used ONLY after EVERY source in the try-order (and every other reachable site in the research directory) has been checked and none has a high-quality version. Then use the best one found, show it at a smaller size so it stays sharp, and TELL the user which image is below the bar and which sources were checked.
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

## Image / logo / meme / trend research directory (user list, added 2026-12-06)

Use this list to find pop-up images, logos, memes and trend references. It has many sites so there is always a BACKUP when one site doesn't have the image or doesn't work. Reachability was tested from the cloud render machine on 2026-12-06:
- **OK** = the page opens from here.
- **BLOCKED** = the site's bot wall answers 403 to automated requests. Do NOT try to get around it (same rule as the YouTube bot check). Skip to the next site, or ask the user to download the file and drop it in Drive.
- "tested" notes = a real search or download worked from here.

### Try order for pop-up images (go down the list until one works)
1. **Brand / company logo** (Google, YouTube, Nike…): Wikimedia Commons (`commons.wikimedia.org`, `Special:FilePath/<file>?width=900`, tested) → SVG Repo (tested) → VectorSeek (tested) → Brands of the World (tested search) → Seeklogo / WorldVectorLogo (blocked here, user-only) → Google Images (look only).
2. **Old or alternate logo versions:** Logopedia (blocked here) → Brands of the World → Wikimedia Commons.
3. **Icon / symbol** (globe, phone, money, wifi…): SVG Repo → Wikimedia Commons (Oxygen / Crystal / Breathe icon sets) → The Noun Project → Iconfinder / Icons8 / IconScout / Flaticon (blocked here).
4. **Meme / reaction image:** Know Your Meme (tested, `i.kym-cdn.com`) → Imgflip (tested API) → Meme Generator → 9GAG / iFunny → Memedroid (blocked).
5. **Reaction GIF:** Tenor (tested) → GIPHY (blocked here).
6. **Photo of an object or person:** Wikimedia Commons → Google Images (look only) → Famous Birthdays / IMDb (people pages).

Every pop image must pass the **HIGH-QUALITY ONLY** gate (Pop-ups rule above). If the first site only has a small, blurry or watermarked version, go to the next site; never settle for low quality unless ALL sources were checked (see the ONLY exception). Every pop image still gets: background removed (`rembg` `isnet-general-use`, or the clean image if the cut-out is bad), trimmed, saved to `ref-texts/public/xs/pop/<project>/`, and the float-in / float-out animation.
Respect copyright, trademarks and licences, and check the campaign's rules on showing other brands' logos.

### Full list (with status from here)

**1. EXISTING BRAND / COMPANY LOGOS**

| # | Site | Use | From here |
|---|---|---|---|
| 1 | [Brands of the World](https://www.brandsoftheworld.com/) | Existing company logos, often vector. Search tested: works (`/search/logo?search_api_views_fulltext=<brand>`); download may need a login | OK |
| 2 | [WorldVectorLogo](https://worldvectorlogo.com/) | Brand logos as SVG/vector | BLOCKED (bot wall 403) |
| 3 | [Seeklogo](https://seeklogo.com/) | Company, brand, product and org logos | BLOCKED (bot wall 403) |
| 4 | [VectorSeek](https://vectorseek.com/) | Brand logos + vectors. Search tested: works (`/?s=<brand>`) | OK |
| 5 | [Google Images](https://images.google.com/) | Logo versions/colours. Page opens, but results are JavaScript-only, so no direct links from a script | OK |

**2. LOGO INSPIRATION / CREATIVE IDEAS**

| # | Site | Use | From here |
|---|---|---|---|
| 6 | [Pinterest](https://www.pinterest.com/) | Logo concepts and styles | OK |
| 7 | [Behance](https://www.behance.net/) | Pro logo and brand identity projects | BLOCKED (bot wall 403) |
| 8 | [Dribbble](https://dribbble.com/) | Modern / minimalist logo designs | OK |
| 9 | [LogoLounge](https://www.logolounge.com/) | Logo trends and collections | OK |
| 10 | [LogoDesignLove](https://www.logodesignlove.com/) | Logo/branding learning | OK |
| 11 | [LogoMoose](https://logomoose.com/) | Creative logo concepts | OK |
| 12 | [Awwwards](https://www.awwwards.com/) | Web design and branding inspiration | NO ANSWER |

**3. LOGO HISTORY / BRAND EVOLUTION**

| # | Site | Use | From here |
|---|---|---|---|
| 13 | [Logopedia](https://logos.fandom.com/) | Old logos, redesigns, history | BLOCKED (bot wall 403) |

**4. SVG / VECTOR LOGOS / ICONS**

| # | Site | Use | From here |
|---|---|---|---|
| 14 | [SVG Repo](https://www.svgrepo.com/) | SVG icons and logos. Download tested: works (`/download/<id>/<name>.svg`) | OK |
| 15 | [SVG Silh](https://svgsilh.com/) | Simple SVG silhouettes | BLOCKED (bot wall 403) |
| 16 | [Iconfinder](https://www.iconfinder.com/) | Icons and symbols | BLOCKED (bot wall 403) |
| 17 | [Icons8](https://icons8.com/) | Icons and illustrations | BLOCKED (bot wall 403) |
| 18 | [The Noun Project](https://thenounproject.com/) | Simple recognisable icons | OK |
| 19 | [IconScout](https://iconscout.com/) | SVG icons, illustrations, 3D | BLOCKED (bot wall 403) |

**5. LOGO TEMPLATES / GRAPHIC ASSETS**

| # | Site | Use | From here |
|---|---|---|---|
| 20 | [Freepik](https://www.freepik.com/) | Templates, vector illustrations | BLOCKED (bot wall 403) |
| 21 | [Vecteezy](https://www.vecteezy.com/) | Vectors, icons, graphics | BLOCKED (bot wall 403) |
| 22 | [Flaticon](https://www.flaticon.com/) | Ready-made icons | BLOCKED (bot wall 403) |
| 23 | [Creative Market](https://creativemarket.com/) | Paid templates and fonts | BLOCKED (bot wall 403) |
| 24 | [Envato Elements](https://elements.envato.com/) | Templates, graphics, mockups (paid) | BLOCKED (bot wall 403) |

**6. PROFESSIONAL LOGO DESIGN SERVICES**

| # | Site | Use | From here |
|---|---|---|---|
| 25 | [99designs](https://99designs.com/inspiration/logos) | Pro logo designs and designers | OK |

**7. TRENDING MEMES / VIRAL MEME RESEARCH**

| # | Site | Use | From here |
|---|---|---|---|
| 26 | [Know Your Meme](https://knowyourmeme.com/) | Meme origins and context. Image search tested: works (`/search?q=<meme>` → `i.kym-cdn.com` images) | OK |
| 27 | [Reddit](https://www.reddit.com/) | New memes (r/memes, r/dankmemes, r/wholesomememes). Opens, but the JSON API gives HTML from here | OK |
| 28 | [Memedroid](https://www.memedroid.com/) | Memes, funny images | BLOCKED (bot wall 403) |
| 29 | [Imgflip](https://imgflip.com/) | Meme templates. API tested: works (`https://api.imgflip.com/get_memes`) | OK |
| 30 | [Meme Generator](https://memegenerator.net/) | Meme templates | OK |
| 31 | [9GAG](https://9gag.com/) | Viral memes | OK |
| 32 | [iFunny](https://ifunny.co/) | Reaction images | OK |
| 33 | [GIPHY](https://giphy.com/) | GIFs and reactions | BLOCKED (bot wall 403) |
| 34 | [Tenor](https://tenor.com/) | Reaction GIFs. Search tested: works (`/search/<words>-gifs` → `media*.tenor.com` gif) | OK |

**8. TRENDING TOPICS / VIRAL INTERNET TRENDS**

| # | Site | Use | From here |
|---|---|---|---|
| 35 | [Google Trends](https://trends.google.com/) | Rising searches | OK |
| 36 | [Exploding Topics](https://explodingtopics.com/) | Early trends | OK |
| 37 | [Trend Hunter](https://www.trendhunter.com/) | Culture/tech trends | BLOCKED (bot wall 403) |
| 38 | [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter/) | Trending TikTok hashtags, songs, creators | OK |
| 39 | [YouTube Trending](https://www.youtube.com/feed/trending) | Popular videos | OK |
| 40 | [X Explore](https://x.com/explore) | Trending posts | OK |
| 41 | [Instagram Explore](https://www.instagram.com/explore/) | Popular Reels/posts | OK |
| 42 | [Pinterest Trends](https://trends.pinterest.com/) | Rising visual topics | OK |
| 43 | [Product Hunt](https://www.producthunt.com/) | Trending products/apps | BLOCKED (bot wall 403) |
| 44 | [Hacker News](https://news.ycombinator.com/) | Tech discussions | OK |
| 45 | [Reddit Popular](https://www.reddit.com/r/popular/) | Viral Reddit posts | OK |

**9. TRENDING PEOPLE / INFLUENCERS / CELEBRITIES**

| # | Site | Use | From here |
|---|---|---|---|
| 46 | [Social Blade](https://socialblade.com/) | Creator stats | BLOCKED (bot wall 403) |
| 47 | [Favikon](https://favikon.com/) | Influencer discovery | OK |
| 48 | [HypeAuditor](https://hypeauditor.com/) | Influencer audiences | OK |
| 49 | [Modash](https://www.modash.io/) | Influencer search | OK |
| 50 | [Famous Birthdays](https://www.famousbirthdays.com/) | Internet personalities | OK |
| 51 | [IMDb](https://www.imdb.com/) | Actors, entertainers | OK |
| 52 | [Forbes](https://www.forbes.com/) | Influential people | BLOCKED (bot wall 403) |
| 53 | [TwitchTracker](https://twitchtracker.com/) | Twitch stats | BLOCKED (bot wall 403) |
| 54 | [SullyGnome](https://sullygnome.com/) | Twitch analytics | BLOCKED (bot wall 403) |
| 55 | [YouTube Charts](https://charts.youtube.com/) | Music charts | OK |

**10. VIRAL VIDEOS / CLIPS / SOCIAL MEDIA CONTENT**

| # | Site | Use | From here |
|---|---|---|---|
| 56 | [TikTok](https://www.tiktok.com/) | Viral videos, sounds | OK |
| 57 | [YouTube Shorts](https://www.youtube.com/shorts/) | Short-form hooks and edit styles | OK |
| 58 | [Instagram Reels](https://www.instagram.com/reels/) | Viral Reels | OK |
| 59 | [Reddit Video](https://www.reddit.com/r/videos/) | Viral videos | OK |
| 60 | [Streamable](https://streamable.com/) | Short clips | OK |
| 61 | [Twitch](https://www.twitch.tv/) | Streamers, live moments | OK |
| 62 | [Kick](https://kick.com/) | Streamers | OK |
| 63 | [DailyMotion](https://www.dailymotion.com/) | Trending videos | OK |

### Quick access
- **Logos:** existing → Brands of the World, WorldVectorLogo, Seeklogo · inspiration → Pinterest, Behance, Dribbble · history → Logopedia · SVG → SVG Repo, Iconfinder, IconScout · templates → Freepik, Vecteezy, Envato · designers → 99designs
- **Memes:** origins → Know Your Meme · trending → Reddit, 9GAG, iFunny · templates → Imgflip, Meme Generator · GIFs → GIPHY, Tenor · humour → Memedroid
- **Trends:** Google Trends · Exploding Topics, Trend Hunter · TikTok Creative Center · YouTube Trending · X Explore, Reddit Popular · Product Hunt, Hacker News
- **People:** Favikon, Social Blade · HypeAuditor, Modash · Famous Birthdays · IMDb, Forbes · TwitchTracker, SullyGnome
- **Viral content:** TikTok, YouTube Shorts, Instagram Reels · Twitch, Kick · Reddit · Streamable

### Research workflow (user)
1. Find what's trending: Google Trends, TikTok Creative Center, Exploding Topics.
2. Find viral examples: TikTok, YouTube Shorts, Instagram Reels, Reddit.
3. Get meme origin and context: Know Your Meme.
4. Find popular people and creators: Social Blade, Favikon, TwitchTracker.
5. Get reaction GIFs and meme assets: GIPHY, Tenor, Imgflip.
6. Get visual branding and logos: Behance, Pinterest, WorldVectorLogo.

NOTE: trends change constantly. Check post dates, engagement and recent activity before assuming something is still trending. Respect copyright, trademarks, platform rules and asset licences when reusing content.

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
