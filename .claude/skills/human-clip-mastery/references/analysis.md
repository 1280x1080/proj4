# A. Analysis: understand everything first

AI edits fail here, not in the cutting: the moment was picked from a transcript by something that did not get the joke. Everything in this file has one goal: before a clip is touched, you can explain it to somebody who was not there.

## Contents
1. Go through the whole source
2. What the signals mean
3. Traps of an editor who reads instead of watching
4. The context card
5. Looking things up
6. Fair to the people

## 1. Go through the whole source

```bash
python3 S/scripts/analyze.py FOOTAGE --out work        # words with times, who talks, sounds, sheets, story.md
python3 S/scripts/scan.py work/<slug>                  # signals.md + a picture every 2 s and at every scene change
```

- Read every `story.md` to the end, then every sheet. Physical comedy, faces and signs in the background exist only in the pictures.
- Write a note for every payoff while reading. No scores yet. First good thing wins = the best thing is missed.
- Long recordings (over 20 min): sound first (`yt-dlp -f bestaudio` or the project's own tool), read all parts of the transcript, then get only the minutes around the notes in full quality and scan those with `--every 1`.
- Unclear line, name or slang: `python3 S/scripts/look.py work/<slug> --hear 32 36` listens in several ways. Never build a hook on a word marked (?).

## 2. What the signals mean

They show where to look. They never decide. In our count, loud reactions without a story were flops ("reaction to something": 3 hits, 7 flops).

| Signal in signals.md | Look for |
|---|---|
| LAUGH | the line right before it. Who laughs: the person who said it (weak) or the others (strong)? |
| YELL, VOLUME JUMP | what they saw. If the viewer can't see it too, it is noise |
| SUDDEN SILENCE | somebody said something nobody expected. Often the best comedy, and never in a "loudest moments" list |
| QUESTION LEFT HANGING | the person does not want to answer. Watch the face |
| SHORT LINE, THEN LAUGH | a comeback. Take the line before it too |
| BIG TALK | "watch this", "I got this". Go forward in the footage: did it go wrong? |
| NUMBER | prices, scores, bets. Viewers compare numbers with their own life (200 fps, 39 years old, 1,000 dollars) |
| FAST TALK | nervous or excited. Why? |

At least 3 candidates must come from outside the loud list.

## 3. Traps of an editor who reads instead of watching

| Trap | Counter-move |
|---|---|
| The line is clever as text but said with a dead face | Look at the pictures of that second (`look.py`). Judge face and voice |
| Loud = good | See above |
| Topic = clip ("they talk about money") | Something must turn. No turn, no clip |
| "I read the whole story, so it is clear" | The viewer has read nothing. Fill in STRANGER on the card |
| A side joke is sold as the main story | Read 45 s before and after. An AI tool once turned a joke about aliens into "episode on human trafficking" (editors source 35) |
| A joke is taken for a serious line, or the other way round | TONE on the card, with the proof (face, laugh, voice) |

## 4. The context card

One card for each serious candidate (at least the best 5). The program fills in the words 45 s before, inside and after, the sounds and the cuts. You fill in the rest.

```bash
python3 S/scripts/card.py new work/<slug> 72.0 101.5 --id C3
python3 S/scripts/card.py check cards/C3.md            # refuses empty lines and "it is funny"
```

| Line | What it must say |
|---|---|
| WHO | relation of the people: couple, rivals, host and guest, father and son. A relation beats a name (hits with a close relation: 20 %, flops 9 %) |
| WANTS | what the main person wants or believes right before |
| CAUSE | what started it, and where that is seen |
| REACTING TO | the thing itself. Must be visible or said in the clip |
| TONE | joking, angry, sarcastic, and how you can tell |
| BACKGROUND | people, screens, signs, music, chat. The face of the person behind them can be the best part |
| REFERENCES | every meme, song, game, brand, person: what it is, with the link you read |
| AFTER | the minute after it. If it changes the meaning, it must stay in or the clip is not fair |
| STRANGER | what nobody outside knows, and how we tell it: picture, title, one line |
| RETELL | "There is this video where ... and then ..." |
| WHY FUN | one real sentence |
| WOULD THEY SIGN IT | would the person say "yes, that is what I meant"? |

**If WHY FUN does not come in one sentence: research more or drop the clip.**

Good WHY FUN sentences, from hits: "He pays the referee and still gets destroyed." "She asks him a question where every answer is wrong." "The viewer knows it is a prank and he thinks she is possessed."

## 5. Looking things up

- Names, memes, songs, games, slang: one quick web search each. Write down what it is and the link. Marked "guess" when nothing confirms it.
- A famous name must be proven on screen. A clip that claimed a singer was in the game never showed it, the only comment said it was somebody else (0.18 times the usual views).
- Numbers and prices: only what is said or shown.

## 6. Fair to the people

- Never join halves of two sentences, never put an answer under another question, never use a laugh from another moment as the reaction.
- Never cut out "not", "if", "joking", or the condition that changes the meaning.
- Fails: fine when the person did it to himself, was bragging, or laughs after. Not fine: pain, panic, real anger, looks, a weak person as target (science sources 52, 53, 55 to 57).
- Viewers judge a roast like the person who gets it. Keep the laugh or the hug that shows they are friends (science 53, 54).
