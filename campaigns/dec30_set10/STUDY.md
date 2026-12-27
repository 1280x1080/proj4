# Set 10 (user: "3 different vid / story each: byb, clix, quarterjade, nicoiscold"), made with human-clip-mastery

Plans: `plans/make_plans.py` (stories by hand, times and words read from the edits) -> `01_dn.json` to `12_po.json`. Specs: `specs/*.py` (camp.py), `specs/half/make.py` (Streamer Half: f4, xm, si).

| No | Spec | Moment | Source |
|---|---|---|---|
| 01 BYB | dn | 20 cases without a big card -> signed Wembanyama, only 5 -> dinosaur walk | BYB_HOOKS "i feel like a dinasour" (exists only in 360p) |
| 02 BYB | tm | "they gon' say it's juiced" -> same player twice -> falls into the wrapper box | BYB_HOOKS "trip + mind boggling" |
| 03 BYB | ib | free $1,850 box for "Obi-Wan Kenobi" -> Chase Burns 1 of 1 | BYB_HOOKS "it burns" |
| 04 Clix | ch | dunk -> "take the charge, it works every time" -> dunked on again | 1:26:37 to 1:27:12 (the second dunk was 2.8 s of b-roll in set 3) |
| 05 Clix | gp | game point: "Duke's watching" mind games -> the dunker misses alone -> "I defended the best dunker" | 1:29:12 to 1:30:01 |
| 06 Clix | eg | loses to the 42 year old Professor -> "no ego, best player in the world" | 0:55:36 (ball through his legs), 0:59:27 to 1:00:09 |
| 07 QuarterJade | f4 | ALT + F4 twice, Masayoshi falls for it | Sydeon VOD 2:03:24 and 2:22:43, QuarterJade VOD +11.35 min, Masayoshi VOD -7.3 min |
| 08 QuarterJade | xm | stole his only brainrot -> "I ruined his Christmas break" | Sydeon VOD 0:48:29 and 0:51:24 |
| 09 QuarterJade | si | 39 year old sister, 6 a.m., quintillions | Sydeon VOD 1:26:04 and 1:30:52 |
| 10 Nico | su | "shut up and write" -> "Dorothy, shut up. so basically" | c22 32:11 to 33:25 |
| 11 Nico | mi | book club without the book -> "my game froze" | c22 2:50 to 3:27 |
| 12 Nico | po | "I was Susie's plus one", Susie is there | c23 19:23 to 20:03 |

## Blind viewer test (fresh helpers who know nothing)
Round 1 (old versions): 5, 5, 4, 4, 3, 4, 3, 5, 4, 5, 6, 6 of 10. The reasons were better than the numbers, so all 12 were changed: see "Mistakes that became rules" in the skill.
Round 2 (new versions): 5, 5, 5, 5, 3, 4, 3, 4, 3, 5, 6, 5. "Same age" (then number 05) was weak twice, so it was replaced by "game point". Names on people, words on the speaker's half, the game is shown, shorter endings.
Round 3 (third versions): 5, 6, 5, 5, 4, 6, 4, 4, 3, 6, (6 from round 2), 5. Averages: 4.5 -> 4.4 -> 4.9. After it: "red pants = Clix" and "he wants the foul" in 04, "he MISSED" on the frame of the miss in 05 (the viewer had thought it was a dunk). These two changes were not shown to a blind viewer any more.
Best for strangers: 02, 06, 10, 11. Weakest: 09 (a number nobody can see). It stays because "my sister is 39" is one of the campaign's own viral examples and the rest of the stream has no better unused story.
"NOT READY" of the checker in 02 ("mind-boggling") and 07 ("uh huh"), 10 ("Dorothy" = "Northie"): listened to and measured, the words are complete, the machine mishears them (music, very quiet, name).
Half sentences found behind the last word and removed: 06 (0.5 s of "I just g..."), 03 (0.3 s after "Burns!"), tiny ones in 05, 10, 12. `cuts.py` finds them by itself now.

## Notes
- No mirrored cuts (paused, see DECISIONS.md).
- Songs with a voice after 0:15 are loops of the part without a voice (`ts_pmo_loop`, `wtf_loop`, `kai_loop`, made with ffmpeg, not in the repo).
- Zoom layouts: only single tiles are shown, no full names.
- eg: a swear word is silent in the source copy (65.50 to 65.72 s). po: somebody swears in the background after "joke": voice off there.
- Guessed by ear: "yo, charge", "red's ball" (ch), "put a hurtin' on me" (ib), one unclear syllable before "bonus" (f4).

## Still free
Clix: "same age" with the dunker 1:16:49 + 1:40:55 (`specs/unused/ag.py`, finished but weak: 3 of 10 twice, not delivered), Professor 1v1 leftovers: "moving like that at 42, what peptides is he on" 0:55:12, "shooting foul!" 0:56:35, "he shot that mid-sentence on you" 0:58:22. Dunk 1:30:29, Aaron Gordon talk 1:41:57. Sydeon: "robbery time" 0:47:45.
