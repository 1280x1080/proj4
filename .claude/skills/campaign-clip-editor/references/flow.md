# Building the flow: hook, hold, pay off

You have a payoff. Now order the pieces so a stranger can't leave before it.

## Contents
1. The contract
2. The clock
3. Where to start
4. The middle: but / so
5. The context ledger
6. Which pauses to keep
7. The payoff and the last frame
8. Likes, comments, shares
9. Reordering without lying
10. Two worked examples

## 1. The contract

Write these three lines before anything else. They must be about **the same thing**.

```
Hook asks:     What did he do that was so dumb?
Middle delays: He really is going to do it.
Payoff answers: He falls through the table.
```

If the payoff answers a different question than the hook asked, viewers feel cheated and leave no like. This is the most common reason a well-cut clip fails.

## 2. The clock

People decide in about a second, and again a few seconds later. Plan for it.

| Time | Viewer thinks | Give them |
|---|---|---|
| 0.0 to 1.2 s | "What is this?" | Something already happening, a face or an action, the strongest true line. Title readable at once. No greeting, no logo, no fade-in |
| 1.2 to 5 s | "Is this for me?" | Who wants what, or what went wrong. The question is now clear |
| 5 to 8 s | "I get it. Do I stay?" | **The second hook.** Something new: it gets worse, someone answers, a number, a face. Most edits have nothing here, and this is where they bleed |
| Middle | "Where is this going?" | Every 2 to 4 s one new piece: a turn, a reaction, a closer look. Each raises the stakes |
| Just before the payoff | leans in | Slow down for a beat. Don't rush the best line |
| Payoff | reacts | The full moment, nothing covering the voice or face |
| +0.5 to 1.5 s | laughs with them | The reaction, cut at its peak |
| End | swipes, or watches again | Hard stop. No outro |

Length: as short as the story allows. One joke 8 to 20 s. A small story 20 to 40 s. Longer only when the brief asks for it or the story keeps turning. Cutting a good 24 s clip to 15 s by removing the setup makes it worse, not tighter.

## 3. Where to start

Try the openings in this order. Take the first one that is true, needs no explanation and points at the payoff.

1. **Start late.** Open on the strongest line that is already near the payoff and let the story run forward. No tricks, feels human. This is the default.
2. **The contradiction.** Open on the confident claim that is about to be proven wrong ("I never lose this"). The title does not reveal the fall.
3. **The question.** Open on a question somebody really asks and the clip answers.
4. **The stakes.** Open on the bet, the rule, the price, the dare.
5. **The teaser.** Show 1 to 2.5 s of the peak, then go back to the start. Use it when the peak is visual or loud and the honest beginning is slow. Rules:
   - It shows **that** something happened, never **how it ends**. Cut it before the answer.
   - The same moment comes back in full at the payoff, with more than the teaser showed.
   - No rewind sound, no "earlier that day", no VHS effect. A plain cut, or the project's own transition.
   - Check the project's style first. Card-break and STREAMER HALF style edits open this way. The user has **banned flash-forward intros in DeagzGaming edits** because they feel AI-made.
   - Never use it to hide that the real first line is weak. Then the clip starts in the wrong place.

**Kill these openings:** "so", "yeah", "okay guys", names being introduced, someone breathing in, a reply to something unheard, a wide shot where nothing moves, a loading screen.

**The title** says what the picture can't: who, or what is at stake. It creates the question and never answers it. It must be true.
Weak: "Funny moment", "Wait for it", "Bro was not expecting this". Strong: "He bet his chair on this match".

Write 3 different openings on paper (different first line, not different wording), then choose. When the user wants options, render the top 2 with the same body.

## 4. The middle: but / so

Read your beats aloud and join them with a word. If the word is **"but"** or **"so"**, the story moves. If it is **"and then"**, one of the two beats is dead weight.

> He pulls the card **so** he loses his mind **so** he says he wants to break something **but** he means his own nose **so** he falls on the table **but** the table breaks.

Then make it climb: each beat is bigger, stranger or closer than the one before. If beat 4 is weaker than beat 3, cut it or move it earlier.

What to remove, in this order:
1. Anything before the first line that matters.
2. Second and third versions of the same point. Keep the best-delivered one. (Keep three only when the repetition is the joke.)
3. Answers to questions you cut.
4. Side remarks, names nobody needs, "like", "you know", false starts.
5. Reactions that don't add a new feeling.
6. Dead pauses.

What you must not remove:
- The line that makes the payoff make sense.
- The question, if the answer stays. The answer, if the question stays.
- The other person's face when they get it.

## 5. The context ledger

Before cutting, fill this for every beat. It catches "confusing" before the user does.

| Beat | Viewer must already know | Do they? From where? | New thing this beat gives |
|---|---|---|---|
| 1 hook | nothing | yes | someone falls through a table |
| 2 pull | that a card matters | title: "pulled a Steph Curry auto" | the card |
| ... | | | |

- "Do they?" is **no** anywhere: add a line, a caption or a title word, or move the beat.
- "New thing" is empty: delete the beat.
- A pronoun ("he", "that", "it") must point to something already seen or said **in the clip**.
- After reordering, check time words too: "again", "still", "that's why", "see?" break when their first half is gone.

## 6. Which pauses to keep

Silence is not the same as dead air. In the user's own finished clips, talking fills only 40 to 90 % of the time. The rest is faces, reveals and action.

| Pause | Do |
|---|---|
| Breath, search for a word, waiting | Cut to about 0.1 to 0.3 s (cut.py does this) |
| Right **before** the surprising line | Keep 0.4 to 1.0 s with `keep_pause`. Good comedians pause longer before the surprise, and flattening it costs the laugh |
| Right **after** a dumb or shocking line | Keep 0.4 to 0.8 s. The awkward beat is the joke |
| Reveal: card turning, result loading | Keep the last 1 to 2 s, drop the slow part before it |
| Laughter, falling, dancing, a stare | That is content. Keep it while it grows, cut when it repeats |

Rhythm comes from contrast: quick, quick, quick, **hold**. If every gap is the same length it sounds like a machine edited it.

## 7. The payoff and the last frame

- Put it in the last quarter.
- Nothing on top of it: no sound effect on the key word, no caption that shows the punchline before it is spoken (the renderer reveals words as they are said).
- One accent at most: a punch-in, or one sound right after the line.
- Then the reaction, then stop at its peak. If you catch yourself keeping "a bit more so it breathes", you are late.

Endings, best first:
1. **On the peak** of the laugh, scream or stare. Hard cut.
2. **A button:** one extra short line that tops the payoff ("I feel like Ron Holland").
3. **A loop:** the last frame or line leads into the first. Only when it happens naturally.
4. **An open question** the comments will answer.
5. The project's end card, if its style has one, cut short.

Never: fade to black, "follow for more", a summary, the conversation moving on to something else.

Choose the last frame like a thumbnail. Look at the final two seconds in small steps (`look.py work/<source> 41 45 --step 0.17`), find the frame where the face is at its best, and stop there with `"until": 43.3`, before he turns away or the laugh fades.

## 8. Likes, comments, shares

They come from the story, not from asking.

- **Like:** the payoff was worth it. So protect the payoff.
- **Share:** the viewer thinks of a person. The title or behaviour should describe somebody everyone knows ("the friend who says he's fine").
- **Comment:** leave exactly **one** thing open, already in the footage:
  - a side to pick (was he right?)
  - a line to quote
  - something to correct or explain (never plant a false fact for this)
  - "what would you do"

Write in `picks.md` the comment you expect. If you can't imagine one, the clip has no comment trigger; note that honestly. A pinned comment with one specific question helps more than on-screen begging.

## 9. Reordering without lying

You may start late, tease, drop lines, and tighten. You may not make people say or feel something they didn't.

| Fine | Not fine |
|---|---|
| Moving the strongest line to the front, then showing it again in place | Joining halves of two sentences into a new sentence |
| Dropping rambling between a question and its answer | Putting an answer under a different question |
| Cutting to the listener's real reaction from the same moment | Using a laugh from minute 40 as the reaction to a line in minute 5 |
| Removing a side topic | Removing "not", "joking", "if" or the condition that changes the meaning |
| A title that teases | A title that claims something the clip doesn't show |

Reason one: campaigns reject it ("don't put words in her mouth"). Reason two: people who know the original call it out, and that becomes the comment section.

## 10. Two worked examples

**Physical comedy, few words** (card break, 45 s down to about 22 s). Title: "What ONE Steph Curry card does to a grown man 😭", gone before he says his plan

| Beat | Footage | Joined by | Why it is there |
|---|---|---|---|
| Teaser 1.1 s | He is already tipping face-first onto a table in frame one. Out as the table bends | | Impossible to ignore, no words needed, ending not shown |
| Pull 3.7 s | Card in the hand, "at the buzzer", then the text on the card: Stephen Curry | so | Starts the cause. The picture carries the name, nobody has to say it |
| Shock 4 s | "No way!" "That's not possible" "That can't be real life!" | so | Three short lines that climb. Two more of the same were cut |
| Idea 4 s | "I think I'm gonna go hands behind the back. I wanna break my nose." | but | The turn. He says the dumb plan out loud. **Do not trim this line** |
| Fall 4.5 s | Full fall, table collapses, he lies still | so | The payoff, more than the teaser showed. The stillness is funny: hold it |
| Regret 1.6 s | "That wasn't a good idea." | | Reaction |
| Button 2.5 s | "I feel like Ron Holland", laughing into the lens | | Out on the laughing face. Half a second later he turns away: that half second is cut |

Cut on purpose: the "I'm a buyer" run (needs card-market knowledge), the hot sauce joke (needs the username), walking around.

**Streamer talking, no action** (game call, 24 s)

> "Hey Lucy, I mean, hey baby, how you doing?" / "Wait, no no no, don't hang out" / "I just wanted to hear your beautiful voice" / "Not hurt my feelings?" / "Not hurt your feelings? No. Come down and I'll give you a kiss... I'll buy you Pokemon cards" / "I don't need you to buy me anything" / "That's good, because I just spent all my money giving the chat GTA. I have no money left."

- Starts on the slip ("Lucy, I mean, baby"), so frame one has a mistake and a question.
- The offers climb: kiss, smooch, Pokemon cards. That is the escalation, keep all three.
- "I don't need you to buy me anything" is the straight line that sets up the punch. Losing it kills the ending.
- The payoff is the last line. Hold about half a second before it, cut right after "left".
