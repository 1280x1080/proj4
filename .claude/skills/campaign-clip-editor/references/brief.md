# Campaign brief and rules

A great clip that breaks a rule is worth zero. Most rejected clips fail on something that was written in the brief: missing text or tag, wrong length or format, footage that wasn't approved, no paid label.

## Turn the brief into brief.json

Read every document, link title and note the user gave. Separate **editing rules** (this file) from **posting rules** (captions, tags, accounts: repeat those to the user at delivery). Leave out what the brief doesn't say. Don't guess.

```json
{
  "campaign": "Summer Breaks x Fanatics Live",
  "min_seconds": 15, "max_seconds": 60,
  "aspect": "9:16", "min_height": 1080,
  "no_crop": false, "no_music": false, "no_sfx": false,
  "only_sources": ["stream_0412", "clip_07"],
  "must_show_text": ["Emma Roberts"],
  "banned_words": ["giveaway", "free"],
  "disclosure": "ad",
  "judge_yourself": [
    "Her face is in frame in the first second",
    "Nothing that mocks or sexualises her",
    "No card value that isn't said on camera"
  ],
  "posting": ["#SummerBreaks", "#FanaticsLive", "@summerbreaks", "one of the three required phrases, word for word"]
}
```

`check.py` tests the measurable fields. `judge_yourself` lines come back as LOOK items: answer each one honestly.

## Order of authority

1. Law, platform rules, safety.
2. The campaign brief.
3. What the user asked for in this chat.
4. The project's own style files and standing rules.
5. This skill.

If two clash, follow the higher one and tell the user in one line.

If the brief is missing, ask for it once. Until it arrives, work with safe defaults: approved footage only, nothing negative about the creator or brand, no invented facts, 15 to 45 s, 9:16.

## Paid label

Clips made for paid campaigns are ads in many places. Content Rewards (Whop) terms, for example, ask for a clear disclosure at the beginning of the video, and missing disclosure is one of their reasons to reject. When a campaign pays:
- Look in the brief for the exact wording. Put it in `"disclosure"`.
- If the brief says nothing, tell the user at delivery that they should turn on the platform's paid label, and offer to add a small "ad" text in the first seconds. Don't add it silently, and don't leave the point out.

## People in the footage

- No invented quotes, reactions, prices or results. See "Reordering without lying" in flow.md.
- Don't make someone look drunk, violent, racist or unwell through editing.
- Children, private people caught on camera, addresses, phone numbers, private messages: leave out or cover.
- Swear words are starred in captions by default. If the brief wants brand-safe audio, choose lines without them.

## Rights

Use footage, songs and sounds the campaign or the user supplied. If a trending song is wanted, say that adding it inside the app at posting time is safer for the account than baking it into the file.
