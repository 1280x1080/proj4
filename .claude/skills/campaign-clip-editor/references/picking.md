# Picking the clip

Most weak edits are lost here, not in the cutting. A strong moment survives a plain edit. A weak moment cannot be rescued by zooms.

## Contents
1. How editors that read transcripts go wrong
2. Step one: hunt payoffs, not topics
3. Step two: walk back, walk forward
4. The candidate card
5. Three gates
6. Head-to-head final
7. What looks good on paper and dies in the feed

## 1. How editors that read transcripts go wrong

You are at risk of all of these. Each has a counter-move.

| Trap | What it looks like | Counter-move |
|---|---|---|
| Reading, not watching | Picks the line that is clever as text, delivered flat with a dead face | `look.py` on every finalist. Judge the face and the voice |
| Loud = good | Picks screams. Misses the deadpan line that made the room go quiet | At least 3 candidates must come from outside the "loudest reactions" list. Punchlines are usually spoken lower and slower than the setup, not louder |
| First good thing wins | Everything comes from the first 10 minutes | Log candidates for the whole footage before scoring any. For long recordings: one candidate per ~10 minutes, or write "nothing here" |
| Topic over moment | "They talk about money" | A topic is not a clip. Something must happen: a turn, a reveal, a fail, a comeback |
| Everybody scores 8/10 | All candidates look great | Write the strongest reason a stranger swipes away, for each. Then compare in pairs |
| Insider blindness | You read the whole story, so it makes sense to you | The viewer has read nothing. See the stranger gate |

## 2. Step one: hunt payoffs, not topics

A payoff is the moment a viewer would describe to a friend. Go through every `story.md` line by line and every sheet, and list payoffs only. Ignore setups for now.

**The retell test:** finish this in one sentence, with no names or lore needed: *"There's this video where ___ and then ___."*
No second half, no clip.

| Payoff | Where it hides in the story sheet | Typical clue |
|---|---|---|
| Fail / plan backfires | A confident line, then a crash, silence or laugh | "watch this", "I got this", then `impact`, `yell`, `laugh` |
| Reveal | Suspense, then a burst | Card flip, result, price, who walked in |
| Comeback / roast | Someone else's line, short reply, laugh | A 1 to 6 word line right before `laugh` |
| Absurd line said seriously | Quiet, no reaction at first | Deadpan. Often followed by a pause, then "what?" |
| Status flip | Weak person beats strong one, famous person not recognised | "who are you?" to a star |
| Caught / exposed | Denial, then proof | "I never said that", chat, a screen |
| Honest or shocking statement | Room goes still | Long pause after the line, "bro", "wait" |
| Physical comedy | Few or no words | Movement plus `impact`. Only visible on the sheets |
| Skill or luck | Near-miss, near-miss, hit | Crowd noise |
| Awkward | Silence that lasts | "... 2.4s no talking" after a question |
| Wholesome turn | Joke tone suddenly sincere | Voice drops, a thank you, a hug |

Also listen for **what the people themselves react to**. If the room turns its head, laughs or repeats a line, that is a better signal than your own taste.

## 3. Step two: walk back, walk forward

For each payoff:

**Back.** What must a stranger know for this to land? Write the facts as a short list. For each fact, choose the cheapest carrier, in this order:
1. The picture already shows it.
2. The title text can say it in a few words. A title can replace ten seconds of setup.
3. One spoken line says it.

If it needs more than 2 spoken facts, it is a hard clip. If it needs a fact that nobody says and a title can't carry, drop it.

**Forward.** Follow the reaction until it peaks, then stop. Reactions sell payoffs. A great line with the camera on the wrong person is worth half.

The clip lives between "earliest needed fact" and "peak of the reaction". Everything else is a candidate for the bin.

## 4. The candidate card

Write one per serious candidate into `picks.md` (this is what the user sees as "why this clip"):

```
C3  jason_vod  1:12:40-1:14:05
Retell:      He bets his chair on the match, loses in four seconds, and has to stand for the rest of the stream.
Payoff:      w8841-w8850 "...that did not just happen" + falls to his knees (1:13:52)
Needs:       the bet (one line, w8790-w8801)
Hook:        "If I lose this I'm throwing my chair out the window" (true, said on camera, opens the question)
First frame: face in the lens, chair already in his hands
Comments:    people will argue whether he should have kept his word
Swipe risk:  four seconds of loading screen before the match, must go
Brief:       ok (creator on screen, no banned topic)
```

Every line needs evidence: a word range or a time you have looked at. If you can't fill "First frame" you haven't looked yet.

## 5. Three gates

Fail one, drop the clip, whatever else is good about it.

1. **Payoff gate.** You can point to the exact second it pays off, and it is visible or audible without explanation.
2. **Stranger gate.** Someone who has never heard of these people gets it, and would still care if the names were swapped. Fame can be a bonus, never the whole reason. (Exception: the brief sells the famous person. Then their name goes in the title and their face in frame one.)
3. **Brief gate.** Nothing in it breaks a campaign rule, needs footage that isn't approved, or makes a creator or brand look bad when the brief forbids it. A clip that goes viral and gets rejected earns nothing.

If the project has its own scoring sheets (for example `analysis/FUNNY_RUBRIC.md` with a pass mark of 22/30 and `analysis/VISUAL_RUBRIC.md` with 20/30), candidates must pass those too. Rubrics are filters. They do not choose the winner.

## 6. Head-to-head final

Scores drift upward and bunch together. Pairs don't. Take the best 4 to 6 and compare two at a time, for these questions only:

1. Which **ending** is stronger? (counts double)
2. Which one would I **send to one specific friend**, and with what message?
3. Which one starts closer to its best line? (less setup to survive)
4. Which first frame stops a thumb with the sound off?
5. Which one will strangers **argue or joke about** in the comments?

Do each pair a second time with the order swapped. If the answer flips, it was a tie: take the one with the better ending. Endings weigh double because an edit can build a hook for a great payoff, but no edit can invent a payoff.

Take the winner. If the user asked for several clips, also spread them: different moments, different payoff types, not three versions of the same laugh.

**If nothing passes the gates, say so.** Offer the closest one with the honest reason it is weak, and what footage would fix it. Never pad a weak moment to fill an order without telling the user.

## 7. What looks good on paper and dies in the feed

- Two people agreeing with each other.
- Long stories where the good part is only told, not seen.
- Inside jokes, unless the title explains them in five words.
- Someone announcing they are about to be funny.
- Hype with no result ("this is going to be crazy").
- Reactions to something the viewer can't see.
- Advice and opinions with no stakes, unless they are truly outrageous or someone pushes back.
- A clip whose best line is in second 2 and nothing after it beats it.
- Moments every other clipper has already posted. If the folder holds pre-cut clips, prefer a moment that is not among them.
