# Titles, on-screen hooks, descriptions

## 1. On-screen hook (the title burned into the video): the owner's voice
Short, casual, dry, a bit unfair, true. It makes a "WAIT, WHAT?" in the first second and never tells the ending.
- **Contradiction first:** WHO they are against WHAT they do. "she ate meat for $250" is nothing, "Vegan ate MEAT for $250" stops people.
- **Action in the place where it is forbidden:** "Bro ate his DOG in a VEGAN class".
- **Verdict without the reason:** "Bro aint gonna see the gate".
- **Hide the reveal behind a caps word:** "Bro interrupted the class for THIS".
- Talks like a viewer: Bro, fr, aint. Not every title a question. New lines, not the examples with one word changed.
- Colours: cyan = who, red = the bad or insane word, lime = money, win or the clash word.
- Test as a stranger: "ok, and?" = write again.

The owner's own hooks (copy the thinking, not the words):
- Card loses value: "This Card Lost Value Because Of These Mistakes" / "This Card was Worth 20,000$ Until This Happened" / "This Card Could've Bought Them All PS5 Pros" / "How a Late Signature Brutally Decreased This Card's Value". Curious, no spoiler, compare prices with GTA 6 or PS5 Pro.
- NBA GOAT: "The True GOAT That Made LeBron Cry" / "The One Player Thats Better Than LeBron" / "This Player Is Elite Ball Knowledge" / "Bro Proved Why LeBron is Overrated". Friendly ragebait or "underrated", never name the player.
- Streamer: "Clix rigged the game and still got COOKED".
All end with a skull (or crying + praying hands).

Slang the owner likes, only when it is true for the moment, at most one per title: bro (often), fr, cooked / cooking / let him cook, aura / aura farming, mid, crash out, lock in, NPC, valid, sonned, unc (friendly teasing only), lowkenuinely, cortisol spike.

## 2. YouTube / TikTok title
Built on 92,654 real Shorts.
- 8 candidates in different styles: reaction line ("bro did it AGAIN"), dry description, first person, he/she/they story ("really thought the door was open"), which one / how, dare, cut-off cliffhanger, POV (rare).
- About 6 words (3 to 13), under 70 characters, one emoji or one repeated, at most one CAPS word (+10 %), at most one ? or !, a concrete thing or number (+4 to 14 %).
- Trouble, loss and "it went wrong" beat hype.
- No colon titles, no em dash, no # (the campaign can overrule), @ only when the campaign wants it.
- Never: unveil, delve, journey, ultimate, epic, incredible, amazing, hilarious, stunning, mind-blowing, "you won't believe", "ever wondered".
- `python scripts/check_titles.py --topic "Gaming" "title 1" "title 2"`: 85+. Topics: Comedy, Challenges, Science, Tech / Gaming, Sports, Animals, Food, Lifestyle. The score only finds AI tells, you choose by what the clip shows.

## 3. Description (the owner's fixed format)
- 2 paragraphs, 3 to 4 sentences each. Explains in an educative way what really happens and why it matters. Natural search words, no emojis, never "#1" (write "Number 1").
- The very last sentence is comment bait: "What would you do in this situation? Comment!"
- After it: the required # and @ of the campaign, exactly, nothing else.
- No invented prices, names, results or quotes. Check: `python scripts/check_titles.py --desc "text"`.
