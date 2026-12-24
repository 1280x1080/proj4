# CapCut typewriter text with fade out, replicated

```bash
python3 typewriter.py in.mp4 out.mp4 --text "*Release Day*" --at 0.37                    # timing of the CapCut project
python3 typewriter.py in.mp4 out.mp4 --text "*SEARCHING AGAIN*" --at 2 --type 1.6 --hold 0.8
```
`--type` typing seconds (1.07), `--hold` fully visible (0.17), `--fade` fade out (0.27), `--x --y` centre 0..1, `--size` 77.3, `--color`, `--font`, `--sfx FILE|none`, `--sfx-db`.
Python: `Typewriter(text, w, h, type=...)`, then `draw(frame, t)`.

- Every letter fades in on its own, nothing moves. A space takes a turn too. Starts fast, slows down, about 3 letters fade at once.
- Out: the whole text fades, visible part = (1 - progress)^2.
- Sound: `typing 2 sfx.mp3` (EDITING RESOURCES V2 > SFX, not in this public repo). Starts with the text, 0 dB, follows `--type`. CapCut skips the first 0.05 s of the file. Missing file = the script says so and makes the video without it.
- Look: CapCut Montserrat, white, 5.2 px black outline, small soft shadow. Too long text gets smaller. `\n` = new line.

Measured from two playbacks: letter visibility error 1.4 %. Other text lengths than 13 letters keep the same rhythm and about 3 fading letters (assumption, only one text was measured).
