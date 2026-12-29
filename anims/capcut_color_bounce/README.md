# CapCut "Color Bounce" captions, 3 presets, any font

```bash
python3 color_bounce.py in.mp4 out.mp4 words.json --preset stroke|shadow|shadow_stroke [--font FILE.ttf --size 64 --x .5 --y .5 --colors white,cyan,yellow,green --seed 7]
python3 color_bounce.py --test          # one word per frame, same baseline
```
`words.json` = `[[start, end, "word"], ...]` in seconds. Python: `cb = ColorBounce('shadow_stroke', font, 64, center=(540, 960)); cb.words(list); cb.draw(frame_rgb, t)`.
Built into camp.py, byb.py (spec: `CAP_PRESET`, `CAP_FONT`, `CAP_SIZE`) and Streamer Half (`caption_preset`, `caption_font`, `caption_size`). Normal (user 2026-12-29): 1:1 videos = `shadow`, Streamer Half = `shadow_stroke`.

| Preset | CapCut settings in the recording | Script |
|---|---|---|
| `stroke` | black stroke 40, no shadow | outline = the caption code from before, pixel for pixel (13/167 of the letter size) |
| `shadow` | no stroke, black shadow, opacity 100, blur 25, distance 0 | letters 0.118 em fatter, soft edge 0.194 em, darkness .81 |
| `shadow_stroke` | black stroke 40 + shadow, opacity 75, blur 27, distance 0 | outline as above, shadow 0.187 em, soft edge 0.251 em, darkness .86 |

- **Colours** (RGB from the recording): white 255 255 255, cyan 7 255 255, yellow 255 255 28, green 71 255 20. Random per word, never 3 times the same in a row.
- **Motion:** only sideways, height and brightness never change. Width 90 % -> 109.2 % after 89 ms -> 100 % after 185 ms. Even sideways smear, 8.3 % of the word's width for 33 ms, nearly gone after 110 ms.
- **One word:** longer texts are split, a word ends when the next one starts, `check()` stops the render if two words could meet. `overlap='hold'` = CapCut's way (old word stays, next one comes late).
- **Height:** the line of the FONT sits on the centre like in CapCut (Position Y 0), so "gym" and "tall" stand on the same baseline. Before, every word was centred by its own box: up to 13 px up and down between two words.

Measured on 28 words in each of 3 recordings (preview 492 px wide): word width off by 0.1 % on average (at most 0.6 %), shadow within 4 of 255 grey levels next to the letters, colours within 1 to 2 of 255. All 3 recordings give the same motion.
Not 1:1 on purpose: CapCut's stroke 40 is about 10 px at letter size 103, ours is 8 px (user 2026-12-29: do not change the stroke). Only Montserrat at size 20 was measured, other fonts and sizes follow the same numbers in letter sizes (assumption).
