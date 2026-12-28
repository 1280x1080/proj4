# CapCut desktop (Windows 9.7): where things are, traps, BYB

Coordinates: full screen frame 1456x819, CapCut maximized. They move. Take a screenshot before the first use, write better ones into `learned.txt`.

# Part A. Recipes for the owner's look

| What | How in CapCut |
|---|---|
| Swoosh | first clip > Animation > In > Swoosh, 0.5 s. Pop-ups: In Swoosh 0.3 s, Out Fade out 0.6 s, 1.0 s long in total |
| Camera Flash | Transitions > Camera Flash, 0.3 s, centred on the cut. Its sound is already in `sfx.wav` (starts 0.15 s before the cut) |
| Filter | Filters > Night-view Color, strength 100, one bar over all clips. Effect (or Adjustment) Sharpen Edges: Blur 0, Sharpen 25, Size 5, Range 100, Filters 0. Track order from the bottom: video, filter, sharpen, flashes, pop-ups, labels, title, captions. If the filter bar also changes the title, it is above it: move it down |
| Colour flash | `KIT/flash_COLOUR_square.mov` starts on the frame before the hit: first frame empty, second frame 80 %, then fades to 0. Square size = picture window |
| Zoom | Scale keyframes on the clip, 0.3 s for a punch, 1 to 2 s for a slow push. 100 -> 106 to 115, not more than 125 |
| Captions | Montserrat, first preset, Shadow on, Position Y 0 (square), animation > Captions > Color Bounce, "Apply to all". Colours only cyan, yellow, green: if a red or white one shows up, change it |
| Typewriter text | text box, In animation Typewriter about 1.1 s, hold, Out Fade out about 0.3 s, `typing 2 sfx.mp3` from second 3.6 of the file while letters appear. Hide the word captions meanwhile |
| Name tag on a head | `label_NN.png`, position keyframes about every 0.3 s, or Tracking on the image. Stays 40 px above the head |
| BYB pop-up with removed background | Remove BG > Auto removal, In Swoosh 0.2 to 0.4 s, Adjust Saturation 30, Sharpen 100, Clarity 100 |
| Export | 1080x1920, 30 fps, H.264, mp4, bitrate higher. File name = plan name |

**Ready pieces from `ce.py build` are already cut, cropped, 1.05x fast and at the same voice loudness.** Don't trim, speed up or normalise them again. Square clips are 1080x1080: they land in the centre with full width.
**All sounds are in `sfx.wav`.** Only when the owner wants one moved: change the plan, build again, replace the file (right click > Replace clip), nothing else moves as long as the pieces are the same.

# Part B. How to operate CapCut

## Access and session setup
- `computer_resolve_access` with ["CapCut", "%LOCALAPPDATA%\\capcut\\apps\\9.7.1.4203\\capcut.exe"]. The visible window belongs to the **versioned exe**, so request both entries.
- If the screen goes blank or CapCut disappears, call `computer_open_application("CapCut")` to bring it back.
- If the Claude window covers CapCut's preview, ask the user to move it to their other monitor.
- Call `computer_release_lock` at the end of every turn.

## Screen layout (maximized)
- **Top-left: asset panel.** Tabs across the top: Media 24,42 · Audio 62 · Text 98 · Stickers 136 · Effects 173 · Transitions 215 · Captions 259 · Filters 297 · Adjustment 340 · Templates 387. Left sub-menu: Import, Media, Timeline, Subprojects, etc.
- **Media panel:** Import button 133,77 (opens a menu: From device ~162,106 / From library). Search box ~315,77, which searches by filename across folders. Folder breadcrumbs ~y=101 (click "All" or a folder name to go up). Double-click a folder to open it. A green "Added" tag means the file is already used. "Media lost" means the original file has moved.
- **Top-middle: properties panel**, which changes with the selection:
  - Video clip: Video · Audio · Speed · Animation · Adjust · AI stylize (y=42). The Video tab has sub-tabs Basic · Remove BG · Mask · Retouch (y=77).
  - Image clip: Video · Animation · Tracking · Adjust · AI stylize. No Audio or Speed tabs, so every tab after Video sits further left.
  - Audio clip: Basic · Voice changer · Speed.
  - Caption: Captions · Text · Animation · Tracking · Text to speech · AI avatars.
  - Nothing selected: Project / Details (smart suggestions).
- **Top-right: player preview.** The canvas is roughly x 1117–1305, y 227–561. Play button ~1211,765. The timecode (current / total) is bottom-left of the player.
- **Bottom: timeline.** Timeline tabs at y≈447 (a project can have several timelines, so check which one is active). Toolbar at y≈471. Ruler at y≈491. Track headers at x≈0–100 (lock ~35, eye ~54, speaker/mute ~72, more … ~90). The "Cover" button is on the main track.

## Timeline toolbar (y≈471, left to right; it changes slightly with the selection)
- `+` 18 · cursor mode dropdown ~50–66 (Select **A**, Split **Ctrl+B**, Select leftward, Select rightward) · Undo 102 · Redo 129
- **Split at playhead 157** · Delete left of playhead 184 · Delete right of playhead 211 · Delete 238
- With a clip selected, more tools appear around 265–440: mark/shield, **Crop ~293**, mirror, rotate, etc.
- Right side: mic/record 642, magnet and linkage toggles ~679–750, preview-axis ~771, zoom-out 847, zoom slider ~870, **zoom-in 956**.

## How to do common things
- **Move the playhead:** click the ruler (y≈491) at the x for that time. Read the exact time from the player timecode.
- **Time ↔ x:** read the ruler labels (00:00, 00:05, 00:10...) from a screenshot and interpolate. After two zoom-ins from the default it was ~35.7 px/s with 0s at x≈140.
- **Select clips:** click selects one. **Ctrl+click** adds to the selection. Shift+click does not range-select captions.
- **Split:** select the clip → put the playhead on the cut → click Split (157,471).
- **Delete a segment and close the gap:** select it → Delete. The main track is magnetic, so it ripples. Overlay tracks don't ripple.
- **Trim:** drag a clip's outer edge. On the main track, **dragging the boundary between two touching clips is a roll edit** (one shrinks, the other grows). Use split + delete instead, or the Delete left/right buttons.
- **Add media to the timeline:** drag from the media panel. The safest drag is `mouse_move` to the thumbnail → `left_mouse_down` → a few intermediate `mouse_move`s → hover 0.5s over the target → `left_mouse_up`.
  - A drop on the main track inserts into it.
  - A drop in the thin gap just above the main track creates a new overlay track at that layer position. Layer order = track order: higher tracks render on top.
  - Audio dropped below the main track gets its own audio track. A drop that overlaps an occupied track spawns a new track.
  - New images default to 5s.
- **Crop:** select the clip → Crop (~293,471) → Crop dropdown at the bottom of the dialog (~697,622) → Free / 1:1 / 3:4 / 4:3 / 16:9 / 9:16 → Confirm (~1055,622).
- **Scale and position:** Video → Basic. Scale field 895,156. Position X 655,213, Y 729,213. Rotate 653,242. Triple-click a field → type → Enter. Position units are canvas pixels (1080 wide), so small numbers barely move things.
- **Keyframes:** select the clip → move the playhead to the start → click the diamond next to the property (Scale diamond 946,156) → move the playhead → change the value (this auto-adds a keyframe). Keyframes show as diamonds on the clip.
- **Remove background:** Video → Remove BG (695,77) → Auto removal checkbox (541,117). It processes in a few seconds. Stroke, AI background, Custom removal and Chroma key are below it.
- **Animations:** Animation tab → In / Out / Combo (Loop and Captions also appear for text). ★ = Favorites (550,142), next to the Trending/Basic/Light... categories. Click a tile to apply it. Duration field at the bottom (~603,420).
- **Adjust (color):** Adjust tab → Basic. Scroll down for Temp/Tint/**Saturation** (field ~896,173 after scrolling 5 ticks) → Lightness group → Effects group: **Sharpen**, **Clarity**, Particles, Fade, Vignette (~896,268 and 896,301 after scrolling 5 more). The bottom buttons are "Save as preset" and "Apply to all".
- **Clip volume:** Audio tab (video clip) or Basic (audio clip) → Volume field (~893,118 for audio clips, ~893,152 for video clips). Type dB values like -12 → Enter. Fade in/out fields are below it.
- **Mute a whole track:** speaker icon in the track header (~x=72). Cyan with an x means muted, and a toast confirms "Track muted/unmuted".
- **Auto captions:** Captions tab (259,42) → Auto captions → language → **Generate** (484,419, a Pro feature). Speech must be audible. If the main track is muted you get "Turn on volume or add audio to recognize speech". Captions land on a new top track.
  - Edit wording: select a caption → Captions tab in properties (553,42) → click a line → Ctrl+A → type.
  - Style all captions: select one with "Apply to all main captions" checked → Text tab (602,42). Font dropdown 780,202, with a search box and "Recently used". Scroll down for Preset style (a grid of "Aa" tiles; the first tile is None), Transform (Position Y=0 centers the caption), then Stroke/Background/Glow/**Shadow**/Curve checkboxes.
  - Caption animation: Animation tab (653,42) → **Captions** sub-tab (906,81) → ★ or All.
- **Text elements:** Text tab → add text. Same Text properties as captions.
- **Compound clips:** double-click to open and edit what's inside. They show a "Compound clip###" label.
- **Import from disk:** Import → From device opens a Windows file dialog (see the pitfalls below). Imported files appear in the current media folder view.

## Pitfalls (each of these cost time before)
- **Ctrl+B does not split at the playhead.** It switches the cursor to *Split mode*, where the next click on a clip splits at the mouse position. Use the Split button instead, then return to Select mode with the cursor dropdown or the A key.
- **Escape un-maximizes the CapCut window.** Double-click the title bar (~700,148 in the restored window) to maximize it again. Close menus by clicking elsewhere.
- **Windows file dialog under computer use:** keyboard input only works in the **File name** box (Ctrl+A in the file list is blocked). Navigate by typing a full or relative path into File name and pressing Enter (e.g. `..\IMAGES\POPUPS\NBA Goat`). Multi-select with a click on the first file, then a shift-click on the last. Click Open (~598,383).
- A clip whose volume shows **−∞ dB** with a locked slider is on a muted track. Unmute the track, then drag the volume slider (typing 0 didn't work).
- **Delete after typing in the search box** may not delete the clip, because focus is still in the search field. Click the clip first, or use the toolbar Delete (238,471).
- **Timeline zoom and vertical scroll change on their own** after drops. Take a fresh screenshot before using coordinates. Scroll the timeline vertically to reach hidden audio tracks.
- **The active timeline tab can switch** (a project may have several). Confirm the tab name and the "Player-Timeline ..." label above the preview.
- Search returns every match, so check the filename and duration before dragging (e.g. a 19s song vs a 2s SFX).
- The track mute icon and a clip's "Media lost" state both look subtle, so zoom into the track header to confirm.
- Big transparent PNGs (emoji stickers) default to full-frame size. Scale them down.

## Efficient computer-use habits for CapCut
- Batch predictable steps (select → tab → field → type → Enter) in one `computer_batch`, and end with a screenshot or zoom.
- Use `scale: 0.6` screenshots for orientation and `zoom` on regions to read small labels.
- Fields: triple-click selects the value, then type and press Enter.
- To read speech content, generate auto captions and read the Captions list. You can't hear the audio.
- To check a moment visually: click the ruler at that time, wait 1–1.5s, then zoom into the preview region.

# Part C. BYB in the owner's template project

The owner works in the project named below. The plan pieces (`clips/`) go onto its main track, `sfx.wav` and `music.wav` below it. Title: use the template's title compound clip instead of `title.png` when the owner wants the template. Newer rules win over this older list: look = Night-view Color + Sharpen Edges (the template's Rich Color + 4K filters are the old look, ask before removing them), length at least 15.5 s, captions lowercase without punctuation, song 10 to 12 dB under the voice.

## 0. Before starting, ask for anything missing
- **Which video** (from BYB_VIDEOS) and **the title text**. The owner may leave both to you.
- Load the computer-use skill, then: `computer_resolve_access` with ["CapCut", "%LOCALAPPDATA%\\capcut\\apps\\9.7.1.4203\\capcut.exe"] (the running window belongs to the versioned exe) → `computer_request_access` with both entries verbatim.
- If the Claude window covers CapCut's preview, ask the user to move it to their second monitor (C27G1H). CapCut runs on the primary monitor, MP251 E14L.
- Call `computer_release_lock` at the end of every turn.

## 1. Project layout
- Project: **whop edit dont comp-copy (1)**. Main timeline tab: **Timeline 01**. The other tabs (Trevor 2, Intro Timeline, Speed) are not ours. If the view jumps to another tab, click the Timeline 01 tab (~50,447).
- TEMPLATE (do not touch), from top to bottom: **Compound clip655** (holds the title text, placeholder "Edit title HERE 💀"), **black.png**, filter tracks **BK**, **4K/BK** and **Rich Color**. It runs ~15:14 long.
- Main track (bottom) = the video. Pop-ups go on a track between the Rich Color track and the main track.

## 2. Where resources are
- On disk: `Desktop\CAPCUT EDITING RESOURCES\BYB_EDITING RESOURCES\` containing BGSONGS, BYB_HOOKS, BYB_VIDEOS, IMAGES (with IMAGES\POPUPS\{Dellavadova, NBA Goat, Trevor's Card}), SFX.
- In CapCut Media, under All › BYB_EDITING RESOURCE: BGSONGS, BYB_HOOKS, IMAGES, SFX. **BYB_VIDEOS and POPUPS were not imported**, so import them as needed (see section 5). Some loose root-level SFX show "Media lost"; use the copies inside the SFX folder instead.
- The media search box (~315,77) finds any file by name. Watch for name clashes: "suspense" returns kai-cenat-suspense (19s song) first and sudden-suspense-sound-effect second.
- Useful SFX: swoosh-sound-effects, shock sfx, sudden-suspense, riser, ding, camera flash, fahhh, anime-wow, awkward, studio-audience-awww.
- Useful images: skull, laugh, crying sob, think, rizz, circle, circle arrow, plus the topic folders in POPUPS.

## 3. The user's workflow, in order
1. Title: edit the text inside Compound clip655 and add **3 spaces** after it. Put **skull.png** in that gap. Check first whether the placeholder's 💀 is already an image.
2. Put the video on the **main track** under the template and crop it to **1:1** (crop tool → ratio 1:1 → Confirm).
3. The first video clip gets **Animation → In → ★ Favorites → Swoosh, 0.4s**.
4. Edit: cut dead space, punch-in zooms, keyframed zooms, pop-ups, SFX. Make it not boring.
5. Default text style (not the title): **Montserrat, 1st preset style, Shadow checked** with default settings.
6. Pop-up images: under the template → Remove BG → **Auto removal** → Animation In **Swoosh 0.2–0.4s** → Adjust **Saturation 30, Sharpen 100, Clarity 100** → add a matching SFX (a swoosh).
7. Mute every SFX track except the main video, then Captions → Auto captions → **Generate**. Center the captions (Text → Transform Position **Y = 0**). Style them Montserrat + 1st preset + Shadow. Then Animation → **Captions** tab → ★ → **Color Bounce**. One caption's settings apply to all ("Apply to all main captions" is on).
8. Add a background song at **−15 to −7 dB** (−12 dB is a good default) and trim it to the video end.
9. Unmute the SFX tracks after the captions are generated, and tell the user you did (whether they stay unmuted isn't confirmed yet).

## 4. Planning trick (saves a lot of time)
Generate auto captions once **before** editing so you can read the transcript in the Captions list, with timestamps from the caption block positions. Use it to plan cuts, pop-ups and SFX. Then delete those captions (ctrl-click each one → Delete) and regenerate them after the edit.

## 5. CapCut gotchas (learned the hard way)
- **Ctrl+B switches the cursor to Split mode, where a click splits at the click point. It does not split at the playhead.** To split at the playhead: select the clip, then click the toolbar Split button (~157,471). Switch back to Select with the cursor dropdown (~66,471) → Select.
- **Escape un-maximizes the CapCut window.** Double-click the title bar to maximize it again. Close dropdowns by clicking elsewhere instead.
- **Dragging the boundary between two adjacent clips does a roll edit**: one clip shrinks and the other grows. To change how much you cut, undo and re-split.
- To trim a clip to the playhead: select it, then click "delete right" (~211,471) or "delete left" (~184,471).
- The main track may start muted (track header speaker icon ~x=72, cyan = muted). Then the clip volume shows −∞ and is locked, and captions fail with "Turn on volume or add audio". Fix: toggle the track mute (watch for the "Track unmuted" toast), then drag the clip volume slider to 0.0 dB. Typing "0" doesn't fix it.
- **File dialog (Import → From device):** you can only type in the File name box. Navigate by typing a relative path there and pressing Enter (for example `..\IMAGES\POPUPS\Dellavadova`). The dialog remembers the last folder. Multi-select with a click, then a shift-click (Ctrl+A is blocked). Then click Open (~598,383).
- Dropping an image just above the main track (below Rich Color) creates a track under the template, which is where pop-ups must go.
- New clips from media default to 5s, so trim the right edge.
- Large PNG emojis fill the frame. Scale them to ~45% in Video → Basic.
- A drag-and-drop that lands on an occupied audio track creates a new track. That's fine.
- The timeline zoom changes on its own. Take a screenshot before using coordinates.

## 6. Approximate UI coordinates (full-screen frame 1456×819, CapCut maximized)
- Top tabs: Media 24,42 · Audio 62 · Text 98 · Captions 259 · Filters 297 · Adjustment 340.
- Properties tabs for a video clip: Video 547,42 · Audio 592 · Animation ~692 (~600 for images) · Adjust ~712 · sub-tab Remove BG 695,77. Auto removal checkbox 541,117.
- Video → Basic: Scale field 895,156 · keyframe diamond 946,156 · Position X 655,213, Y 729,213.
- Animation: ★ Favorites 550,142 · Swoosh tile 618,182 · Duration field 603,420.
- Adjust (after scrolling 5 ticks): Saturation field 896,173. After scrolling 5 more: Sharpen 896,268 · Clarity 896,301.
- Audio clip volume field 893,118.
- Captions: Generate 484,419. Captions list at 553,42 (click a line to edit it). Text tab 602,42. Font dropdown 780,202 (Montserrat is under "Recently used"). Preset 1st option ~591,253 (after scrolling to Preset style). Shadow checkbox ~541,345 (after scrolling down). Caption Animation tab 653,42 → Captions sub-tab 906,81 → ★ 548,147 → Color Bounce 618,188.
- Timeline: ruler y≈491. After two zoom-ins (+ at 956,470), 0s is at x≈140 and the scale is ~35.7 px/s.

## 7. Reference edit (TREVORS NBA GOAT, 2026-11-14)
Transcript: "who is your NBA goat" → long pause → "gotta be Matthew Dellavedova" → "oh my God hahaha" → "I can feel the tension". What was done:
- Cut the pause down to ~1s so the video ended exactly at the template length (15.2s).
- Punch-ins at 125% on the question and 145% on the punchline. Keyframed zoom 100→135% on "tension".
- Pop-ups: goats.jpg on the question, delly.png on the punchline, laugh.png at 45% on the laugh. Swoosh SFX under each pop-up, shock SFX on the punchline, sudden-suspense on "tension".
- BG song: kai-cenat-suspense at −12 dB.
- Auto captions mishear names ("Delova"), so fix them in the Captions list.
