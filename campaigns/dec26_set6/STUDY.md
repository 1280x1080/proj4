# Set 6 (user 2026-12-25: "use new skill make another set"): 2 BYB, 2 Clix, 1 QuarterJade campaign (Sydeon), 2 Nico

First set where `campaign-clip-editor` picked the moments (analyze.py on all footage, candidate cards, `plan.json` with word numbers, `cut.py`), then our own renderers made the videos
(`specs/flow.py` `from_cuts()` = the bridge from cuts.json to camp.py / byb.py).

| # | Spec | Source | Story (what a stranger sees) | Score (20) |
|---|---|---|---|---|
| 01 | rt (byb) | BYB_HOOKS "rip table" | the fall onto the table (teaser) -> "at the buzzer", Steph Curry autograph redemption -> "that can't be real life" -> "hands behind the back, I wanna break my nose" -> through the table -> "that wasn't a good idea" -> "I feel like Ron Holland" | 17 |
| 02 | ru (byb) | BYB_HOOKS "rise up and bring the earth down" | "super! for free!" -> two viewers who never buy a thing -> another viewer bought them a box -> 1 of 1 Dylan Harper Superfractor -> "rise up and bring the earth down" | 17 |
| 03 | wh (camp) | Clix stream 0:45:37 to 0:49:27 | "it's gonna land on PC" -> stops one slot next to it -> Hank plushie -> "can I keep it?" -> "yo bud, we need a PC" -> lands on PC -> "how did I just land on that?" | 16 |
| 04 | sf (camp) | Clix stream 1:18:19 to 1:18:49 | "you're not even six foot, man" -> the dunker is six two -> "do I look six foot?" "don't lie" -> chat says 5'5 -> on his toes, they check his shoes | 15 |
| 05 | chairs (Streamer Half) | Sydeon VOD 1:38:18 to 1:39:47 | musical chairs, the floor is lava: "easy" -> "how do you sit down?" -> five, four, three, oh no -> only two chairs -> "we're dead, we can fall together" | 15 |
| 06 | wr (camp) | Nico 2022 compilation 22:43 to 23:11 | "have you written a book?" "no, I play Fortnite" -> "why are you on the Zoom?" -> "it's about writing" -> the friend throws a fit -> the teacher stares, a guest smiles | 17 |
| 07 | wj (camp) | Nico 2022 compilation 19:13, 37:07, 41:03 | "I'm a walking W, you're an L" -> "what do you do for work?" "I'm a living W" -> "I became a full-time W, I used to do part-time" (three calls, one running joke) | 16 |

## Lessons
- **Check every story with `handoff/tools/is_used.py` before the plan.** Set 5 video 06 (Visa, New Zealand) was the same moment as `dec22_mix2` spec vz. The tool found two more repeats before this set.
- The word times of `cut.py` / whisper can be 0.3 to 1.2 s off on quiet words ("six two", "do I"): look at the loudness curve before the plan is trusted. `handoff/tools/capcheck.py` compares the captions with the finished voice.
- `cuts.leaks` found a scene jump one frame late, so ONE wrong frame (a gallery with full names) stayed in the picture. Fixed: the jump is now counted like the renderers count (`cuts.exact`).
- A scene change inside a piece needs its own camera line. List the changes first, one missing line = a close-up of hair for a second.
- Hook with a fast camera pan = blurry first second. Take the clear moment first ("you're not even six foot") and the pan later.
- Words that three recognisers write in three ways get no caption (Clix "Lando / land on it").
- Zoom galleries show full names: only single tiles, or two tiles without a name.
- Queues that wait for each other with pgrep can match their own command line and wait forever: one script, one after the other.

- **Nico videos have bg songs since 2026-12-25** (wr = "sus" from 0:00, wj = "joyful - chess" from 0:02, 10 to 11 dB under the voice). The "source already has music" note was a guess: measured, the rest of the sound is 15 to 20 dB under the voices. The compilation bleeps its swear words by itself.

## Rejected
- Clix "the Shirley Temple changed my voice": the voice does not change in the recording. Clix lowered rim / 8 months to dunk: used in set 3. Nico senior citizens and vegan / navy: used before.

## Still free
- Nico 2022: book club "lowkey mid" 2:47 to 3:33, "sound smart, you can do it JJ" 41:58 to 43:20, "what is an L?" "Mary would be an L" 37:35. Nico 2023: cryptid number seven 24:47, French / rehab 39:33, RSVP 19:22
- Clix: breathing shot 2:02:43 + 2:09:24, older than LeBron 0:52:13, "how do I look as a player" 2:20:01
- BYB_HOOKS: "it burns" (free box, $1,850), 1 of 1 Gavi in a free box, 1 of 1 LeBron, "fried rice with extra yum yum sauce", "no way he did it!" (Mora 1/1)
- Sydeon: building fail with the pillars 1:29:29
