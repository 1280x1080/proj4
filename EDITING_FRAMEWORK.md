# Editing framework: retention and entertainment layer

Added 2026-12-16. This is an extra layer of editing judgment on top of the existing rules. It does not replace them.

## Priority (when two rules disagree)

1. Client brief / campaign rules (`gentlemonster/BRIEF.txt`, BYB camp rules, `CAPTION_RULES.txt`).
2. Campaign editing guides (`byb/BYB_EDITING_GUIDELINE.txt`, the on-screen text guide, the song guideline).
3. The user's style notes (BYB in its guideline, Gentle Monster in the section at the bottom of this file).
4. This framework.
5. Render rules (`CLAUDE.md`, `RENDER_OPTIMIZATION_PROMPT.txt`, `RENDER_RULES.txt`) always apply.

Already covered elsewhere, so not repeated here: cutting dead air and stutters, the ear test, cutting between words, never cutting mid-sentence, hiding jump cuts, a visual change about every 3 s, titles without spoilers, music under dialogue, minimum length, and never inventing dialogue.

## 1. Picking the moment and the take

- Before choosing, read the transcript AND look at frame sheets around every candidate line. Choose by expression, timing, delivery and real reactions, not by which take comes first.
- Write the story before cutting: hook (first 1-3 s), setup, build-up, payoff, reaction. If a clip has no payoff, don't use it.
- The hook is the strongest thing in the clip: a face, a reaction, a surprising line or a curiosity gap. Never a spoiler.
- Check who is who in every new clip. Name only people you have confirmed.

## 2. Visuals

- Every visual has a reason, starts on the exact word or frame it refers to, and leaves when that moment is over.
- Never cover a face during the key reaction. Pop-ups go under or beside the face.
- Variety: don't use the same effect twice in a row, and don't use the same pop-up type more than about twice per video.
- Full-screen visuals only where they move the story, and only from allowed resources. BYB: EDITING RESOURCES V2 only. Gentle Monster: no b-roll; image pop-ups are fine.
- Plain jump cuts are fine. Not every cut needs an effect.

## 3. Zooms and framing

- Punch-ins land on key lines, jokes and reactions, not on every sentence.
- Zoom toward the point between the eyes. Normal framing stays nose-centred (BYB rule).
- Use a zoom-out only to show context, such as the person reacting or the card on the table.

## 4. Comedy and timing

- Keep a short beat (about 0.2-0.4 s) before a punchline when it makes the joke land. Don't cut it away.
- On the biggest payoff, drop the music for a moment (duck or cut for 0.5-1 s) so the line or reaction hits. Use it at most once per video.
- Keep awkward silences and spontaneous reactions when they are funny.
- Memes only when they match what is really happening. Not every moment needs one.

## 5. Text

- BYB: typed action captions are allowed but kept to at most about 3 per video. Each one must add a joke or context, never repeat what is obvious on screen.
- Gentle Monster: only the approved on-screen line. No extra text labels (spoken-word captions are fine).
- Highlight only the important words. Everything must be readable on a phone.

## 6. Sound

- Fewer sfx, each with a purpose. Never the same sfx twice in a row.
- Music matches the mood. Don't switch songs because the topic changes.
- Dialogue always clear, music still noticeable (song guideline).

## 7. Ending

- End on the payoff or the reaction, never mid-explanation.
- Where it fits, the ending ties back to the hook (the question gets its answer, the bleeped name gets revealed).

## 8. Final check on the exported file

Before sending, check the rendered file, not the plan:

- Frame sheet every ~1 s: framing and cropping, no stream overlays or chat, no black frames, pop-ups on time and not covering faces, text readable and not cluttered.
- Transcribe the exported audio: the conversation must make sense, with no cut-off words and the music not covering speech. Loudness about -14 LUFS.
- Length and aspect ratio (1080x1920, 30 fps; BYB at least 15.5 s).
- Spelling of captions and titles. The captions must match what is actually said.

Limit: audio can't be listened to directly, only checked by transcribing it and measuring loudness.

## 9. Learning from feedback

- Sort every note into "this video only" (fix it and don't save it) or "permanent" (save it).
- Permanent notes update the existing rule in the right file instead of adding a copy.
- After each feedback round, tell the user which permanent rules were added or changed.
- If a note is unclear, ask.

## Gentle Monster x Google (Gemini Core): user style notes

These are collected from the user's feedback, Dec 2026.

- Every video opens on a creator's face (they're famous, the face is the hook), with a purple flash and the awkward sfx.
- The eyewear is always the focus. The user's red curved arrow (white outline) points at the glasses.
- When Gemini is processing, show the loading spinner and the loading sfx (no text label, because of the brief).
- Green flash with ding/correct on good moments. Red flash with shock/huh/fahhh on jokes. The flash peak lines up with the sfx peak.
- Image and emoji pop-ups rise out from behind the caption text (fade in while moving up). Meme slams are a sudden BOOM.
- No b-roll and no freeze frames.
- Mirror some parts, but never shots with readable text.
- Cut out boring bits, but never cut a sentence early or change its meaning.
- On-screen title in BYB style: big, lines filling the width, sitting right above the video, no slide animation. Highlight words in red, lime, yellow or blue.
- Only the approved on-screen line. No extra action labels.
- Music from the BYB x Trevor BGSONGS folder, following its song guideline (instrumental parts; Say Goodbye 10-12 dB under the voices). Loud enough to hear.
- Title = the approved on-screen line + skull emoji. Description = one long approved caption, word for word.
