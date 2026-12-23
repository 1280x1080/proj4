# Clix x Buffalo Wild Wings (Reach), studied 2026-12-23
Pay $1.25 / 1K views, from 5,000 views, max $500 per video. TikTok, Instagram, YouTube, X. Submit the link within 30 minutes. $2,597 of $5,000 was already paid out on 2026-12-23.

## Rules
- Only the Dec 9 stream, from arriving at the restaurant until leaving it (stream time 0:35:00 to about 2:59:00).
- BWW logo visible the WHOLE video (white version, under the square). No other logos: crop out the sub counter + red logo at the right (x > 1690 of 1920) and the score board at the bottom (y > 815).
- Caption must have #bwwpartner. English.
- Clix at BWW is the focus. Eating, drinking, food talk come first. Hooping is allowed, show food or the restaurant with it.
- Never show Clix or BWW in a bad light. No hate farming, rage bait or drama. One strike = out of all Reach campaigns.

## What the 5 viral clips use (all 12 to 15 s, logo under or inside the square)
| Moment | Stream time |
|---|---|
| Professor in disguise serves wings, reveal | 0:47:14, 0:50:42 to 0:51:05 |
| $1,000 to rig the game, then the crossover | 0:53:20, 0:54:50 to 0:55:12 |
| Professor teaches the crossover | 2:23:00 to 2:24:41 |

## Candidates (20 points)
| # | Flow | Score | Status |
|---|---|---|---|
| 1 | Offered the ref $1,000 -> "I could beat everybody" -> cooked -> "sun's in my eyes" -> "3-1" "4-1" | 18 | made (c2) |
| 2 | "HOT SAUCE!" -> Hot Sauce walks in -> trick -> fails -> "First try. Done." | 18 | made (c3) |
| 3 | Faked out -> waiter with wings -> "shooting sleeve?" -> reveal -> 1v1 -> "I thought you were a worker" | 17 | made (c1) |
| 4 | "Chicken nuggets at your grown age" (1:08:40 to 1:10:48) -> his order (1:37:47) | 14 | free, most food talk |
| 5 | Professor's crossover lesson (2:23:00 to 2:24:41) | 13 | free, used by 2 viral clips |
| 6 | Pro dunker, "are you 6'1?" / 8 months to dunk (1:16:30 to 1:37:20) | 12 | free, little food |
| 7 | Shirley Temple drinks with everybody (2:36:50 to 2:37:20) | 9 | free, nothing funny happens |

## How it is built
`specs/c1.py c2.py c3.py` list the cuts as pieces, `build.py` makes the keyed source with every piece at the same voice level, `head.py` tracks a head for the name tag (`k='track'` in camp.py). Render with `campaigns/dec20/camp.py`.
`hq/*.mkv` = stream parts: A 0:47:00, B 0:51:30, C 0:55:30, D 2:22:50, E 1:44:10, F 0:41:50, I 2:20:45, J 2:21:28, K 2:22:30 (each starts there, 1080p60). Logo = campaign resources, white version.
Missing sound: crowd laughing. Used `studio-audience-awwww` instead (c1 20.5 s, c2 12.9 s).

Music: 01 Ts Pmo, 02 Kai Cenat suspense (user 2026-12-23, start 0.65 so the swells hit the story start, the ball on his head and right after "4-1"), 03 Subway Surfers.
