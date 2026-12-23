# Set of 7 (user 2026-12-23: BYB 2, Tim 1, Nico 2, QuarterJade 1, Clix 1)
| # | Spec | Story | Source time |
|---|---|---|---|
| 01 Tim | t1 | "it's real to me, dammit!" -> not protecting his level -> "should I not do it raw?" -> uses the Infinite Anchor -> dies, level saved -> wins, "fake 30" | Dec 18 stream, about 0:51:20 to 1:15:00 |
| 02 Clix | cl | "chicken nuggets at your grown age?" -> yells for tenders -> Professor likes lemon pepper -> can't get messy -> germaphobe -> eats a wing | Dec 9 stream, 1:07:30 to 1:11:00 and 0:47:40 |
| 03 QuarterJade | sd (Streamer Half) | slammed the door -> "it's MINE" -> rich -> feels bad -> "GET OUT!" -> "but you can't" | Sydeon VOD, 0:44:55 to 0:52:07 |
| 04 Nico | gm | "can I watch the game please, Deb?" -> troll -> second monitor -> dog -> kicked -> "must have lagged out" -> "You have been removed" | 2023 compilation, 25:57 to 27:10 |
| 05 Nico | dv | host gets a beer -> "easy on the language" -> "now that he's gone" -> stares -> host back, "good evening" | 2023 compilation, 20:46 to 21:28 |
| 06 BYB | byb/BYB99 k1 | kneels -> "all hail the king" x3 -> Trevor walks in -> both kneel -> wig hangs over the chair -> Trevor laughs | ALL HAIL THE KING INTRO (all 13.7 s used) |
| 07 BYB | byb/BYB99 k2 | neck joke -> same guy kneeling earlier -> pack -> Davis Mills "ew" -> joke -> Trevor hides his face | ALL HAIL THE KING INTRO + GRANT CRACKS JOKE ON MILLS (joke already used in BYB92 1, new order) |

## Tim (Reach, Fortnite First Person)
Only the Dec 18 first person stream (footage 0:39:25 to 2:13:45). #FortniteFP required. No logos (his own logo is cropped out with `FACE`), nothing negative, background music under the stream. Pays from 10,000 views. Submissions closed Dec 23, 2026, 8 PM PT.

## Build
`flow.py` + `build.py SPEC.py` cut the pieces into one keyed source at one voice level, then camp.py. sd: `specs/half/spec.json` with the script in STREAMER_HALF.md. BYB source = both Drive clips joined with the 4K + Rich Color filter (`/dev/shm/k/wigs_f.mkv`, Mills time + 13.70).
Helpers: `handoff/tools/hls_part.py` (part of a Twitch VOD, fast), `words_twice.py` (check words in a short range two times), `frame_sheet.py` (contact sheet).

## Lessons
- Look at the source frames right after every cut: big burned-in text of the uploader gets cropped into nonsense (gm, "FOOT").
- Look 1 s past the planned end: the best ending can be there (gm, "You have been removed").
- Sounds with a late peak (bell-miss, correct, ceeday-huh) started 0.1 s before their flash. `_sync` in camp.py and byb.py now lines up their first strong hit.
- byb.py knows `c='purple'` now.
- Do not run checks while a render runs: it takes almost twice as long.
