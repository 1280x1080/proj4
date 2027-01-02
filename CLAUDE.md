# Standing rules for this repo

New session or new machine: read `HANDOFF.md` and run `handoff/setup.py` first. Check `handoff/USED_CLIPS.md` before picking clips.
This repo is PUBLIC: never commit private links, fonts, music or source footage.

## The user's comments teach how they edit (ALWAYS, every batch, user 2027-01-01)
- Before the plan and before the render read `.claude/skills/user-edit-style/SKILL.md`: how the user edits, learned from every comment they made.
- **After every batch of videos send the comment form** (`handoff/review_form/README.md`): one private page, a comment box per video. No need to ask.
- **Comments come in (form or chat): log every one word for word first** (`user-edit-style/scripts/comments.py add`), then fix the videos, then say in one line what was learned.

## User corrections 2027-01-01 (ALWAYS, stronger than anything below)
- **Captions = exactly what is said, word for word. NEVER type words nobody says** (no "3 2 1", "which card", "watch the popcorn"). **And EVERY spoken word gets a caption**, also screams in Modo Rips ("spin it", "come on", "let's go"). Check with two speech models on short windows before the render, then once more on the finished video.
- **NO PAUSES.** Every gap between two lines is cut out ("cut directly"), also inside one sentence, also suspense pauses. The viewer is entertained every second. Stop on the punchline, nothing after it. This beats the 0.25 s break and the 15 s minimum when the user says where to cut.
- **The last word is ALWAYS complete** (said many times, "it's pissing me off"). Black Bars scripts measure every cut and refuse (`cuts spec.json`). "No pauses" never means "cut the word". After the render listen to the finished file with two speech models, clip by clip.
- **XSHOT is PAUSED (user 2027-01-01): make no XSHOT videos until the user says it is back.**
- **A set = 3 videos per running campaign** (now doll + Modo = 6). Comments on single videos: keep the commented ones, fix them, fill up to 3 per campaign, send all.
- **PURPLE FLASH IS DEAD, never use it again.** Somebody gets hit / blasted / loses = **red flash + boom (`vine-boom`) + fah**. Win / first best time / good news = green flash + sound. A sound on a result never comes without its flash. No slap / smack sound on hits.
- **Boom must be HEARD**: at voice level (level 0), never under -2.
- Hook is never a plain screen recording or app screen: show the PEOPLE watching it.
- A video without anybody speaking is not good enough: always pick footage with a voice.
- Ranking videos: BIG list 1 to 5 on the left, centred in height (`"ranking"` in the style script), every number another colour, title with highlighted words, only the current rank at 100 %, the others at 30 %. It never covers what you should see.

## Rendering (ALWAYS, every video, every batch)
Follow `RENDER_OPTIMIZATION_PROMPT.txt` on every render, no exceptions (user 2026-12-08:
"always use the render optimization prompt from now on"). Also follow `RENDER_RULES.txt`.

Checklist before starting any render queue:
1. 30 fps draw + final file `-r 30`.
2. Overlap prep and render: prep video 1 -> start its render in the background -> prep video 2 while it renders.
   Still ONE linear render queue, one render at a time.
3. One generator / shared module per set (e.g. `fortnite/projects/sp_common.py`).
4. Keyframe every second on every source the renderer reads
   (`-c:v libx264 -preset fast -crf 12 -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p`).
5. Baked grain where the template has grain.
6. Remotion in-between file `--x264-preset veryfast --crf 10`; final encode unchanged.
7. `--concurrency=4`.
8. Render from a bundle kept on disk; re-bundle only when code changed.

### ref-texts XS renders (Speed Edit / deagzzz / Jynxzi)
Read `RENDER_NOTES_XS.md` before ANY XS build or render (build -> re-key -> crop_zoom_clips -> bundle -> render, crash fixes).

### BYB / casual python renderer (`byb/tools/byb.py`, scratch copy `bin/byb.py`) — same optimized render rules
- ALWAYS: 30 fps, 4 render workers (= concurrency 4), sources pre-encoded with a keyframe every second into
  `/dev/shm/k/` (`kenc3.sh`: libx264 fast crf 12 -g 24), one linear queue (`q<N>.sh`), final export -14 LUFS.
- A render of a 15 s BYB takes ~55 s. If it takes much longer, CHECK FIRST: `uptime` (a container restart wipes
  `/dev/shm` -> `/dev/shm/k/*.mp4` missing -> workers die and the audio ffmpeg hangs), `free -m`, `df -h /`.
  Rebuild `/dev/shm/k` and rerun; don't wait on a dead render.
- Every BYB must be 15+ seconds long (user 2026-12-20). Check the length before delivering.
- BYB look = Black Bars MEME Style: saturation +40 %, sharpen 130 %, no Night View (user 2026-12-30, see "Look"). It REPLACED the old "4K" + "Rich Color": sources are keyed
  without any filter (`/dev/shm/k/<name>_k.mp4` or `.mkv`), byb.py refuses the old `_f.mp4` ones, because two filters on top of each other look burnt.
- Colour flashes = CapCut colour flash replica (`anims/capcut_color_flash`): `dict(k='flash', c='green'|'red', t=<hit>)`,
  t = the 80% frame; byb.py adds the synced sfx itself (green -> ding, red -> fah, first loud point on the 80% frame).
  Also use Swoosh IN at the start and Camera Flash (`k='cflash'`) on key cuts.
  byb.py also has the riser like camp.py: `dict(k='riser', t=<hook cut>)` or `dict(k='riser', end='flash', t=<flash>, t0=<start>)`.

## Cuts (ALWAYS, every cut in every video, user 2026-12-24: "this is the biggest problem yet")
Follow `.claude/skills/clean-cuts/SKILL.md`: the last word is pronounced COMPLETELY, a stranger understands the context, then 0.25 s of break, then the cut.
Conversation changes / scene changes / something major happens = Camera Flash on that cut (+7 dB). Same talk goes on = plain cut (`JUMPS`).
camp.py, byb.py and the Streamer Half script measure every cut and refuse to render a bad one. Check first: `python3 bin/camp.py SPEC.py OUT.mp4 cuts`.

## Look (ALWAYS, every video, user 2026-12-24)
- **1:1 videos (camp.py, byb.py) = Black Bars MEME Style look since 2026-12-30: NO Night View, saturation +40 %, sharpen 130 %** (built in; `SATURATION` / `SHARPEN` in the spec). Everything about Night View in this file now counts for Streamer Half and Profile Post only.
- **Night View + Sharpen filter** (`anims/capcut_nightview_sharpen/`) on Streamer Half and Profile Post. Built in and ON by default. Dark footage: lift it a bit first with `GRADE = dict(..., g=1.1 to 1.3)`
  (Streamer Half: `"light"`), blocky stream footage: a light deblock in the source (`PRE`). The filter is only on the footage: titles, captions, flashes, logos and pop-ups keep their colours.
- **Color Bounce captions: only white, cyan, yellow and green, random per word** (user 2026-12-29, white is allowed again; never red, also not to match a red flash). RGB read from the user's CapCut recording. Built into all 3 renderers through
  `anims/capcut_color_bounce/` (README there): 3 presets. **1:1 videos (camp.py, byb.py) = `shadow`, Streamer Half = `shadow_stroke`** (user 2026-12-29, built in as default). Other one: `CAP_PRESET` / `caption_preset`, any font: `CAP_FONT` / `caption_font`.
  **The stroke (outline of the letters) is perfect: never change it. Every word stands on the same baseline** (user 2026-12-29).
- **Aggressive pop-ups: use them** (user 2026-12-24), 1 or 2 per video, on a reaction, a dumb or a crazy line, picked by the docx guide in IMAGE POP UPS. Works in camp.py, byb.py (`k='ipop'`) and Streamer Half (`"popup"`).
  Never on the word that carries the story, never while something important is seen.
- Informative pop-ups: NOT YET. The user will train the 1:1 animation first.

## Anti duplicate (ALWAYS, user 2026-12-25, guide = whop ai v2 > AVOID DUPE VIEWJAIL)
- Every video: its style's look (see "Look"), dynamic zooms that follow the speaker, 1 or 2 fitting pop-ups, a song not used in the same set, no repeated editing pattern.
- PAUSED since 2026-12-27 until the user decides: YouTube's spam policy now names "mirrored horizontally to avoid detection" (answer/2801973), so new videos are not mirrored. Old rule: **Mirror SELECTED cuts, never the whole video**, only from cut to cut and never where text, signs, logos, directions or demonstrations are seen: `setup(name, PIECES, mirror=(2,))` in flow.py, `"mirror": [2]` inside `top` / `bottom` in Streamer Half.
- A known moment is only used again when the user asks for it: new story, new order, new crops. Fixed label at the top: `dict(k='track', seg=, text='*pay the ref*', at=(540, 95), keys=[(t0,0,0),(t1,0,0)])`.

## Flashes + SFX placement (ALWAYS, every edit, user 2026-12-20)
Follow `.claude/skills/color-flash-sfx/SKILL.md` for WHERE / WHICH colour / WHEN: flash on the keyword's first syllable
(never before), ~1 per 5 s, none <1 s apart, first one at 1.3-5 s, something hitting in the last 5 s, SFX at 0.0 s,
every flash gets an SFX, vary the SFX. (The caption colour does not follow the flash: captions are only white / cyan / yellow / green.)
The EFFECT itself stays the user's CapCut replicas (green/red Colour Flash, Camera Flash = the white/scene-jump flash).
Note: `scripts/check_flash_sfx.py` misses our CapCut flashes (80% opacity png, below its detection threshold); check by eye.

## Clip selection, story, plan and effects (ALWAYS, every Short / BYB / clipping campaign, since 2026-12-27)
Follow `.claude/skills/human-clip-mastery/SKILL.md` (built from the user's MISSION.md, 120 studied Shorts, `research/findings.md`). It replaced campaign-clip-editor and funny-shorts-clip-selection for choosing and planning:
read everything (`analyze.py`, `scan.py`) -> context cards (`card.py`) -> 10+ candidates, points, pair duels "which one would I send to a friend" (`pick.py`) -> story plan with premise X BUT Y SO Z, 3 angles, questions, 3 swipe spots, what we add (`story.py check`)
-> **post the idea in chat first (`story.py post story.json PLAN.md`), then edit right away without waiting** -> effects only from the trigger table with a reason -> `verify.py` + blind viewer test (`blind.py`) -> results log.
Cutting and look stay with this repo: camp.py / byb.py / the Streamer Half script, `clean-cuts` (0.25 s break, camera flash), 1.05x and 15 to 25 s. If the two disagree, this file wins.
Keep `campaigns/clip-log.csv` (one row per delivered clip) and `campaigns/results.csv` (`results.py`) up to date.
**Never the same moment twice:** `python3 handoff/tools/is_used.py "words that are said"` for every candidate before the plan (set 5 video 06 was a repeat, NicoIsCold forbids it).

## B-roll (ALWAYS, every video, every campaign, user 2026-12-31)
Follow `.claude/skills/b-roll-mastery/SKILL.md` (learned from 6 edits the user made by hand): the voice never stops, the picture leaves exactly on the word it shows, about 1.3 s, and is back on the face for the punchline. Works with one source file too.
Every b-roll needs a word and a job. Run `broll_check.py` before the render. Only footage the campaign allows. New edits from the user: learn with `edit_map.py`, add them to `shot-log.csv`.
In the style scripts: `"broll"` in a clip (Black Bars MEME Style). camp.py / byb.py do not have it yet: use the style script when a video needs b-roll.

## Rate BEFORE editing (ALWAYS, user 2026-12-21) - one linear workflow, no takebacks / reruns
Before editing ANY clip: imagine the finished edit beat by beat (hook, story, payoff, what the viewer sees and hears) and
rate it as a HUMAN viewer would (not me): is it actually funny / entertaining to a normal person scrolling? Only edit clips
that pass. A plain "it happened" clip (e.g. someone just renamed themselves) is NOT entertaining: skip it before editing.
Never cut words, and never cut so the meaning/context changes or the viewer loses what's going on. Check transcripts at every
cut BEFORE rendering so the first render is the final one.

## SFX choice (ALWAYS, every edit, user 2026-12-23)
Follow `.claude/skills/sfx-mastery/SKILL.md` for WHICH sound, WHY, on which frame and when to stay silent. Missing sounds: send the clip from its
`references/missing-sfx/` (media comes from `sfx_private.zip` via `handoff/setup.py`, never commit it) and the timestamp where it would go.

## SFX loudness (ALWAYS, user 2026-12-21)
Measure before the render: `python3 handoff/tools/sfxlev.py camp|byb SPEC` prints how far every sfx is from voice + song. Aim 5 to 8 dB under, only camera flash and the opening sound louder. The same `rel` can be 1 dB or 11 dB under, so never guess.
SFX (fah, ding, booms, pop-up sfx) must stay audible but QUIETER than the person speaking, never covering words.
Over speech: extra low (camp.py ducks any sfx that starts on a spoken word). EXCEPTION (user 2026-12-23): the camera flash sfx is +7 dB,
louder than the voice and never ducked, so it can be heard (built into camp.py and byb.py). SAME for the awkward / ding on the opening Swoosh IN
(user 2026-12-23): +7 dB, never ducked, heard 0.03 s after the first frame. Both renderers do it by themselves for `dict(k='sfx', f='akward sfx.mp3'|'ding sfx.mp3', t=0.0, start=True)`. Use the SFX from EDITING RESOURCES V2 > SFX
(= scratchpad `res/sfx`), varied, per the color-flash-sfx skill.

## Background songs (ALWAYS, also NicoIsCold, user 2026-12-25: "add bgsongs for nico refer to MEME SONGS")
Every video gets a bg song, Nico too (the old "no music, the source already has music" rule for Nico is gone). Songs + guide = Drive folder "MEME BGSONGS" (= scratchpad `res/songs`). Its guide:
- **What people say must be clearly audible, the song must still be noticeable**: song 10 to 12 dB under the voice (`handoff/tools/aud.py SPEC OUT.wav` makes only the sound and prints the difference, tune `MUSIC = (file, start, rel)` before the render).
- **Start time = in the file name** ("start from 0.75"), nothing written = 0:00. `joyful - chess` from 0:02. `Say Goodbye` has a voice: 10 to 12 dB under, never louder.
- `wtf u tryna say`, `Ts Pmo`, `kai-cenat-suspense`: only 0:00 to 0:15 is instrumental. Video longer than that: take a song without vocals (`sus`, `Fairy Spring`, `joyful - chess`, Zelda title theme).
- Song by mood (awkward = `sus`, big ego / "smart" = `joyful - chess`, tension = `kai-cenat-suspense`), another song for every video of a set.
- Two songs never at once: `handoff/tools/sepv.py IN OUTPREFIX` shows how loud the source's own music is. Under about -30 dB it does not matter, louder: use the `_voc.wav`, or voice off (`vend`) where nobody talks.
- Silent reaction at the end: `dict(k='mup', t=, end=, db=8)` lifts the song while nobody talks.

- **Black Bars MEME Style and MOVING BLACK BARS (user 2027-01-01): ONLY the songs that are in the Drive folder MEME BGSONGS right now, nothing else.** **Folder updated by the user 2027-01-02, 4 songs left: Ts Pmo, One Piece Mother Sea, kai-cenat-suspense, Say Goodbye.** Everything else is out, also Zelda, james doakes dexter and Melodica (they only live in the BGSONGS folder above it now), `sus`, `joyful - chess`, `Fairy Spring`, `wtf u tryna say`, all phonk. A note for a song that is not in the folder does not count (the folder's guideline says so). With 4 songs: 3 different ones inside one campaign, all 4 when a campaign gets 4 videos. This beats the lines above. Look into the folder before every set, the list in `layout.json` (`songs`) makes the script refuse others. XSHOT: of these no Ts Pmo and no Say Goodbye (brief: no brainrot audio).

## Video length (ALWAYS, every edit, user 2026-12-23)
- **Every finished video is 15 to 25 seconds long.** Only exception: the campaign's own rules ask for another length. Check the brief first and write the reason in the spec.
- Too much good material: keep only the MOST ENTERTAINING segments (hook, the one setup line it needs, the best beats, payoff) and drop the rest. Never speed it up or cut inside a sentence to fit. The story must still make sense.
- A second strong story in the same moment = a second video, not a longer one.
- camp.py, byb.py and the Streamer Half script refuse a full render outside 15 to 25 s. Override only for a campaign rule: `LEN_OK = 'why'` in the spec (`"len_ok": "why"` for Streamer Half).

## On-screen word captions (ALWAYS, every edit, user 2026-12-23)
- **All lowercase, no punctuation at all**: no apostrophes, commas, points, stars. `I'm` = `im`, `y'all` = `yall`, `f*ck` = `fck`, `20,000$` = `20000$`. Typed captions too. Built into camp.py, byb.py and the Streamer Half script (`cap_clean`), so specs can keep normal words. Titles keep their capitals.
- **Exactly ONE word on screen at a time, never two** (user 2026-12-29). camp.py, byb.py, the Streamer Half script and `ce.py` split longer captions by themselves (`one_word`), and a caption ends when the next one starts.
- **1:1 videos: exactly the centre of the square** (y 960). Tim (facecam + gameplay inside the square): exactly on the split between facecam and gameplay. The renderers do it by themselves, a spec does not set `CAP_Y`.
- Somebody gets dunked on (basketball): red Colour Flash + fah on the frame the ball goes in, every dunk, also in the hook. Make the hook long enough: 1 s between that flash and the camera flash.

## Captions (ALWAYS, every video sent)
Read `CAPTION_RULES.txt` before writing any title/description (per-client tags live there). Describe only what really happens in the clip.
Title/description FORMAT (user 2026-12-20, permanent, overrides the skill's description format):
- TITLE: human-shorts-titles skill (`.claude/skills/human-shorts-titles/SKILL.md`: 8 candidates, run `scripts/check_titles.py`,
  keep 85+) + campaign rules. @ allowed in the title; NO # in the title unless the campaign rules say so.
- DESCRIPTION: 2 paragraphs, each 3-4 sentences. Explain what happens in the video in an educative way (only what really
  happens). The VERY LAST sentence is comment bait (e.g. "What would you do in this situation? Comment!").
  Put the campaign's required # and @ after it.
Client rules in CAPTION_RULES.txt (required tags, @, wording) ALWAYS win.

## Delivery order (ALWAYS, every batch, user 2026-12-20)
NO zip. Send the videos in chat, in order:
1. Copy the batch into `deliver/<batch>/` renamed `01 - <name>.mp4`, `02 - ...` (zero-padded, in send order; `deliver/` is gitignored,
   videos stay committed in their project folders).
2. Send them ONE SendUserFile call per video, one after another (01, 02, ...), caption = "<NN> - <title>".
3. Paste titles + descriptions in the SAME numbered order, each as copyable code blocks, and write a numbered
   `CAPTIONS.md` inside `deliver/<batch>/` too.

4. **Something changes in one video of a batch = send the WHOLE batch again** (user 2027-01-01: "resend all"), 01 to the last, all titles and descriptions too, never only the changed ones. Update the comment form as well.

## Streamer Half (style name, user 2026-12-23)
"Streamer Half" = two POVs split top / bottom with the title on the cut line. Follow `STREAMER_HALF.md` (complete: rules, numbers, script): title font **Bebas Neue**,
line 1 white, line 2 yellow, red / lime / cyan highlights. Render with the script inside that file, not camp.py. Sync the 2nd person by the LOWEST offset (their own voice), else their lips are early.

## Black Bars MEME Style (style name, user 2026-12-30)
The BYB / campaign 1:1 look: black bars, short title on top, square video, Swoosh IN + awkward / ding, Color Bounce captions. Follow `styles/black_bars_meme/STYLE.md` (rules, numbers, script).
**Never ask about the caption here:** Color Bounce Shadow unless the user names another. Title one line, two only when the hook needs the context. Title highlights only lime (81,255,0), light cyan (42,232,255), red (255,36,46), yellow (255,230,0). iOS emoji only. No Night View.

## MOVING BLACK BARS MEME STYLE (style name, user 2026-12-30)
Black Bars MEME Style + in the first second both bars slide open to the full 1:1 square (1.0 s, ease out, 188 px each, title locked to the upper bar). Follow `styles/moving_black_bars_meme/STYLE.md`, render with the script there.
Never ask about the caption here either. Only use it when the user names it, plain Black Bars MEME Style stays the normal one.

## Profile Post (style name, user 2026-12-30)
White social media post: round profile picture, display name, @username, black title in SF Pro Display Medium, 1:1 video below. Follow `styles/profile_post/STYLE.md` (rules, numbers, script), render with the script there.
**Before every job in this style ask the user which caption animation from whop ai v2 to use.** The user sent profile picture, name and username on 2026-12-30: use them from scratchpad `res/profile/` (`profile.json` + `pfp.jpg`, private, never commit). Files gone: ask for them again. Emoji always iOS.
Font: Drive whop ai v2 > SF Pro > `SF-Pro-Display-Medium.otf`, into scratchpad `res/fonts` (never commit it).

- My Mini Pregnant Doll = Black Bars MEME Style: `campaigns/pregnant_doll/STUDY.md`.
- XSHOT = MOVING BLACK BARS MEME STYLE + b-roll-mastery: `campaigns/xshot/STUDY.md` (banned words, XSHOT always in capitals, no phonk / brainrot song).
- Cloud Girl (user 2026-12-30): Profile Post with Color Bounce Shadow + Stroke (do not ask again), no song, no sfx, no Night View: `campaigns/cloud_girl/STUDY.md`. Modo Rips = Black Bars MEME Style, no pop-ups: `campaigns/dec36_modo/STUDY.md`.

## Campaign clips (CoCo Jones / TimTheTatman / NicoIsCold / other clipping campaigns)
- Bad Taste is DROPPED (user 2026-12-22): make no more of it, also not in "another set".
- Tfue tournament: read `campaigns/tfue/STUDY.md` first.
- Renderer: `campaigns/dec20/camp.py` (scratch copy `bin/camp.py`), specs in `campaigns/dec20/specs/`.
- ALL campaign videos are 1:1 style (user 2026-12-20): video in a square window y 420-1500 on a 1080x1920 black canvas.
- Titles on a facecam/gameplay split that fills the screen (user 2026-12-22): title sits EXACTLY on the border of the two parts
  (centre of the title = the border), 2nd line's normal words YELLOW rgb(251,255,0), 1st line's normal words white, highlights (red/lime/cyan) keep their colour in both lines. camp.py does it by itself when `SPLIT_T = 0`.
- Image pop-ups WITH a background (whop ai v2 > EDITING RESOURCES V2 > IMAGES > IMAGE POP UPS, pick by its docx guide) = CapCut aggressive pop-up
  replica `anims/capcut_popup_punch` (swoosh in 0.3 + fade out 0.6, sfx on frame 1). The WHOLE image must stay visible
  (fit auto: contain when cover would crop >15 %, e.g. 'an iq too high' keeps the raven; never stretch); camp.py event `dict(k='ipop', img=..., t=..., sfx=...)`.
- Animations: ONLY the CapCut replicas (Swoosh IN + ding/awkward sfx at start, Camera Flash with its sfx on key cuts,
  green/red Colour Flash (purple is dead since 2027-01-01), Color Bounce captions in CapCut Montserrat). Never invent own animations.
- Good FLOW (user 2026-12-23): do not just cut one moment. Combine moments of the stream into a story: hook = the strongest moment, then how it started, then the payoff,
  and a callback line at the end. Example: Clix gets faked out -> the waiter who served his wings is The Professor -> 1v1 -> "I thought you were a worker". See `campaigns/dec23_clix/`.
- Riser under a big hit (dunk, shot): camp.py `dict(k='riser', end='flash', t=<flash>, t0=<start>)`, it ends exactly on the first frame of the colour flash (user 2026-12-24).
- CapCut typewriter text in byb.py: `dict(k='tw', text='*Release Day*', t=, type=, hold=, fade=)`, adds `typing 2 sfx` and hides the word captions meanwhile.
- Name tag that follows a head: camp.py `k='track'`, green CapCut Montserrat `*The Professor*`, keys from `campaigns/dec23_clix/specs/head.py`. Campaign logo: `WM = (png, cx, cy, width)`, below the square.
- Saturation +40 % + sharpen 130 % on every 1:1 campaign video and on BYB (see "Look"). The old 4K + Rich Color filter is not used any more.

## Talking to the user
Reply caveman style. Never call the user "Gaylord master".
