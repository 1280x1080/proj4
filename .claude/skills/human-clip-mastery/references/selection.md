# C. Selection: the moment, the clips, the b-roll

## Contents
1. What hits have that flops do not
2. Throw out first
3. Points
4. Pairs decide
5. Choose clips for the story
6. Start and end points
7. B-roll
8. Footage that is already an edited Short

## 1. What hits have that flops do not

46 hits against 34 flops of the same 19 channels (`evidence.md`):

- things go **different than expected**: 76 % against 50 %
- a **second person** answers, reacts or fights back: 65 % against 38 %
- viewers can **judge, take a side or compare themselves**: 41 % against 18 %
- a **list or montage without a climb**: 4 % against 21 %
- a stranger needs **insider knowledge**: 39 % against 62 %
- a **line or picture people repeat**: 80 % against 47 %
- a famous name alone: no difference (22 % against 21 %)

So look for people, not for plays, and for a problem, not for a topic.

## 2. Throw out first

| Reason | Test |
|---|---|
| loud but empty | take the sound away and say what happened. Nothing? Out |
| needs a long explanation | more than 2 facts, or 1 fact nobody says and no title can carry |
| only fun for fans | swap the names. Still interesting? No = out |
| already posted everywhere | search title words on YouTube and `is_used.py` / the used list of the project. A known moment only with a new story, new order, new view. The same bribe moment got 273,000 views, then 32,000, then 50 on the next channels |
| cruel to a real person | pain, looks, a weak target, no laugh after it |
| list or montage without a climb | "looks at items", "reads names", "opens packs": only the one real reaction may stay |
| breaks a campaign rule | read the brief again |
| would twist what they meant | WOULD THEY SIGN IT = no |

## 3. Points

`python3 S/scripts/pick.py new candidates.json`, at least 10 candidates (short footage: all of them, with the reason in `short_footage`). 0, 1 or 2 points for turn, person, judge, stranger, payoff (count double), stake, line, face, start, secret, fresh. `pick.py table` sorts them and lists what is missing.

Points are a filter. Everything tends to look like 8 of 10. That is why pairs decide.

## 4. Pairs decide

`pick.py duels` makes all 10 pairs of the best 5. For each pair:

1. Read A, then B: **which one would I send to one certain friend, and with which words?**
2. Read B, then A: same question. Another answer = tie.
3. One reader who has seen both orders mostly repeats the first answer. For a choice that matters: `blind.py contest OUT work/a 12 31 work/b 40 58` and **two fresh helpers, one order each**. In our own test they agreed 2:0 where the points were a tie. Read their answer 4 (biggest weakness of the winner) and fix exactly that in the plan: in our test the later viewers got stuck on the same two things.
4. Unsure? The better **ending** wins. An edit can build a hook for a great payoff, but no edit can invent a payoff.

`pick.py result` gives the winner. The pair winner beats the points. Several videos wanted: take different payoff types, never three times the same laugh.

Nothing passes? Say so, offer the best one with its weakness. Never pad a weak moment.

## 5. Choose clips for the story

- Write the beats first (story.md), then look for the clip that pushes each beat. A clip that does not move the story goes out, also when it is funny.
- Same person, same room, other minute is allowed when it is true and the viewer can see the jump (camera flash, label).
- The loser, the victim or the friend belongs in the picture when it lands. Hits cut to a reaction face 17 times, flops 2 times.

## 6. Start and end points

Test at least 3 starts and 3 ends for the hook and the payoff (`look.py work/<slug> 40 47 --step 0.2`):

- **Start** on the first sound or movement that matters. Not on a breath, "so", "yeah", a camera that still moves, or half a gesture. The last normal sentence before it gets strange is a good start too.
- **End** right after the peak of the reaction: open mouth, turned head, last word, somebody leaving. Hits up to 30 s end 2.4 s after the payoff, flops 4.1 s.
- Edges stay in natural gaps of the talk (`|w12` in story.md). `cut.py` or the project's clean-cuts script sets the exact time.
- Compare the last frames like thumbnails and stop on the best face.

## 7. B-roll

Most hits have none (30 of 46). Use it when a stranger can not picture a name or a thing.

**One job each:**

| Job | Example from a hit |
|---|---|
| show what is said | photo of the comedian exactly on his name, 1.9 s |
| prove it | sale page on "two hundred and forty four thousand", old TV clip on "20 years ago" |
| joke by contrast | meme face on the wrong name, 0.6 s |
| hide a cut | the other face while a pause is taken out |

**Rules:** lands on the exact word, 0.5 to 2 s, never over the reaction or the payoff, never for plain words ("money", "car", "happy"). Nothing fits = none.

**Order of sources:** same footage, the user's Drive (`catalog.py`), free libraries, then short public clips. Write link and creator into the story file (`broll: link, credit`). BYB: no streamer clips, only the project's own resources.

## 8. Footage that is already an edited Short

Company hooks, campaign example clips and old uploads are often cut already. Then:

- **Find the real order first.** Reactions are moved to the front, lines are repeated, the same shout comes three times. Write down what really happened when, so the story stays true.
- **Their title is a fact source, not our title.** "Just hit a 5-figure card" gives the price. Our title takes another side (the viewer who skipped the spot).
- **Burned-in text:** crop it away, or use the seconds without it. Never put our caption over their caption.
- **Their hook is used up.** The same first second as the posted clip looks like a re-upload. Take another line or another face as the opening.
- **Their hidden frames are gold:** a blur, a black bar or a censored card shows exactly what they think the payoff is.
- Nothing new to add (another order, a missing fact, another point of view)? Out.
