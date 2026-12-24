# Set 5 (user 2026-12-24: "make another set" with 4 improvements): 2 Clix, 2 BYB, 1 QuarterJade campaign (Sydeon), 2 Nico

New in this set: Night View on every video, captions only cyan / yellow / green, aggressive pop-ups (1 or 2 per video), and the clean-cuts skill
(full last word + 0.25 s, camera flash on every change, no wrong picture at a cut).

| # | Spec | Source | Story | Score (20) |
|---|---|---|---|---|
| 01 | mo | BYB_HOOKS "theyre gonna say its rigged!" | signed Trevor jersey "smells like Moses, he split the sea" -> Duval -> 41 touchdowns | 16 |
| 02 | ed | BYB_HOOKS "holy scream" | Tom Brady 1 of 10 -> Thomas Edison Brady the third invented the light bulb | 17 |
| 03 | gr | Clix stream 1:57:07, 1:59:49, 2:40:37 | "I gotta feed their grandkids" -> winner Yeeting Grandmas -> "a grandma's in your arms" -> the dunker hits the shots -> $125 -> "he said thank you" | 16 |
| 04 | hs | Clix stream 2:41:53 to 2:42:30 | "1v1 first to 11, who's winning?" -> "he never was my rival, he was my little brother" -> "I just shoot threes" -> "I think so, yeah" | 15 |
| 05 | md.json (Streamer Half) | Sydeon VOD 1:33:36 to 1:35:46 | "why do you have a gun, John?" -> murder mystery -> "it's me, it's me" -> victory | 15 |
| 06 | nz | Nico compilation 45:06 to 45:29 | "in New Zealand" -> "uh, Visa" -> "it's off the map" -> Google "visa new zealand" | 17 |
| 07 | gn | Nico compilation 22:11 to 22:46 | "I just hit a family of five with my truck, but I'm here now" "that's okay" -> observation | 17 |

## Lessons
- Old cuts were 0.00 to 0.08 s after the last word. Whisper word ends are 0.1 to 0.4 s too early: measure the sound.
- The recording often jumps to another scene right behind the last word: 4 of 7 videos showed 4 to 10 wrong frames before the camera flash. Now found and repaired by the renderers (`cuts.hold`).
- The break makes videos 1.5 to 3 s longer: take a whole piece out, never the break.
- Nico compilations have burned-in captions: read them when whisper is unsure.
- say.py cuts the hour digit off long times: check the hour before downloading.

## Still free
- Nico: French class 39:33, RSVP 19:22, cryptids 24:37, Yubikey 13:44
- BYB_HOOKS: "no way he did it!" (Mexico fan, Mora 1/1), "rip table", "omg we cant be hotter"
- Clix: "how do I look as a player" 2:20:01
