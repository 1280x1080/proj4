---
name: user-edit-style
description: Use on EVERY video edit and every batch, before the plan, before the render and when the user comments on videos. Holds how THIS user edits, learned from their own comments on our videos (every comment logged word for word, turned into rules with counts). Use it to choose cuts, flashes, sounds, songs, titles and b-roll the way they would, to check a batch before it is sent, to send the comment form with every batch, and to log new comments.
---

# How the user edits

The comments are not corrections, they are the user showing HOW they would edit. Log: `references/comment-log.csv` (their words, shortened, typos kept). Newest comment wins over an older one.
Style specs stay in `styles/`, b-roll details in `b-roll-mastery`. If something here and CLAUDE.md disagree, the newer date wins.

## How they think (in this order)
1. **Every second has to entertain.** A pause, a repeated line, off-topic talk or a weak reaction goes out, even if the video gets shorter than 15 s (their own cut of two videos came out at 7 and 8 s). Tell them the length, do not fill it up again.
2. **The story decides the effect, not the word.** Ask at every beat: who is winning right now? Winning = green + a happy sound. Losing, hit, threatened, betrayed = red + boom + fah. "He got the time and it was the first one, so it is currently the shortest" = green, although he loses later.
3. **Hit, reaction, next.** The attack comes directly after the innocent line, then the face of the victim, then the answer. No air in between.
4. **The picture shows the thing that is being said**, on that word.
5. **The last word belongs to the winner**, then the video is over.
6. **Titles sound like a friend in the comments**, not like a description.

## The rules (`python3 scripts/comments.py count` shows how often each one came)
| | Rule | How |
|---|---|---|
| K1 | **Cut directly, no pauses** | also inside one sentence, also suspense pauses. "can you go get my / thing first / my phone over there" = 3 clips, no air |
| K2 | **Each line once, end on the punchline** | a repeated line stays one time. After the last word at most the tail of the boom |
| K3 | **Words complete, context clear** | the last word is heard until its very end, THEN the cut. Said many times, our worst mistake: the script measures every cut and refuses (`cuts` in the style script). "No pauses" never means "cut the word". A stranger knows what is going on |
| K4 | **Camera flash only on a change** | new place, new topic, hook into the main video. Same talk = plain cut |
| H1 | **Hook = people reacting** | never the plain screen. The crowd WATCHING the screen is fine |
| H2 | **Riser under the hook, camera flash at its end** | when the hook is a preview and then the story starts |
| M1 | **Somebody must talk** | silent clips are only b-roll |
| M2 | **Weak part out, louder part in** | off-topic talk (student loans) and a small celebration get replaced, not shortened |
| M3 | **Flow: strongest moment, who and why, it goes wrong, worse** | one sentence why it is funny, mostly an irony: the waiter destroys him, he rigged it and still lost |
| M4 | **New story from known moments** | combine scenes of the same day in a new order |
| M5 | **15 to 25 s of the best parts** | campaign rules first. Shorter only when K1 and K2 make it shorter |
| R1 | **Ranking = list on the left, middle of the height, BIG** | number + 1 to 3 words with a highlight, own colour per number, others 30 %. The people stand on the right side of the picture, so the list covers nothing |
| C1 | **Captions = exactly what is said, all of it** | never typed words, screamed words too. Check with two speech models |
| C2 | **Caption look** | lowercase, no punctuation, one word, centre of the square, same height, never red |
| F1 | **Red flash + boom + fah on a hit** | dunk, blast, threat, betrayal, diss. On the frame it lands, a diss on its last word. Boom alone for a small one ("cut the sack", she points) |
| F2 | **Green flash + happy sound on good news** | money, a point = kaching. Entrance of the big character, a yes, first best time = ding / correct. Love, flirt = rizz |
| F6 | **Shock sound on something crazy** | "about to give birth", "deliver her own baby": `shock sfx` + flash on the wild word |
| F4 | **Riser into the big moment** | ends exactly on the first frame of the flash, red or green |
| F5 | **Cut and zoom on the face when he loses** | same frame as the red flash, the viewer must laugh at him |
| S1 | **Every sound must be heard** | boom at voice level, camera flash and opening sound louder. Flash without sound or sound without flash does not exist |
| S2 | **Meme song on everything** | see "Songs" |
| S3 | **Opening sound fits the mood** | ding = happy, hype. Awkward = fail, weird |
| B1 | **B-roll shows exactly the thing of the sentence** | "she's going to love it" = girl with the doll. "our children were born" = a child. "she always blasts me" = grandma blasting him. Said twice = two DIFFERENT clips. Explaining something: 1.5 s or longer |
| S4 | **Only one song at a time** | the source has its own music: take it out first (`handoff/tools/sepv.py`), then our song |
| B2 | **Move good b-roll, do not delete it** | wrong word = find the line where it fits |
| T1 | **Title voice** | see "Titles" |
| T2 | **Title look** | one line, two only for context that hooks. 1 to 3 bright words. iOS emoji close to the last word |
| P1 | **1 or 2 aggressive pop-ups** | reaction pictures, only if the campaign allows foreign pictures |
| D2 | **A set = 3 videos per running campaign** | Modo + doll = 3 + 3 (XSHOT paused 2027-01-01). Footage nearly used up is no reason for fewer: new format, and tell them |
| D1 | **One change = the whole batch again** | the user changes something in one video: send ALL videos of that batch again, in order, with all titles and descriptions, so the newest set is in one place |
| L1 | **Crisp and colourful** | saturation +40 %, sharpen 130 % |

Dead: purple flash, smack / slap sound on hits, red captions, Night View on 1:1, 0.25 s of air before a cut inside the same talk.

## Songs they chose
| Song | Where |
|---|---|
| **Ts Pmo** | fails, chaos, rage, grandma: their first choice (5 videos: both Sydeon, Clix 02, popcorn, grandma 1v1) |
| **One Piece OST, Mother Sea** | sad-funny: dad and the doll, betrayed by a friend (2 times) |
| meme song of the folder | Modo Rips, Nico |

**Black bar styles: only the songs that are in the Drive folder MEME BGSONGS now** (said 2027-01-01, updated 2027-01-02: 4 songs, Ts Pmo, One Piece, kai suspense, Say Goodbye; Zelda, dexter, melodica out; list in `styles/black_bars_meme/STYLE.md`), the script refuses others.
Suspense music was tried once and taken out again. Campaign bans phonk / brainrot: Ts Pmo only as a second version, tell them.

## Titles
| We wrote | They changed it to |
|---|---|
| Grandma's XSHOT phone trick 😭 | Grandma gotta chill 😭🙏 |
| Grandma is TOO competitive with XSHOT 😭 | Grandma wanted to 1v1 IRL 😭🙏 |
| Fastest one KEEPS the XSHOT blaster 👀 | Watch who you call your homie 😭🥀 |
| (own title) | Clix rigged the game and still got COOKED 😭🙏 |
| Rules don't apply to grandma 😭🙏 | Did Grandma deserve that? 😭🙏 |
| Maybe later means NOW to grandma 😭🙏 | Grandma needs to chill 😭🙏 |
| Bro thought he had a chance 😭🙏 | Bro underestimated grandma so she pulled this 😭🙏 |
| Girls day was just an EXCUSE 😭🙏 | No way they have these at stores 😭🥀 |
Pattern: 4 to 9 words. A person + slang (gotta, IRL, 1v1, homie, cooked) or the lesson of the story. It judges, it does not describe. No product name (put a name the campaign wants into `tag`). Ends with TWO emojis: 😭🙏 funny fail, 😭🥀 betrayal.
Before the render write 3 titles like this and take the one a friend would comment.

## Before a batch is sent: be the user
Watch every video and write down the comments they would make. Fix those first. Ask for each one:
- [ ] Is there any second without a word, a hit or a reaction? Cut it (K1, M2)
- [ ] Does a line come twice? Does anything follow the last punchline? (K2)
- [ ] Every result has a colour that fits who is winning, and its sound (F1, F2)? Any purple or smack left?
- [ ] Can the boom be heard over the voices, also in a screaming room (S1)?
- [ ] Every spoken word captioned, nothing else (C1)?
- [ ] Does each b-roll show the exact thing of its sentence (B1)?
- [ ] First frame = people, not a screen (H1)? Somebody talks (M1)?
- [ ] Would a friend write this title (T1)? Is the song one they would pick (S2)?
A comment that comes back in a later batch (`AGAIN` in `count`) is our worst mistake: make it a check in the script if possible.

## Every batch: send the comment form
Right after the videos (also after a fixed version): `handoff/review_form/README.md`. One private page with all videos of the batch, a comment box for each one, buttons that add the time. One short line in chat says it is there. Comments written in the chat count the same.

## When comments come in
1. Read all of them (form: database + comment thread, README), also the ones marked "Post it": good is information too.
2. **Log every single one first**, in their words: `python3 scripts/comments.py add DATE BATCH VIDEO WHERE "words" "what they do" RULE`. A new kind of comment = new row in the table above.
3. Seen once = do it in this video and try it in the next batch. Seen twice, or said with "always / every / stop" = a rule for everything, also into CLAUDE.md and if possible into the script.
4. Fix the videos, then **send the whole batch again, not only the changed ones** (D1). Say per number what changed. Unclear comment: take the most likely meaning, say which one.
5. `comments.py count`, then tell them in one or two lines what was learned.
