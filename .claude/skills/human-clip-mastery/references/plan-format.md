# plan.json: every setting

One file per video. Only `name`, `work` and `beats` are required. Paths are relative to the plan file.

```json
{
  "name": "table_fall",
  "work": "../work",
  "src": "riptable",
  "pace": "quick",
  "beats": [
    {"id": "teaser", "role": "hook",   "time": [0.55, 2.4]},
    {"id": "pull",   "role": "setup",  "say": "w5-w7"},
    {"id": "idea",   "role": "build",  "say": "w47-w60", "cut": ["w50-w51"]},
    {"id": "fall",   "role": "payoff", "time": [32.8, 37.4]},
    {"id": "button", "role": "button", "say": "w66-w70", "hold": 1.2}
  ],
  "title": {"text": "He pulled a Steph Curry auto then did THIS 😭", "until": "idea"},
  "captions": {"style": "bold", "fix": {"buzzard": "buzzer"}}
}
```

## Beats (read by cut.py)

| Field | Meaning |
|---|---|
| `id` | Your name for it. Used to place titles, sounds and zooms |
| `role` | hook, setup, build, turn, payoff, reaction, button. Payoff, reaction and button get the natural pace |
| `src` | Source folder name in `work/`. Leave out if the plan has a global `src` |
| `say` | Word range, `"w12-w30"`. The normal way |
| `time` | `[start, end]` in source seconds. For moments **without** talking. Edges that land inside a word are moved for you |
| `exact` | true, only with `time`: keep the times as typed. For screams, falls, reveals, where the picture decides |
| `cut` | Word ranges to drop from inside `say` |
| `keep_pause` | `{"w41": 0.8}`: keep up to 0.8 s of the pause after w41 |
| `hold` | Seconds of footage to keep after the last word (a reaction). Stops early if someone starts talking |
| `until` | Exact source second where the beat ends, instead of `hold`. For choosing the last frame: `"until": 43.3` |
| `lead` | Seconds to keep before the first word |
| `pace` | tight, quick, natural, loose, keep. A plan-wide `pace` sets the default |
| `trim_live` | true: also shorten pauses with laughs or noises in them |
| `sound_first` / `picture_first` | 0.1 to 0.3: this beat is heard before it is seen / seen before it is heard |
| `layout` | fill, split, cam, game, fit, box. Overrides the video setting for this beat |
| `zoom` | 1.0 to 1.6, closer for the whole beat |
| `push` | `[1.0, 1.12]`: slow move in over the beat. For tension, once per video |
| `focus` | `[0.7, 0.35]`: look here (fractions of the frame) instead of following the face |
| `prefer` | `[x, y]`: when several faces are in shot, follow the one nearest to this point |
| `gain` / `mute` | dB for this beat / drop its sound |
| `speed` | 0.4 to 2.0. Only for moments without talking |
| `mirror`, `freeze` | true |

## Placing things in time

Everything with an `at` or `until` accepts: seconds (`3.2`), a word (`"w58"`, `"w58.end"`, `"othersrc:w12"`), a beat (`"fall"`, `"fall.end"`), a source moment (`"riptable@33.4"`), `"start"`, `"end"`, each with an offset (`"w58+0.2"`). Prefer words and source moments: they stay right when you change the cuts.

## Look and sound (read by render.py)

| Block | Fields |
|---|---|
| `video` | `size` [1080,1920], `fps` 30 (60 for fast gameplay, if the source has it), `layout` auto / fill / split / fit / box, `zooms` auto / off, `jump_zoom` 1.13, `caption_y` 0.60, `head_y` 0.40, `split` 0.5, `bar` 10, `bg` "blur" or a colour, `box_aspect` 1.0, `pic_y` 0.5, `emoji_dir` |
| `regions` | Per source: `{"jason": {"cam": [x0,y0,x1,y1], "game": [x0,y0,x1,y1]}}` as fractions of the frame. Read them off `look.py --still`. Needed for split, cam, game |
| `title` | `text`, `style` box / plain, `at`, `until` (default end), `y` 0.17, `size` 54, `mark` {"WORD": "yellow"}. `lines` [line1, line2] for the STREAMER HALF export |
| `captions` | `style` bold (short phrases, spoken word lit) / word (1 to 2 big words) / plain / off, `y`, `cam_y` 0.735, `size`, `max_words`, `max_chars`, `colors` white / speaker, `active` colour of the spoken word (yellow), `mark` {"nose": "red"}, `fix` {"w12": "Wembanyama", "101": "1 of 1"}, `add` (lines the listener missed), `censor` true, `upper` true, `font` |
| `text` | Callouts: `[{"at": "fall+1.0", "text": "*CRACK*", "dur": 1.2, "y": 0.36, "color": "yellow"}]` |
| `punch` | Quick zooms on key words: `[{"at": "w60", "to": 1.18, "dur": 0.5}]`. At most 3 |
| `cutaways` | Other picture while the sound continues: `[{"src": "cam2", "time": [14.0, 15.2], "at": "w33"}]` |
| `images` | `[{"file": "card.png", "at": "w22", "dur": 1.5, "w": 0.45, "y": 0.34}]` |
| `flash` | `[{"at": "fall", "color": "white", "strength": 0.6, "dur": 0.22}]` |
| `sfx` | `[{"file": "sfx/vine.mp3", "at": "riptable@33.45", "gain": -5}]`. `gain` = loudest part compared with the voice. Silence at the start of the file is skipped, so the hit lands on `at`. `dur`, `skip`, `end_at_cue` (for risers) |
| `music` | `file`, `gain` -17, `start`, `duck` true, `duck_db` 5, `drop_at` + `drop_in_song` (puts the song's drop on a moment), `swells` |
| `loudness` | -14 |

Word fixes: a word number (`"w12"`) changes one word, a word (`"buzzard"`) changes it everywhere, an empty text hides it (the recogniser invents words in screams: hide those). A line the listener missed: `captions.add: [{"at": "jason@93.4", "text": "Not hurt my feelings?", "spk": 2}]`.

## Files that come out

`cuts.json` exact ranges and word times. `final.mp4`, `final.voice.wav` (speech only, for the check), `final.srt`, `final.timeline.json`, `final.sheet.jpg`, `final.joins.jpg`, `final.script.txt`, `final.check.json`.
