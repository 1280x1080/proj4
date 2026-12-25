# Set 7 (user 2026-12-25: "make another set"): 2 BYB, 2 Clix, 1 QuarterJade campaign (Sydeon), 2 Nico

Picked with `campaign-clip-editor` (every story checked with `is_used.py`), rendered with our own renderers. A bg song on every video, Nico too.

| # | Spec | Source | Story (what a stranger sees) | Song |
|---|---|---|---|---|
| 01 | ga (byb) | BYB_HOOKS "thats the goat" | "that's the GOAT!" -> "that's gotta be debut" -> "could be a million dollar sports card" -> "I never thought a blue piece of paper could do this to a grown man" -> Andersson Garcia -> "top two Anderson fans in the world" | Let Me Know on Melodica |
| 02 | mx (byb) | BYB_HOOKS "no way he did it" | "no way you did it!" -> first time viewer: "Viva la Mexico, I'm only buying Mexico for Gilberto Mora" -> "he may go for our guy! rookie!" -> Mora comes out -> "and he did, unbelievable" | One Piece OST from 0.50 |
| 03 | bl (camp) | Clix stream 1:47:27 (ba), 1:56:32 to 1:57:01 (bb) | gold ball = PC, "$3,000 ball" -> two misses, "I'm getting nervous" -> the gold ball sits on the rim and drops -> "free computer for the homie Strawberry, the one shot I made was the one that mattered" | Ts Pmo |
| 04 | ol (camp) | Clix stream 0:52:03 to 0:52:40 (oa), 0:54:06 (B), 0:55:16 (ob) | chat: "Clix is going to get cooked" -> "38?" -> "older than LeBron?" "older" -> "if I get cooked, LeBron can keep going" -> layup -> slow motion of it: "moving like that at 42? I don't know what peptides he's on" | Subway Surfers |
| 05 | build_game (Streamer Half, `make.py`) | Sydeon VOD 1:29:39 to 1:30:46 | "stuck underneath my own stairs" -> "never played build" -> "how do I get out of my building?" -> shoots their own building -> storm -> falls off the pillar -> "wait, this is fun" | Fairy Spring |
| 06 | fr (camp) | Nico c23 39:45 to 40:27 | "are you just here to make trouble?" -> "I'm a giant beginner, how do I say 'Stefan, kiss me' in French?" -> "I'm actually here for rehab" -> "You have been removed" | sus |
| 07 | ro (camp) | Nico c22 42:25 to 43:21 | "try to make sense when you make fun of this" -> "the hyper probability of the retro perspective" -> "I wouldn't be rude if you sounded good" -> "I dropped out three years ago" "I believe it" | Zelda title theme |

## Lessons
- **SFX level: measure it, do not guess.** New tool `handoff/tools/sfxlev.py camp|byb SPEC` renders the sound with and without the sfx and prints how far every sfx is from voice + song. Aim 5 to 8 dB under, camera flash above.
  The same `rel` gave -1 dB in one video and -11 dB in another (it depends on the file and on ducking).
- Two sources in one spec: the word numbers of `fix=` count per source, so they collide ("make" became "STRAWBERRY"). Write the words of one of them by hand.
- The voice is good but the picture is bad (Clix: only his neck in the picture): put the words over a slow motion of the thing he talks about (`olp.mkv` = layup 1.6x slower + his sound).
- Zoom message that is only 0.7 s on screen: freeze it (`fr2.mkv`), put the caption between two lines of its text, cover other people's names.
- Pop-up near a cut: it needs about 1.1 s, else it hangs over the cut. A fast camera pan or a name gallery right after the last word: `hold1`.
- Look at what happens after the last line before the plan is final (Sydeon falls off the pillar 1 s after "how do I get out of the storm").

## Still free (checked)
Nico: RSVP 19:22 (c23), cryptid number seven 24:47 (c23), ghost detector 24:06 (c23), book club "lowkey mid" 2:47 (c22). Clix: breathing / PC shot 2:02:43 + 2:09:24, "how do I look as a player" 2:20:01, "when we were the same age" 1:40:49.
BYB_HOOKS: "it burns" Obi-Wan, 1/1 Gavi, 1/1 LeBron, "extra yum yum sauce", Wemby Friday, Josh Allen "this product is unbelievable", "mind-boggling" double slab.
