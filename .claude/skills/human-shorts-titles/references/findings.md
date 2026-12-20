# What the data says (YTShorts-92K)

Source: YTShorts-92K, a public CC0 dataset on Kaggle. It has 92,654 Shorts from 340 creators,
published Jan 2025 – Apr 2026. 72,520 titles were detected as English and analyzed.

**How "performance" was measured:** each video's views were compared with the median of the
**same channel** (log scale). A video with 300k views on a channel that usually gets 20k counts
as a hit, and 2M on a channel that usually gets 5M counts as a flop. The effects below compare
titles inside the same channel, so a big channel can't make a style look good on its own.

**Important:** these are correlations, and they are small. Most title-style effects are within
±10%. The clip itself matters far more than the title's punctuation. Use these numbers to break
ties and avoid red flags, not as a formula.

## 1. AI words basically never appear in real titles

Share of 72k real English titles that contain each word:

| Word / phrase | Real titles |
|---|---|
| unveil, delve, embark, tapestry, testament, whimsical, captivating, mesmerizing, breathtaking, jaw-dropping, fascinating, "dive into", "a tale of" | 0.00% |
| mind-blowing, unleash, "ever wondered" | 0.01% |
| "the art of", "you won't believe" | 0.02% |
| explore, "the power of", stunning | 0.03% |
| "secrets of" | 0.04% |
| journey, unlock | 0.06% |
| discover, incredible | 0.08% |
| hilarious | 0.09% |
| epic | 0.14% |
| amazing | 0.15% |
| ultimate | 0.31% |
| "X: Y" colon titles | 1.6% |
| em dash (—) | 0.39% |

For comparison, ordinary human patterns: "…" ellipsis 7.1%, 😭 5.0%, he/she 3.4%,
💀 3.3%, 😂 3.3%, "bro" 2.0%.

## 2. Length

- Median title (hashtags removed): **6 words, 34 characters**. The middle 50% is 5–9 words.
- Titles of 1–2 words did about 9% worse than the same channel's other videos. Anything from
  3 to 13 words performed about the same.

## 3. Style effects (same channel, approximate view lift)

| Pattern | Share of titles | Lift |
|---|---|---|
| Money symbol ($, €, £) | 1% | +14% |
| Starts with "How" | 4.6% | +11% |
| Has an emoji | 47% | +10% |
| One word in CAPS for emphasis | 16% | +10% |
| Title Case | 30% | +10% |
| Ends with a period (deadpan) | 4.4% | +7% |
| Starts with "POV" | 0.4% | +7% |
| Has a number | 13% | +4% |
| Starts with "I" | 4.2% | +4% |
| Trailing "…" | 5.5% | +3% |
| Any hashtag | 43% | −3% |
| Exclamation mark | 15% | −7% |
| "!!" or "?!" | 6% | −7% |
| #shorts tag | 10.5% | −7% |
| Question mark | 14% | −8% |
| Starts with "What" | 2.4% | −7% |
| 1–2 words only | 5% | −9% |

## 3b. Tags in titles

| Pattern | Share of titles | Lift |
|---|---|---|
| @mention in title | 2.6% | −13% |
| 1 hashtag in title | 4.9% | −6% |
| 2 hashtags in title | 4.3% | −5% |
| #shorts in title | 10.5% | −7% |

## 4. Hook and emotion (from the dataset's AI classifiers)

| Hook / emotion of the title | Lift |
|---|---|
| Angry-toned title | +12% |
| Sad-toned title | +11% |
| Unexpected outcome / plot twist | +5% |
| Testing a viral hack / myth / trend | +4.5% |
| Revealing a secret | 0% |
| Visually satisfying process | −5% |
| Joyful-toned title | −5% |
| Surprise-toned title | −6% |

In other words, mild frustration, loss or "this went wrong" framing beat cheerful hype.

## 4b. Descriptions

About half of all Shorts (49.8%) have a description. Lift is compared with the same channel's other videos.

| Pattern | Lift |
|---|---|
| Has any description | +6% |
| 1–10 words | −2% |
| 11–25 words | −4% |
| 26–50 words | +3% |
| 51–100 words | +5% |
| 100+ words | +4% |
| 1–2 hashtags in description | −3% |
| **3–5 hashtags in description** | **+8.5%** |
| 6–10 hashtags | −2% |
| Contains a link | −2% |

The median description with any text is 27 words. Among descriptions with hashtags, the median
is 2 and the 90th percentile is 9. 33% of descriptions contain an @, usually a credit or a
sponsor/collab.

## 5. Style norms by topic

| Topic | Median words | Middle 50% | Emoji % | Hashtag % | Title Case % | Sentence case % | all lowercase % | Question % | Exclaim % | First person % |
|---|---|---|---|---|---|---|---|---|---|---|
| Animals | 12 | 10-14 | 12.2 | 17.8 | 77.9 | 17.7 | 2.5 | 4.6 | 5.2 | 4.8 |
| Animation | 7 | 4-9 | 45.6 | 58.3 | 42.8 | 36.9 | 8.1 | 13.6 | 6.2 | 9.0 |
| Beauty / Fashion | 6 | 4-8 | 56.7 | 54.4 | 18.1 | 53.3 | 16.3 | 8.9 | 12.8 | 15.3 |
| Challenges / Pranks / Family | 6 | 4-7 | 72.7 | 60.5 | 9.1 | 74.1 | 0.9 | 12.1 | 20.8 | 13.0 |
| Comedy / Entertainment | 6 | 5-9 | 51.6 | 19.9 | 22.1 | 66.2 | 3.2 | 14.3 | 13.9 | 11.7 |
| DIY / Art / Craft | 7 | 5-9 | 48.0 | 47.5 | 34.2 | 50.1 | 10.1 | 8.7 | 18.4 | 11.3 |
| Fitness / Health / Medical | 6 | 5-8 | 51.8 | 17.6 | 30.7 | 54.2 | 1.5 | 19.2 | 49.2 | 9.9 |
| Food / Cooking | 7 | 5-10 | 38.4 | 32.0 | 24.6 | 67.1 | 1.4 | 16.2 | 28.9 | 18.8 |
| Lifestyle / Vlog | 6 | 5-9 | 34.4 | 17.9 | 45.7 | 35.1 | 11.8 | 24.9 | 13.0 | 19.9 |
| Science / Education | 8 | 6-10 | 22.3 | 49.1 | 52.1 | 45.6 | 1.5 | 19.6 | 14.1 | 4.2 |
| Sports | 6 | 4-8 | 73.0 | 48.0 | 17.6 | 61.2 | 7.5 | 10.6 | 3.4 | 10.1 |
| Tech / Gaming | 6 | 5-8 | 37.6 | 66.1 | 27.8 | 56.8 | 6.8 | 16.0 | 14.4 | 17.9 |

## Limits

- Data covers Jan 2025 – Apr 2026, North American and European channels, mostly the US.
- Views were collected once (June 2026), so older videos had longer to grow.
- The hook and emotion labels come from the dataset's own AI classifiers and may be noisy.
- There is no watch-time or retention data, so a title that gets clicks but loses viewers looks the same as one that keeps them.
