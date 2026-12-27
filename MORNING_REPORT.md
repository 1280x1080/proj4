# Morning report: human-clip-mastery

Skill is done, tested and saved. One finished Short is in `output/`. The set of 12 (3 BYB, 3 Clix, 3 QuarterJade, 3 Nico) is made partly with it (selection steps were skipped, see DECISIONS.md), see part 5. Everything is pushed.

## 1. The finished video
`output/01 - BYB the last spot.mp4` (15.6 s, title and description next to it)

**Idea:** the breakers told chat to take the last open spot. Hardly anybody listened. Then a signed Shohei Ohtani falls into exactly that spot, and he yells at YOU for skipping it. The card stays hidden until second 11.5.

**Tests**
- New skill against old skill: two fresh judges, 2:0 for the new pick.
- Blind viewer (knows nothing, sees only pictures and words): understood story and payoff. 4 rounds, points 4, 4, 4, then 5 of 10.
- Weak spot that is left: it is mostly yelling. A story with two people who want different things is stronger for a wide audience.

## 2. How to use the skill
It works by itself in sessions that run on the branch `claude/new-session-3vwr90`. `main` does not have it yet. For claude.ai: upload `output/human-clip-mastery.zip`.

Example message:
> Make a Short from the newest footage in my CAMPAIGNS folder with human-clip-mastery. Post the idea, then the finished video.

## 3. The 10 most useful things about picking clips
Counted on 80 Shorts (46 hits, 34 flops, same channels):
1. **Something must go different than expected.** 76 % of hits, 50 % of flops.
2. **Two people beat one.** Somebody answers or fights back: 65 % against 38 %.
3. **Let the viewer judge or take a side.** 41 % against 18 %.
4. **A stranger must get it.** Flops need insider knowledge more often (62 % against 39 %).
5. **A famous name alone does nothing.** 22 % against 21 %.
6. **No lists.** Montage or list without a climb: 4 % of hits, 21 % of flops.
7. **One line people repeat.** 80 % against 47 %. The top comment is often just that line.
8. **Get to it at once.** Setup 2.6 s in hits, 4.4 s in flops.
9. **Leave right after the payoff.** 2.4 s after it in hits, 4.1 s in flops.
10. **Leave the best moment alone.** No effect on the strongest second: 91 % against 71 %.

The first second alone helps less than people say: blind judges preferred the hit opening in only about 6 of 10 pairs.

## 4. Guessed, blocked, next
**Guessed**
- What "hit" means: at least 2 times the usual views of the channel.
- `Clip_selection_masteryMAX` was not found, `campaign-clip-editor` was used for it.
- The card price comes from the company's own title ("5-figure card").

**Blocked**
- 11 of 120 Shorts could not be opened (YouTube bot check), only title, views and comments were read.
- Two reference links and two Drive folders are empty.
- Sound was measured and read, never really heard. Please listen once before posting.

**You decide**
- **Mirrored cuts are off.** YouTube's spam policy now names "mirrored horizontally to avoid detection" as an example. Your anti-duplicate guide says to mirror. No new video is mirrored until you decide.
- Real numbers teach the skill more than anything: send views and "stayed to watch" of your posted videos.

## 5. The set of 12
Videos: `byb/BYB105/` (3) and `campaigns/dec30_set10/` (9). Titles and descriptions: `campaigns/dec30_set10/CAPTIONS.md`. Ideas: `campaigns/dec30_set10/plans/`.

- 12 different stories, 15.9 to 23.2 seconds. New moments, only 2.8 s of the second dunk in 04 were b-roll in an older video.
- Blind viewers who know nothing watched all 12. First round 4.5 of 10 on average, so all 12 were changed and rendered again. Second round 4.4, one story was thrown away and replaced, the others changed again. Third round 4.9. Best: 02, 06, 10, 11 (6 of 10). Weakest: 09 (3 of 10).
- What helped most: show what the title claims (the loss, the dunk), write names on people, one joke only once, write the result on the screen.
- New in the tools: camera changes jump on the exact frame (a Zoom video had 13 one-frame flickers), and the checker finds such flickers by itself.
- Found at the very end: two finished videos still had half a sentence behind the last word. Both fixed, and the cut checker now listens there too.
