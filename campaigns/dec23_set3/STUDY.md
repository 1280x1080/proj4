# Set 3 (user 2026-12-23: "another set and i want the basketball clip for clix")
| # | Spec | Story | Source time | Score |
|---|---|---|---|---|
| 01 Tim | sp | emotional -> "night and day" -> finds one, "come here little guy" -> changed the game -> "I just love the sprite" -> "where's the little fella?" | Dec 18 stream, 1:12:06, 1:12:52, 1:28:46 to 1:29:12, 1:43:06, 1:43:54, 1:56:18 | 17 |
| 02 Clix | dk | dunk over his head -> "I'm gonna show you a move" -> "what just happened to me?" -> world's best dunker -> 1v1, "five dunks on you?" -> eight months -> "I'M A DUNKER!" -> "it wasn't lowered, why y'all lying?" | Dec 9 stream, 1:16:10 to 1:16:49, 1:27:02, 1:31:47, 1:32:40, 1:34:08, 1:36:57 to 1:37:36 | 19 |
| 03 QuarterJade | eg (Streamer Half) | "I hope your winter break is terrible" -> he is probably 12 -> coal and chores -> somebody leaves a giant egg -> hatches it -> "we love Dorito Kid" -> "I said really mean things" | Sydeon VOD, 2:01:47 to 2:02:10, 2:15:02 to 2:16:15, 2:18:04 | 17 |
| 04 Nico | md | text from mom -> host -> certified W -> calm music -> text again -> "are you a prankster or what?" -> people leave | 2023 compilation, 40:38 to 42:09 | 18 |
| 05 Nico | po | "is it okay if I go potty?" -> speech club -> barges in -> "how do I f*ck up everything?" -> "you're a grown man" -> walks to the bathroom | 2023 compilation, 45:41 to 46:09 | 17 |
| 06 BYB | byb/BYB100 k3 | wig guys lose it -> chant -> king walks in -> goat question -> Dellavedova | king intro + goat | 15 |
| 07 BYB | byb/BYB100 k4 | list of 3: they kneel, $20,000 -> $500, neck joke | king intro + redemptions + mills | 14 |

## Free moments (not used yet)
| Campaign | Moment | Time | Score |
|---|---|---|---|
| Clix | shoots for a free PC: "your life is on the line" -> "NBA finals, tie game, Lakers" -> makes it for a fan | 2:12:10, 2:16:37 to 2:17:50 | 18 |
| Clix | "am I six foot? don't lie" with the pro dunker | 1:18:16 to 1:18:52 | 14 |
| QuarterJade | murder mystery, "why do you have a gun, John?" -> "it's me, let's dance it out" | 1:34:00 to 1:35:35 | 14 |
| Tim | "biggest dad streak", "like they call you fat but you're not that fat anymore" | 0:43:38, 0:52:25 | 13 |
| Nico | board game meeting: "why are you here?" "observation" | 22:20 to 22:48 | 14 |
| Nico | French class, "how do I say kiss me in French?" | 39:33 to 40:26 | 14 |

BYB: no unused footage left, both videos are new combinations of old moments. New BYB need new clips in Drive.
Build: `python3 build.py SPEC.py`, then camp.py; eg: `python3 eg.py DIR`, then the STREAMER_HALF.md script. BYB source `/dev/shm/k/trev_f.mkv` = king intro 13.680 s + mills 16.767 s + goat 18.769 s + redemptions 7.007 s with the 4K + Rich Color filter.

## Lessons
- Check that the last sound has at least 0.4 s of video after it (`plan.py` times against the length). Tim and QuarterJade had it cut off, found before sending.
- Never run builds, stills and a render at the same time: load 30 on 4 cores, a 60 s render took 170 s.
- Other people's full names stay off the screen in Zoom clips: crop them out.
- Version 2 (user 2026-12-23): captions lowercase without punctuation, centre of the square / on Tim's split, red flash + fah on all 4 dunks on Clix (hook made 0.6 s longer for it).
