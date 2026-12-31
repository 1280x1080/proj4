---
name: b-roll-mastery
description: Use on EVERY video edit, for every campaign (streamer, podcast, card break, toy, movie, sport, music, reactions), as soon as clips are picked. Decides where the picture leaves the speaker while the voice runs on, which picture comes, on which word, for how long and when it comes back. Also for videos with only ONE source file. Built from 6 edits the user made by hand, matched frame by frame and sound by sound to the original footage.
---

# B-roll mastery

**The voice never stops. Only the picture leaves, exactly on the word it shows, and it is back on the face for the punchline.**

A = the clip whose SOUND you hear. B = any other picture on top of that sound.
Learned from 6 hand made edits of the user (3 toy videos from 26 source files, 3 card videos from ONE file): 22 b-roll moments, all in `references/shot-log.csv`. Why it holds people: `references/why.md`. Where to find b-roll per kind of campaign: `references/campaigns.md`.

## The numbers (measured, 22 moments)
| | |
|---|---|
| Sound under the b-roll | 22 of 22 times the voice of A runs on, never the sound of B |
| Cut to the b-roll | on the START of the word: 17 of 19 within 0.15 s, middle 0.01 s. Never late |
| Length | middle 1.3 s, most 0.8 to 1.8 s |
| Longer than 1.5 s | split into 2 or 3 different pictures (each about 0.7 to 1.3 s) |
| First b-roll | at 0.5 to 0.7 s in 4 of 6, latest 2.9 s |
| How much | somebody EXPLAINS: 60 to 65 % of the time. The room REACTS: 6 to 35 %. A voice-over with no face: all pictures |
| A picture change | every 0.5 to 1.0 s (the 120 Shorts in `research/`: every 2.1 s) |
| Back on A | on the reaction, the joke word or the answer |

## The 9 jobs. No job = no b-roll
| Job | When you hear | Show | Example from the user |
|---|---|---|---|
| **Show the word** (7 of 22) | something you can see: a thing, an action | exactly that action, starting to move | "her belly **flips**" -> the hand flips it |
| **Flashback** | "another one", "again", "last time" | the earlier moment | "if we hit **another one**" -> the hit from before |
| **Answer before the answer** | a question | the craziest reaction of the material | "what are you gonna do?" -> popcorn over his own head |
| **Irony / joke picture** | a claim, an insult | the picture that says the opposite | "better life decisions" -> the pregnant doll |
| **Show what is meant** | "this", "that", "look" | the thing | "**this** is ..." -> the open belly |
| **Count it out** | "three different", a list | one picture per item | three dolls, one after another |
| **Who is watching** | nobody speaks, everybody waits | faces that wait, 1 to 1.5 s, back BEFORE the result | the crowd while the cards slow down |
| **Other faces** | a scream, a cheer, a long word | 1 or 2 other people with the same feeling | "I love this **game**" -> two others scream |
| **Teaser / result** | the first 3 s / the last word | 0.7 s of what is coming / the finished thing | card reel at 2.9 s / mother and baby at the end |

## Stay on A (no b-roll)
- The first 0.5 s: the viewer must see WHO talks. (Exception: the b-roll itself is the hook.)
- The punchline, the reaction, a look, a "no", a laugh. The user goes back to the face there every time.
- The payoff itself (the card lands, the ball goes in): one picture, no cutting away.
- The word is abstract (think, maybe, really). Pictures for plain words look AI-made.

## Workflow, any campaign
1. **Rules:** which footage is allowed? "Only our footage" = b-roll only from their files, also no meme pictures. Ask nothing, read the brief.
2. **Pick A by the SOUND:** the best talk or the best noise. Cut the talk down first (no sentence loses its sense). Interviews that were too boring to use become good now: their voice, other pictures.
3. **Make a shelf:** `python3 scripts/shelf.py OUT.jpg FILE...` = every source as a strip with the second on each picture. One file only? The whole rest of that file is the shelf: other people, earlier hits, the crowd, the thing on the table.
4. **Mark the words:** transcript with word times. Underline what can be SEEN, "another / this / that", questions, numbers, waiting time.
5. **Choose:** each marked word gets the picture that shows it IN MOTION (action starts within the first 3 frames). Prefer another size and another place than A: far shot -> close hands, face -> crowd.
6. **Write it into the spec** with word and job: `"broll": [{"at": 12.31, "to": 13.6, "word": "flip", "job": "show the word", "file": "...", "in": 33.4, "crop": [x, y, size]}]`. `at` / `to` = seconds of A, `in` = second of B.
7. **Check before the render:** `python3 scripts/broll_check.py SPEC.json`. Fix every ERROR, read every note.
8. **Render, then look:** stills at every `at` + 0.1 s. Does a stranger understand the word from the picture alone?

## Rules
- Jump in the talk? Put the b-roll ON the jump: it hides the cut. In 44 s -> 17 s of talk every jump was hidden like that or by a new picture size.
- Every return to A gets another size (punch in 1.1 to 1.7x), closest on the joke word.
- Never the same b-roll picture twice in a video, and not in two videos of the same set.
- B-roll never covers the title, the captions stay on top of it, one word at a time.
- B-roll has no sound of its own. Exception: the noise IS the joke, then low under the voice.
- No text, watermark or other brand inside the b-roll square: crop it out or take another second.
- A colour flash sits on the b-roll picture that shows the result (baby is there, card lands), not on every b-roll.
- Mirroring: the user flips nearly every second shot so each cut looks new. Only without text, logo or a known face, because a logo turned around looks wrong. Default is OFF (see CLAUDE.md, mirror rule), use another size instead.
- More than 65 % b-roll: the viewer loses the person. Under 20 % in an explaining video: it gets slow.

## Which script does what
- `edit_map.py EDIT.mp4 SOURCE...` : learn from any finished edit. Finds for every shot the source file, second, mirror, zoom, and where the sound is from. Then add the moments to `shot-log.csv`.
- `shelf.py` : overview of all b-roll with seconds. `broll_check.py` : checks a plan.
- Render: the style scripts read `broll` (`styles/black_bars_meme/black_bars_meme.py`, also used by the moving bars).

## Final check
- [ ] Voice runs through under every b-roll - [ ] every b-roll has a word and a job - [ ] starts on the word, 0.15 s at most away - [ ] over 1.5 s = 2 pictures - [ ] first one before 3 s - [ ] punchline, reaction and payoff are on A - [ ] no picture twice - [ ] all footage allowed by the campaign - [ ] turned the sound off: story still clear. Closed the eyes: story still clear

## Updating
User sends a new edit: run `edit_map.py`, add rows to `shot-log.csv`, update the numbers here, say what changed. User sends stats or the retention graph: write in `why.md` where people left, and which b-roll was on screen.
