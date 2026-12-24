# Set 4 (user 2026-12-24: BYB 2, Clix 2, QuarterJade 1, Nico 2)
| # | Spec | Story | Source time | Length | Score |
|---|---|---|---|---|---|
| 01 BYB | byb/BYB101 k5 | "no way, guys" -> *Release Day* typed out -> "is this first Bowman super?" -> "we got one" -> how hard it is -> gold card -> "we do this on release day" | user upload "SUPERFRACTOR ON RELEASE DAY" (720p) | 22.7 s | 16 |
| 02 Clix | campaigns/dec24_clix rg | version 4, see its STUDY.md | Dec 9 stream | 22.9 s | 19 |
| 03 Clix | pc | "you just ruined a kid's Christmas" -> the best dunker misses, "it's the ceiling" -> Hot Sauce "your life is on the line", "WHAT?" -> NBA finals, tie game, just need one -> makes it -> free gaming computer | Dec 9 stream, 2:12:16 to 2:13:51, 2:16:41 to 2:17:46 | 24.7 s | 18 |
| 04 QuarterJade | qr (Streamer Half, QuarterJade top, Masayoshi bottom) | "you ROBBED me?" -> "I'm broke, $100 please", "John's begging" -> "I upgraded your guy, so he's mine now" -> scream -> "you gave it to me, actually" | QuarterJade VOD 0:54:45 and 1:11:52 to 1:12:10, Masayoshi VOD in sync | 20.8 s | 17 |
| 05 Nico | ob | "I went for Obama" "that was 2008" -> does not believe in breathing the air -> "who did we all vote for in 2020?" -> filled out a form, sent emails -> host gives up | 2023 compilation, 18:35 to 19:07 | 21.1 s | 17 |
| 06 Nico | fb | UFO meeting, "FBI agents in this call" -> silver object story -> "he knows too much, over" -> "what's going on with the over?" -> "was I unmuted?" | 2023 compilation, 4:25 to 5:46 | 24.3 s | 17 |
| 07 BYB | byb/BYB101 k6 | "NO! oh no, they're gonna say it's rigged" -> free jerseys, Fanatics Under Wraps -> "the chosen one" -> signed Trevor jersey -> "what are the odds?" -> $325, Burrow / Allen / Lamar 99 bucks -> "welcome to Duval" | BYB_HOOKS "theyre gonna say its rigged!" (720p) | 24.8 s | 18 |

## Free moments (not used yet)
| Campaign | Moment | Time | Score |
|---|---|---|---|
| Nico | French class, "how do I say kiss me in French?" | 39:33 to 40:26 | 14 |
| Nico | RSVP and the "plus one" | 19:22 to 20:30 | 14 |
| Nico | Yubikey talk | 13:44 to 15:00 | 13 |
| QuarterJade | murder mystery, "why do you have a gun, John?" | 1:34:00 to 1:35:35 | 14 |
| Clix | "am I six foot? don't lie" with the pro dunker | 1:18:16 to 1:18:52 | 14 |
| BYB | 23 more clips in Drive > BYB_HOOKS (= `res/hooks`), 14 to 74 s each, whole card pulls, almost all 720p. No Trevor in them. Burned-in text: crop it out | see file names | not scored |

Skipped on purpose: the Nico recovery meeting (real names, sensitive).
Build: `python3 specs/build.py specs/NAME.py`, then camp.py. `fb`: run `sub.sh` first (close-ups instead of the gallery, so no full names are visible). `qr`: `python3 specs/qr.py DIR`, then the STREAMER_HALF.md script.

## Lessons
- A sound under a scream is not heard at the normal level: the fah on John's scream needed +3 instead of -4 (`length` 1.2 so it ends before his next words).
- Name tag that follows a head low in the picture lands on the centred captions: put the keys about 100 px higher.
- `dict(k='riser', end='flash', t=<flash>, t0=<start>)`: riser that ends on the first frame of a colour flash (dunk, shot, reveal).
- Two people far apart in the picture: stay on the speaker, then cut to the other one for their line. A crop with both cuts both faces.
- BYB footage is not only in BYB_VIDEOS: look in BYB_HOOKS too, those are whole 14 to 80 s videos.
- One unclear sentence ("you know who doesn't ... like that") was left out: no caption or cut on words that three transcripts read differently.
