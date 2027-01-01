# Comment form (every batch, user 2027-01-01)
One private page, "Video comments": every video of the batch with a comment box, buttons for the usual notes (they add the time), "Post it / Fix it / New video", and "Send to Claude". Saves by itself.

## Send it with a batch
1. `python3 handoff/review_form/build.py deliver/<batch> <scratchpad>/form "Campaign, set 3" notes.json` (notes = one line per video: what it is or what changed). New empty output folder every time.
2. Find the page: `list_artifacts` with query "Video comments" (it is the user's own, its link is never committed). `get_artifact` gives the version, `list_files` the old files.
3. Read and log comments of the old batch first. Then `publish_files` with slug, base_version, `mode: "replace"`, all files of the folder, label = batch. The database and its comments stay.
4. No page there: publish without slug (title "Video comments", icon "video"), then `declare_capabilities` `{"db": {}, "comments": {}}`.
5. Videos in chat as always, then one line: the form is ready. It stays private, never change who can see it.
Limit 64 MB per batch (10 videos = 22 MB).

## Read the comments
- "Send to Claude" wakes the chat with a thread: `read_comments` with that thread. Long ones are cut there, so always read the database too: `db_query`, collection `comments`, where `batch` = id from `batch.json`. Document: n (01, 08b, all), verdict (post / fix / new), text with lines like `0:07.3 red flash + boom + fah` (time in the FINISHED video, divide the cut by the speed to find the source second).
- The user writes "done" in the chat: same, read the database. Pasted text from "Copy all": same format.
- Answer in the thread with one line (`reply_comment`), then log and fix as in `.claude/skills/user-edit-style/SKILL.md`.
