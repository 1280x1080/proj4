# Trigger map

RULE = seen in 3 or more references. TENTATIVE = fewer. All references are from one editor, so a RULE here means "how this style works", not "how every video works".
Gap = first audible moment minus the visual, in ms. Level = compared with the active voice in the same video. **Use** = what to set in our edits (the user wants SFX under the voice).
Timing, loudness and sound match are measured. The reason behind a sound is always inferred.

| Trigger | Sound | Gap measured | Level measured | Use | Status | Examples |
|---|---|---|---|---|---|---|
| Green flash: a yes, a good answer, a clean result | `ding sfx` | -8 to +14 | -11 to -4 dB | -8 dB | RULE (6) | REF02 28.53 "YES!", REF03 8.67 "green light", REF07 34.80 "new phone", REF08 9.20, REF09 38.87, REF10 44.67 |
| Green flash: a win or money | `kaching-sound-fx` (= the references' success chime, added by the user 2026-12-23) | -30 to +70 | not separable from music | -6 dB | RULE (4) | REF04 21.02 PERFECT, REF07 28.72 "$5000", REF09 34.43 found it, REF12 40.77 TIPS $1,000 |
| Green flash: the other person comes into view for the first time (name tag) | `ding sfx` (user 2026-12-24, 1 video) | 0 | 5 dB under the voice |  |  |  |
| Green flash: a shot goes in, or a money word ("credit") | `kaching-sound-fx` (user 2026-12-24, 1 video). Getting dunked on stays red + fah | 0 | 5 dB under the voice |  |  |  |
| Flash on a happy or hype payoff | MISSING sparkle-payoff. Now: `ding sfx` | -21 to +53 | not separable | -8 dB | RULE (5) | REF02 33.43 WOOO, REF07 37.87 W UNC, REF10 48.23, REF11 49.40, REF12 43.32 GETS HAPPY |
| Yellow flash or glow: that was the joke, odd or surprising | `akward sfx` | -33 to +18 | -14 to -2 dB | -6 dB | RULE (4, 2 more tentative) | REF01 17.00 "SAME size", REF02 2.40 "UNC, BRO!", REF07 1.00, REF12 12.25 and 49.42 |
| Purple flash: hug, handshake, kind line | `rizz sfx` (deep sub hit) | -49 to -12 | +3 to +4 dB | -3 dB | RULE (3) | REF02 20.12 hug, REF07 16.75 handshake, REF10 29.70 "I like it" |
| Red flash: big hook, loss, knockout | MISSING deep-boom. Now: `shock sfx` | -10 to +23 | not separable | -4 dB | RULE (3) | REF01 1.27, REF07 25.37 "my phone fell", REF11 1.48 and 36.18 |
| Red flash: insult or twist | `shock sfx` | +21 to +25 | -12 to -5 dB | -5 dB | TENTATIVE (2) | REF01 22.80, REF08 14.02 |
| Red flash: FAILED | MISSING fail-buzzer. Now: `windows-error-sound` | +7 to +10 | not separable | -6 dB | TENTATIVE (1) | REF04 10.48, 15.95 |
| Slap or smack with the hand, funny | `slap-sound-effect-funny-memes` + PURPLE flash rgb(161, 20, 222), caption word in white (purple on purple is hard to read) | user choice | user choice | -2 dB, before the word, never on it | USER RULE | Sydeon 01 at 18.27 "smack" |
| Hit, kick, slam lands | MISSING impacts. Now: `slap-sound-effect-funny-memes` (funny), `hd-pew` (dry), with `shock sfx` low | -10 to +40 | not separable | -4 dB | RULE (3) | REF03 10.73, REF09 1.07, REF11 18.43 |
| Fast move right before a hit | MISSING fast-whoosh. Now: `swoosh-sound-effects` | +10 | not separable | -8 dB | TENTATIVE (1) | REF11 24.45, 36.18, 42.75 |
| Caption typed letter by letter, action nobody says | `typing 2 sfx` from 3.6 s in the file, as long as letters appear | first key +35 to +52 | -18 to -5 dB | -13 dB | RULE (11) | REF02 9.47, REF04 8.55, REF09 32.03, REF12 26.80 |
| Freeze or b/w + white cut, jump in time or place | `camera flash sfx` | -59 to -31 | -4 to +1 dB | user: +7 dB | RULE (5) | REF01 7.87, REF03 18.40, REF05 26.27, REF07 22.93, REF10 1.83 |
| Softer b/w blink between scenes | MISSING bw-shutter. Now: leave empty or `camera flash sfx` | -17 to -10 | not separable | -8 dB | RULE (3) | REF02 34.87, REF03 9.73, REF09 27.83 |
| Red tint, b/w, white burn into a new place | MISSING film-burn. Now: `swoosh-sound-effects` | starts with the tint, lasts 0.55 s | not separable | -6 dB | RULE (6, 2 more tentative) | REF01 4.98, REF02 10.85, REF05 16.67, REF09 5.03, REF10 12.62, REF11 26.92 |
| Sad or awkward b/w freeze (IGNORED, MEMORIES GONE) | MISSING sad-hit. Now: `akward sfx` | 0 to +30 | not separable | -8 dB | TENTATIVE (2) | REF06 5.28, REF07 30.23 |
| Graphic lands as an object (circle, flag, logo) | `pop_7e9Is8L`, for big logos the same pop at 70 % speed | +4 to +54 | -2 to +4 dB | -6 dB | RULE (3) | REF02 12.37 circle, REF09 42.92 flag, REF11 0.95 logo |
| End card | music gap (0.2 to 1.1 s, measured in 8 videos), then the beat drop on the first frame | 0 to +20 | -1 to +9 dB | music at normal level | RULE (12 with the drop) | every reference, for example REF12 55.83 |
| End card laughs at a loser | drop + `fahhh sfx` | +4 | -5 dB | -6 dB | TENTATIVE (1) | REF01 43.30 "TOP SPEED: 2 MPH" |

## On the word (measured)
The flash and its sound start on the first syllable of the trigger word, about 50 ms before the word start that the transcript gives (transcript times are only exact to about 0.1 s).
Examples: REF01 13.85 "BIG" 13.88, REF02 2.40 "BRO" 2.42, REF02 28.53 "YES" 28.60, REF03 8.67 "GREEN" 8.74, REF07 37.87 "W" 37.86, REF12 49.42 "OH" 49.50. RULE (5).
After the sentence: REF01 1.27 comes 0.4 s after "can I race you?", when the other one reacts. TENTATIVE.

## Density and spacing (measured)
- Per 10 s: middle value 2.4. Calm talk 0.8 (REF05). Fails and tries 4.0 (REF04). Fights 4.9 (REF11). RULE.
- Middle gap between sounds 2.7 s. Under 0.8 s only for typing plus a hit, or a hit plus the fall after it. RULE.
- Same named sound twice in a row: 5 times in 12 videos. Mostly a repeated result: win, win, fail, fail (REF04).
- First 2 s: 8 of 12 videos have a sound, 4 start with only voice or music. First strong hit between 1.0 and 2.4 s in REF01, 02, 07, 09, 10, 11. RULE.

## When silence wins
- Normal cuts: 127 checked in 10 videos, as a group no louder than random moments. A few may hide a quiet sound. RULE (10).
- He makes the sound himself: "boom boom boom" (REF05 12.00), "LET'S GO!" scream (REF12 14.45), "OH!" (REF07 7.63). RULE (3).
- Voice runs over the cut: REF02 25.97, REF04 3.75, REF07 31.78, REF10 6.03. RULE (4).
- Label only (flag under a word, logo beside a word): REF06 4.50, REF07 0.50. TENTATIVE.
- Camera whip-pans inside the footage: REF02 6.90 and 14.10, REF05 18.30 and 23.00. TENTATIVE.
- Music pulled away so the voice is alone: REF03 37.2 to 39.6 "I give up", REF10 36.3 to 48.2 the gift. TENTATIVE.
- Build-up to a bigger hit: REF03 33.30, REF11 50.55 and 52.35. TENTATIVE.

## Where the references disagree
- **Yellow** is awkward when the line is ironic or a surprise, sparkle-payoff when it is pure joy (REF11 49.40, REF12 43.32).
- **Green** is ding for a word (yes, new phone), success-chime for an achievement or money, sparkle-payoff for hype.
- **B/w or white cuts** stay silent about 4 times in 10. Sound: it stands for a jump in time or place and nobody talks over it. Silent: voice runs over it, or it is one of several in a row.
- **Pop-ups** get a pop only when the graphic is the event. A graphic beside a spoken word stays silent.
