---
type: guide
summary: "Sorting captures: each capture is a note in inbox/captures/; follow the owner's goes_to where set, propose the rest, file only what's ticked."
aliases:
- 'Sort rules'
---

# Sort my inbox

> [!info] The only copy of the filing rules. AGENTS.md, Agent reference and the Claude skills point here; change rules here, not there.

Run this only when the owner asks ("sort my inbox"). Never sort on your own. Rules: [[AGENTS]].

0. **Split first.** If anything was pasted or appended under `## New captures` in [[inbox/Inbox]], copy it word for word into `inbox/archive/YYYY-Www.md`, then make one note per capture in `inbox/captures/` from [[system/templates/Capture]] (one post, link or thought each; text next to a link belongs to it; lines starting `me:` or written to you are the owner's own notes and go under `> [!mine] My note` on the capture they're about). Then remove the split text from Inbox.
1. **Read** every note in `inbox/captures/` with `status: new`.
   **Requests first.** A capture with `goes_to: request for AI`, or one that reads as an instruction rather than something to keep ("add to a note about…", "there should be a note on…", "make…"), is a task for the AI, not a find. List these at the top of the proposal as tasks, with what you'd do; do them only on the owner's yes. When done, set `status: filed` and add `Done → [[<what changed>]]`.
2. **Follow the owner's marks.** Captures from the capture form carry `mark` (none / important / to review / both): turn it into `important: true` and/or `review: to review`; `goes_to: leave for AI` means unset. If `goes_to` is set, file it there without asking. Keep `project`, `important` and `review` on whatever you create. If the owner's own note says something is important or to review, set `important: true` / `review: to review` and say so in the log.
3. **Propose the rest** in the chat (and in `agent/outputs/sort-YYYY-MM-DD.md`), one row per capture: the capture, where it would go, why.
   | Kind | Suggested place |
   |---|---|
   | Chat | Save it with [[system/prompts/Save this chat]] (capturing it counts as approval to save that chat) |
   | Search result | A note in `sources/searches/` |
   | Paper or report | A note in `sources/papers/` (template [[system/templates/Paper]]); the AI summary only in its `[!ai]` box |
   | Find from X or the web | A note in `sources/finds/` (template [[system/templates/Find]]): the captured text word for word, the owner's own words into **My take**, `projects` set if the capture names one (`→ Project name`) or it clearly fits, and the idea added to that project's `[!ai]` Ideas box |
   | Prompt | A draft in `agent/outputs/prompt-candidates/` |
   | Question | [[agent/questions/Open questions]] under its topic, or a question candidate |
   | Vault idea | A next action in [[projects/Improve this vault]] (with the owner's OK; it's their note) |
   | The owner's own thought | **"yours"**: stays put. Never route anything to your notes vault |
   | A clear final answer (best pick, proven tip, trusted prompt, decision) | Also suggest **"keeper?"**: a draft in `agent/outputs/keeper-candidates/`; it goes to `shelves/keepers/` only if the owner says keep |
   When nothing fits, suggest **"new note: <name>"** or **"new project: <name>"**. Mark unclear items **"?"** and ask.
   **Saved X posts from Grok** (`topic: 'Saved X posts'`): each finding is a candidate find. When filing one, put its Main insight in the find's `about` and Why it matters, and copy the post (with its thread) **and its folded Quoted post, Replies worth reading and Details callouts unchanged** into `## The post`. Skipped and Couldn't-open lists stay in the original file only.
   **X links without their text** (a capture that is only an x.com link, or a link with too little text to know what the post says): sort them as usual from what is there, never guessing the post's content. Then, every time, list them in the chat and ask: *"N X links have no post text. Extract them first? Paste them into an AI that can read X (e.g. Grok), ask for each post word for word with its thread, save the file into inbox/captures, and I'll fill in these notes."* Do what the owner answers; if they say no, file the links as they are.
4. **Wait for ticks.** Apply only ticked rows (and every capture with `goes_to` set). For each: create or append at the destination, then on the capture set `status: filed` and add a line `Filed → [[<destination>]]`. Never delete a capture.
   **Finds:** set `find_type`, `area` and one `category` (tools also `tool_kind` and `works_with`, see [[shelves/howto/AI tool types]]) (fixed lists in AGENTS.md); a resource list stays one find, with an `[!ai]` box naming the 3–5 items that fit the owner's projects. **Quotes and excerpts** go straight into [[sources/finds/Quotes and excerpts]], not into finds.
5. **Archive:** filed captures stay in `inbox/captures/` with `status: filed` (they drop off the board). Once a month, move filed ones older than 30 days into `inbox/archive/captures/`.
6. **Rebuild and log:** run `python3 system/scripts/build_index.py` (rebuilds the index; Home's Inbox list is live), then append `## [YYYY-MM-DD] sort | N captures (<tool>)` to [[agent/log]].

**Where things go:** each item keeps one home in its usual folder (by kind). Add to a note already there before making a new one, then link it from the deepest branch it fits in the tree at [[agent/topics/Topics]]; a note may be linked from two branches. A new topic map goes under the branch it fits.

**Duplicates:** before filing AI research files, compare checksums with each other, with the zip's contents and with `sources/searches/raw/`; store each file once and report what was a duplicate. If a file's frontmatter is broken (e.g. `status: new---` on one line), store it unchanged and tell the owner.

**AI research files** (a capture with `goes_to: search` from Grok or another AI, usually many findings): `goes_to` is already set, so file it without asking.
1. Move the file **unchanged** to `sources/searches/raw/` (it is the original; never edit it afterwards).
2. Write one search note from [[system/templates/Search]] that links the raw file: About, Main insight (the main insight rule), End result, Key insights, **Where sources disagree** (if the file has it), Turning points (its further leads), and the coverage limits under More. Carry `search_by`, `period` and the Grok `url` into the note.
3. Don't make a find per card. Propose finds only for the 3–5 findings the owner would act on (AI and CS topics), and a **keeper?** draft when the file is a ready-to-use list (e.g. places, picks). Other topics (food, cars, cities, ideas) stay inside the search note.
4. Set `topics` to the matching AI topic maps (e.g. Food and cooking, Travel and places).
5. **Later iterations** (`iteration` above 1, or `builds_on` set): don't make a second search note. Add the new raw file to the existing note on that topic, update its End result and Key insights, and note under More what changed in this iteration. Older raw files stay as they are.

**Feed digests** (a pasted Grok automation result, or several picked posts): save as one note in `sources/feeds/` from [[system/templates/Feed digest]] (`<YYYY-MM-DD> <topic id>.md`), not as separate finds. **"file my feed picks"**: for each ticked pick in a digest, make a find (template [[system/templates/Find]], `found_via` linking the digest, category set) and mark the pick with an arrow and a link to the new find in the digest; then set the digest's `status: filed`.

**The owner's own plans and specs** ("add this", "add as fit", a plan or setup file they wrote with an AI):
1. File word for word in `shelves/howto/` with frontmatter (`type: guide`, `about`, `kit`, `projects`, `cssclasses: [note-search, wrap-code]`, short aliases) and one `[!note]` line on top saying it's the owner's and where its companion files are.
2. A superseded or full-length older version goes to `system/archive/`, never deleted.
3. In the project it serves, add a section with an `[!ai]` summary box ("the plan's own words win") and the plan's recommended order as tick boxes.
4. Link it from related search notes, topic maps and the tree at [[agent/topics/Topics]].

**"Make a note or project about X":**
1. Check what the vault already has on X and build on it.
2. Research anything current on the web; keep every source link.
3. A project goes in `projects/` in the house shape: hub class, back link, Outcome, Next action (tick boxes), My notes and highlights (left empty), the content, Supporting notes, Decisions (left empty), Done when, Sources. Leave `rank`, `now`, `review` and `priority` blank; set `important` only if the owner asked.
4. Money and investing: set out what different people argue, with the objections; no recommendations.

