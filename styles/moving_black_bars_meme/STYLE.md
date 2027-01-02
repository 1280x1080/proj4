# Editing style "MOVING BLACK BARS MEME STYLE"
The BYB / campaign look: black canvas, short title with coloured words on the top bar, 1:1 video in the middle, meme song, bouncing captions.
**Do not ask about the caption:** it is Color Bounce Shadow. Only change it when the user names another one (Color Bounce Stroke, Color Bounce Shadow + Stroke, none).

## What is different here: the bars move at the start
Everything else is the same as Black Bars MEME Style. Measured frame by frame from the user's CapCut recording (3 runs, 60 fps, 2026-12-30).

| | Start (0.0 s) | End (1.0 s, stays) |
|---|---|---|
| Upper bar edge | y 608 | y 420 |
| Lower bar edge | y 1312 | y 1500 |
| Visible video | 1080 x 704 | 1080 x 1080, exactly 1:1 |
| Title baseline | y 574 | y 386 |

- **Exactly 1 second (30 frames), starts on the first frame, EASE OUT** (fast first, soft stop), cubic bezier 0, 0, 0.58, 1. Only once, at the start of the video.
- **Title and upper bar are one piece:** the title always stands 34 px above the bar edge, on every frame. Never animate the title alone.
- Both bars move the same 188 px at the same time, upper one up, lower one down.
- The video itself does not move, grow or get squeezed: the bars only uncover it. Captions stay at y 960, always inside the opening.
- Swoosh IN and its sound still run in the first 0.5 s behind the bars. Keep the face near the middle of the square for the first second, or the bars hide it.
- In CapCut: title + upper bar in one compound clip, keyframe Position Y at 0:00 and 1:00, lower bar the same the other way, graph Ease out on both.

## The look (canvas 1080 x 1920, all numbers in `layout.json`)
| Part | Where | How |
|---|---|---|
| Background | top and bottom bar | pure black, bottom bar (y 1500 to 1920) stays EMPTY |
| Title | centred, baseline y 386 (34 px above the video) | CapCut Montserrat 78, white, no outline, no box |
| Emoji | right behind the last word, gap 12 px, 86 px | always iOS (Apple) picture, never Windows, never alone on a line |
| Video | x 0 to 1080, y 420 to 1500 | exactly 1:1, full width, sharp corners |
| Captions | exactly the centre of the square (y 960) | Color Bounce Shadow, Montserrat 64, one word at a time, lowercase, no punctuation, white / cyan / yellow / green |

## Title
- **One line. As short as possible** ("This movie is peak 😭"). The letters shrink from 78 to 62 by themselves so it stays one line.
- Two lines only when a short title would lose VERY IMPORTANT context that is needed to hook the viewer. Then the last line stays at y 386 and the first goes above it. Letters get small with more than about 45 letters: cut words.
- The title gives the situation, never the ending. The campaign's rules win (required name on screen).
- Highlight 1 to 3 words that carry the emphasis, the rest stays white. Only these four colours, bright on black, never paler or darker:

| Mark | Colour | RGB | Hex | For |
|---|---|---|---|---|
| `^word` | lime green | 81, 255, 0 | #51FF00 | win, money, good, the key word |
| `%word` | light cyan | 42, 232, 255 | #2AE8FF | who, names, second key word |
| `*word` | red | 255, 36, 46 | #FF242E | bad, crazy, danger, fail |
| `~word` | yellow | 255, 230, 0 | #FFE600 | funny, surprising, fourth choice |

## Picture look
**No Night View here.** Saturation **+40 %** (brightness stays the same) and Sharpen **130 %** (edges 130 % stronger, radius 1.6 px at 1080). Other amount: `"saturation"` / `"sharpen"` in the spec. Rough scale: 30 soft, 60 normal, 100 strong, 130 = the user's choice (2026-12-30). Shaky or blocky footage gets rougher at 130: look at a still first. Only on the video, never on title, captions, flashes or pop-ups.

## What moves (everything stays INSIDE the opening. After the first second title and bars never move)
- **Swoosh IN** on the first 0.5 s of the video, with awkward (funny, fail) or ding (nice) heard 0.03 s after the start, a bit louder than the voice.
- **Camera flash** + its sound on a cut where topic, scene or time changes, starts 0.15 s before the cut. Same talk goes on = plain cut, no sound.
- **Colour flash** on the first syllable of the key word: green + ding / kaching = good, money; red + boom + fah = hit, lost, bad. Purple is not used any more (user 2027-01-01). About one per 5 s.
- **Aggressive pop-up** picture, 1 or 2 per video on a reaction, only if the campaign allows foreign pictures.
- Slow zoom or crop that follows the face (`crop_keys`), mouth above the caption.

## Sound and length
1.05x speed, voice clear, meme song 11 dB under it (another one for every video), sounds 6 dB under the voice, opening sound +2, camera flash +8 (only on a clip where nobody talks in the first 0.25 s, else it hides the word: the script warns). No sound and no pop-up on the punch word (a name, a price): the word first, then picture + sound. Two ear models have to understand every clip of the FINISHED video, `gain` (dB) lifts a clip that is said very quiet. Word ends without a gap: `handoff/tools/word_end.py`. 15 to 25 s. Start on the first word, last word completely heard, then 0.25 s, then the end or the cut. Shape: strongest line, how it started, payoff, stop.

**Songs: ONLY the 4 of the Drive folder `BGSONGS > MEME BGSONGS` (user 2027-01-01, folder changed 2027-01-02, the script refuses every other one; list = `songs` in `layout.json`):**
| Song | Feeling | Start / loop |
|---|---|---|
| Ts Pmo | fail, chaos, dumb answer | 0:00 to 0:15, `ts_pmo_loop.wav` |
| One Piece, Mother Sea | fake tragedy, he loses, betrayal | `one_piece_mother_sea_even.wav` |
| kai-cenat-suspense | tension before a hit, short videos | 0:00 to 0:15, `kai_loop.wav` (has quiet holes) |
| Say Goodbye | goofy sad, has a voice | 0:00 to 0:15, 10 to 12 dB under, `say_goodbye_loop.wav` |
The folder changes: look into it before a set (`EDITING GUIDELINE v2` in it: a song that is not in the folder is not used, even if the guide names it). Another song only when the user names it: `"song_ok": "why"`. `*_loop.wav` and `*_even.wav` are made by us, they are in the scratchpad `res/songs`.

## Make a video
1. Pick the moment, write the title. 2. Copy `example_spec.json`, change it. 3. `python3 moving_black_bars_meme.py still spec.json 0.2,2,4`, look at the pictures. 4. `python3 moving_black_bars_meme.py render spec.json`.
- `clips`: `in` / `out` = seconds in the source; `crop` [centre x, centre y, size] + `crop_end`, or `crop_keys` [[second, x, y, size], ...]; `voice_off` = an unwanted next word starts; `gamma` 1.1 to 1.3 for dark footage; `words` [start, end, word].
- `broll` in a clip = other pictures while its voice runs on, same as in Black Bars MEME Style (skill `b-roll-mastery`).
- Campaign words: `caption_keep` ["XSHOT", "don't"] = captions keep exactly this spelling; `banned` ["..."] = the script stops when a forbidden word is on screen; `must` ["XSHOT"] = it stops when a required word is missing.
- `camera_flash`: numbers of the clips that start with one, e.g. [1, 3]. `events`: `clip`, `at` (source second) and `flash` (green, red), `popup` (picture file), `sfx`, `level`, `length`.
- **Ranking list** (ranking videos, user 2027-01-01): `ranking` = {"titles": {"1": "graded ^10", ..., "5": "^popcorn rain"}, "clips": [5, 4, 3, 3, 2, 1]} (rank of every clip). BIG list on the left, middle of the height (user's correction 2027-01-01: the titles are main information), every number its own colour, current rank 100 %, the others 30 %, a title shows up when its rank is reached. Titles 1 to 3 words, the middle row 2 short words (it stands next to the captions, the script stops when it is too long). Crop so that the face is at about 70 % of the width, then the list covers nothing. `"up": true` = the list counts up 1, 2, 3 (lesson, steps) instead of down, rank 99 for a clip = the whole list at 100 %, rank 0.5 / 6 = only dim numbers.
- **Riser**: `"riser": 1.9` in an event with a flash = the riser ends on the first frame of that flash. **Tag**: `"tag": "^XSHOT"` = small line under the square, for a name the campaign wants on screen when the title does not have it.
- **Cut check (user 2027-01-01, said many times: "the pronunciation needs to be clear"):** `render` and `sound` measure every clip and REFUSE when its last word still sounds at the cut or its first word has already started. Only the check: `cuts spec.json`. It says where the word is over, use that `out` (+0.08 s). Two clips that go on in the source: give both the same border second, then nothing can be lost. Noisy source (crowd, car, blaster): `"listen"` in the clip = clean voice file from `handoff/tools/sepv.py` (only for measuring; look first if it really holds the voice), or `"cut_ok": "why"` after checking the window with `ww` style listening (two speech models, window ends exactly at the cut).
- A word that starts at 0.0 s is covered by the opening sound: put 0.25 s of muted picture before it (`voice_off` = `in`).
- Shock / boom / fah start when the word is OVER, hold the picture 0.3 s longer with `voice_off` so they have room.
- The source has its own music: `handoff/tools/sepv.py SOURCE.wav PREFIX`, put `PREFIX_voc.wav` under the picture as its only sound, then our song.
- **Booms are heard** (user 2027-01-01): `vine-boom` at level 0, in a screaming room +5. Put it right AFTER the word, never on it. Last clip ends with a boom: `voice_off` after the last word and 0.4 to 0.7 s of picture for the boom.
- Sound: every clip is brought to the same loudness by itself (own value: `gain` in dB in the clip), whole mix -14 LUFS. Only sound changed: `python3 <script>.py sound spec.json` (4 s, picture stays).
- Only the template for CapCut: `python3 moving_black_bars_meme.py template "This ^movie is %peak 😭" out.png`

## Files
`STYLE.md` rules, `layout.json` numbers, `moving_black_bars_meme.py` script, `example_spec.json`.
Only in the user's zip (private): fonts, `emoji/`, `sfx/`, `songs/`, `reference_vs_script.mp4` (left the user's CapCut recording, right the script, normal speed then slow). Animation scripts `color_bounce.py`, `swoosh_in.py`, `color_flash.py`, `camera_flash.py`, `popup_punch.py` (in the repo they are in `anims/`).

## Check before sending
- [ ] stills at 0, 0.5 and 1.0: bars open, title 34 px above the bar in all three, full square at 1.0
- [ ] title short, one line if possible - [ ] only the 4 colours - [ ] iOS emoji - [ ] no Night View - [ ] video is a full square y 420 to 1500 - [ ] one caption word at a time, not on a mouth - [ ] flashes only inside the square
