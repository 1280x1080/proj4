# Editing style "Profile Post"
A white social media post with a video in it: profile picture, display name, @username, a title in black, below it a square video, below that empty white.

## Before you start: ASK THE USER
**"Which caption animation from whop ai v2?"** (every new job, before any edit). Choices: Color Bounce Shadow, Color Bounce Stroke, Color Bounce Shadow + Stroke, Typewriter, none. The script refuses to run without the answer (`"caption"` in the spec).
Nothing else has to be asked. No picture or names given = the default grey picture, `My Display Name`, `@MYUSERNAME`.

## The look, top to bottom (canvas 1080 x 1920, all numbers are in `layout.json`)
| Part | Where | How |
|---|---|---|
| Background | everything | pure white 255, stays white under the video too (y 1500 to 1920 is EMPTY) |
| Profile picture | circle 110 px, x 64 to 174, centre y 183 | always round, picture is cropped to its middle, no border |
| Display name | x 194, baseline y 174 | SF Pro Display Medium 46.5, black |
| @username | x 194, baseline y 225 | SF Pro Display Medium 34.5, black, not grey |
| Title | x 64, baselines y 319 and 387 | SF Pro Display Medium 68, black, left, line pitch 68, widest to x 1016 |
| Emoji | end of the title, on its last line | iOS (Apple) emoji picture 80 px, one normal space before it, never alone on a line |
| Video | x 0 to 1080, y 420 to 1500 | exactly 1:1, full width, sharp corners, no border, no shadow |

**Lined up:** left edge of the circle = left edge of the title letters (x 64). Left edge of the name letters = left edge of the username letters (x 194). The CapCut original was crooked there (circle 11 px, name 9 px off), do not copy that.
**Title length:** 2 lines is the normal look. 1 line: the header moves 68 px down. 3 lines: 68 px up. The last line always stays at y 387. More than 3: shorten it.
**Font:** only SF Pro Display Medium, for all three texts. No bold, no colours, no highlights, no outline.
**Emoji:** the picture the user sent had a Windows emoji. Always use the iOS one.

## What moves
Only the square. Header and title are there from the first frame to the last and never move, fade or flash.
Captions sit in the middle of the square (x 540, y 960). Colour flashes, camera flashes, zooms, pop-ups and the Night View filter stay INSIDE the square, the white never gets coloured.
The screenshot shows no captions, sounds or cuts, so for those the normal rules count: word captions lowercase without punctuation, one word at a time, 1.05x speed, 0.25 s after the last word, song 11 dB under the voice, 15 to 25 s.

## Title
Sounds like a person posting: a claim or a reaction in one sentence, capital only at the start and for names or ONE loud word, no full stop, one emoji at the end. Example: "This might be the best movie of all time 😱"

## Make a video
1. Ask for the caption animation. 2. Pick the moment, write the title. 3. Copy `example_spec.json`, change it. 4. `python3 profile_post.py still spec.json 0.5,2,4` and look at the pictures. 5. `python3 profile_post.py render spec.json`.
- `clips`: `in` / `out` = seconds in the source, `crop` = [centre x, centre y, size] of the square in source px, `crop_end` = slow zoom to there, `voice_off` = next unwanted word starts, `gamma` 1.1 to 1.3 lifts dark footage. `words` = [start, end, word] in source seconds.
- Typewriter: `"typed": [[second in the video, "text", typing seconds]]` instead of words.
- `sfx`: `[{"file": "ding sfx.mp3", "t": 0, "db": -8}]`.
- Only the template for CapCut: `python3 profile_post.py template "Title 😱" template.png` (see-through hole at the video).

## Files
`STYLE.md` rules, `layout.json` numbers, `profile_post.py` script, `default_pfp.png`, `template_blank.png`, `example_spec.json`.
Private, only in the user's zip, never in the public repo: `reference.png` (the user's screenshot), `reference_vs_script.png` (left the screenshot, right the script), `SF-Pro-Display-Medium.otf`, `CapcutMontserrat.ttf`, `emoji/` (missing ones are downloaded). Caption and filter scripts: `color_bounce.py`, `typewriter.py`, `capcut_nightview_sharpen.py` + `.cube` (in the repo they are in `anims/`).

## Check before sending
- [ ] caption animation was asked - [ ] circle and title start on the same line - [ ] name and username start on the same line - [ ] iOS emoji - [ ] white is really white, empty below the video - [ ] video is a full square y 420 to 1500
