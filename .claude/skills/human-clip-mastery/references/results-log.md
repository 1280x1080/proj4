# Results log: real numbers beat every rule in this skill

`results.csv` (in the project, not in the skill folder when the skill is read-only) has one row per finished video.

```bash
python3 S/scripts/results.py add results.csv story.json --video "03 - name" --channel mychannel
python3 S/scripts/results.py stats results.csv "03 - name" --views 12000 --stayed 71 --viewed 88 --likes 300 --comments 12
python3 S/scripts/results.py report results.csv
```

When the user shares numbers (screenshot or text): fill them in, run the report, compare with the plan:

| Numbers say | Then the plan was wrong here | Change |
|---|---|---|
| stayed to watch under 60 % | first frame, first line or the moment itself | choose another opening pattern, look at the pair duels again |
| stayed over 70 %, viewed under 70 % | a hole in the middle or a late ending | read the curve for the exact second, compare with the 3 swipe spots of the plan |
| viewed over 95 %, few views | moment is fine, too small a topic or a known clip | other moment type, new angle |
| comments quote another line than planned | we did not see what was funny | write the line down, use it as the hook next time |
| comments ask "what happened?" | context missing | STRANGER line on the card was wrong |

Rules change only inside the same channel, with at least 10 videos with numbers, and at least 3 videos on each side. Before that: write it down as "watching".

## Mistakes that became rules

| Date | Mistake | Rule |
|---|---|---|
| 2026-12-24 | words chopped, cut 0.00 to 0.08 s after the last word | 0.25 s after the measured end of the word (`clean-cuts`) |
| 2026-12-24 | 4 to 10 frames of a wrong scene before a cut | check the frame on both sides of every cut |
| 2026-12-25 | same moment used twice | search the used list before planning |
| 2026-12-26 | a finished video peaked at +0.7 dB | check peak before sending, `verify.py` refuses over -0.8 dB |
| 2026-12-27 | the list of free clips was written from memory, one of them was already used in an older video | run the used-check on the WORDS of every source file before choosing, never trust a list |
| 2026-12-27 | test video round 1: "what did that spot sell for?" stayed in, never answered, both viewers got stuck on it | a question in the video needs its answer in the video |
| 2026-12-27 | test video round 2: three seconds of screaming, viewer wanted to leave | one new fact every 2 to 3 s (label, number, face), also under a reaction |
| 2026-12-27 | test video round 3: the prize was only teased, viewer just waited | give the size of the prize as a number before the reveal, keep the name for the reveal |
| 2026-12-27 | somebody talked under the product shot and nobody had planned it | `verify.py` now lists talking that is not in the plan |
| 2026-12-27 | song 22 dB under the voice, silent for 10 s, only seen in the measurement | measure voice and song per second before the render, level a song with quiet parts first |
| 2026-12-27 | "works on mute" was 93 % when the judge knew the views and 48 to 76 % when he did not | judge blind: pairs in both orders, fresh helpers, no names in the pack |

## Rules that are being watched

| Since | Guess | Test |
|---|---|---|
| 2026-12-27 | bribe, trap question and "viewer knows the secret" stories do better than reactions | shape column after 10 videos |
| 2026-12-27 | videos that end within 2.5 s after the payoff are watched further | payoff_s and viewed_pct |
