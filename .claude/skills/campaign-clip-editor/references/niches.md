# Niche playbooks

The method never changes: payoff first, then the shortest honest road to it. What changes is where payoffs hide and what must stay on screen. Read the one or two that fit. If the footage fits none, use the closest and say so.

## Streamers: gaming with facecam

- **Payoffs:** instant karma after trash talk, dying to something stupid, a random teammate, a donation or text-to-speech message, chat catching a lie, accidental double meaning, rage that turns into laughing, an impossible win.
- **The chain is: game event, face, line.** All three must be seen. If you cut the event, the scream means nothing. If you cut the face, the event is just gameplay.
- **Setup is usually one line** ("last one alive", "if we lose I'm deleting the game"). The title can carry the rest. Game knowledge is not allowed as a requirement.
- **Cut hard:** looting, walking, menus, loading, queue talk, reading chat silently, sponsor reads, "let me fix my settings".
- **Keep:** the second of quiet when he realises.
- **Framing:** split screen, face on top and game below, both the same moment. Show the face alone for the realisation or a rant. Show the game alone for a second or two when something small must be seen. Keep the raw facecam box out of the game half. Find the boxes with `look.py --still`.
- **If the joke is in chat or an alert,** it must be readable: full width for the time it takes to read, or put its text on screen.
- **Rage:** playful is funny, real distress or slurs are not. Check the brief.

## Streamers: just chatting, IRL, collabs

- **Payoffs:** a stranger who doesn't know who he is, a friend exposing him, a bad pickup line, a prank that turns around, awkward silence, a wild opinion with pushback.
- Two people means the **listener's face** is half the comedy. Cut to it before the line is finished.
- IRL: open on the oddest thing in the street, not on walking. Keep place and people clear in one shot.
- Reaction streams: show what he reacts to first, just long enough. A reaction to something unseen is noise.
- Speaker colours in the captions help when voices overlap (`captions.colors: "speaker"`).

## Podcasts and interviews

- **Payoffs:** a claim people will fight about, a story's turn, a secret, a guest correcting the host, silence after a hard question.
- Start on the claim, not the question. If the question is needed, make it the title.
- The host's face at the claim is your best cutaway.
- Tighten strongly, but keep the guest's own pause before the key line.
- Finish the thought. A claim without its reason feels like bait; one sentence of reason is enough.
- Don't cut a condition out of an opinion ("if you're 18 and broke..."). That is where people get misquoted.

## Stand-up and comedy shows

- Premise, setup, punch, tag. Don't reorder a bit. The order is the joke.
- Never cut inside a laugh. Come in after the previous laugh has died, leave at the peak or the first drop of the last one.
- Keep the comedian's timing: `pace: "loose"` or `"keep"`. Trim between bits, not inside them.
- Crowd work: the audience member's answer must be understood. Caption it.
- On-screen text that makes the viewer think of someone they know works well here ("every filipino mom").

## Card breaks, unboxing, pulls, reveals

- Chase, sweat, hit, reaction, what it is. The **sweat** (the last 1 to 2 s before the card shows) is the tension: keep it, but drop the slow packs before.
- Say in words or text what card it is and why it matters. Strangers don't know.
- The people are the show. A big card with a flat reaction loses to a small card with chaos.
- Check every name and number on the card itself. Never state a price or rarity that isn't said or shown.
- Host's phrases ("1 of 1", "case hit") must be captioned right.

## Sports, skill, challenge, fitness

- Attempt, near-miss, near-miss, hit. Two fails before the success is usually right; one is thin, four is long.
- Show the target and the stakes in the first 2 s.
- Never cut away in the middle of the action. Cut on contact or on landing.
- Slow motion only for the one moment that is too fast to see, once.
- Reaction of the losing side beats the winner's celebration.

## Product and brand campaigns

- The person is the clip, the product is in it. Lead with what happens because of the product, not with the product.
- Check the brief for: product visible in the first seconds, exact name, claims you may not make, words you may not use.
- "Funny" must not make the brand look bad.
- If the brief wants it to look like ordinary phone footage: no flashy captions, no zooms, original sound. Check first whether it also requires a paid label, and tell the user if the brief asks to hide that it is paid.

## Characters, skits, street pranks

- The first second shows the odd thing. The rest is other people dealing with it.
- Bystander faces are the payoff. Collect them all, use the best two or three, biggest last.
- Many briefs here forbid cropping: use `"layout": "fit"` and `"zooms": "off"`.

## Music, dance, performance

- Start on the strongest four bars, never on the intro.
- Cut on the beat and at phrase ends. Never in the middle of a sung line.
- `pace: "keep"`. No sound effects over the performance.

## Explainers, news, education

- Open with the surprising result, then "here's why".
- One idea per clip. Every number correct, with its unit.
- Don't cut out the caveat that makes the statement true.

## Wholesome, emotional

- Let it breathe: `pace: "natural"`, few cuts, no memes, quiet music.
- The turn (from joke to sincere) is the payoff. Keep the second before it.
- Don't use someone's worst moment as a hook.
