---
type: guide
summary: 'Full procedures, kept out of AGENTS.md so the rules file stays under the Codex 32 KB limit. AGENTS.md keeps the rules; this file keeps the how.'
---

# Agent reference

> [!back]
> ← [[AGENTS]] (the rules; read that first)

When AGENTS.md says "full steps in the Agent reference", they are here.

## Operations (ingest, query, lint, promote)

**Ingest** (a ChatGPT or Claude data export)

Only chats the owner approves are added. Nothing is imported automatically.

**Chat attachment default (owner preference):** Save readable notes and full Markdown text transcripts. Do not automatically import photographs, screenshots, generated images, PDFs, spreadsheets, downloads, ZIPs, `.dat` files or raw export JSON into the vault. Keep those in the original chat/export archive outside the vault, and link to the original chat for details. Copy a particular attachment only when the owner specifically requests it. Existing raw text transcripts remain unedited, including historical attachment references.
0. List every conversation in the export in `agent/outputs/import-candidates-YYYY-MM-DD.md`: one unchecked box per chat with title, date, app, project and a one-line description. Stop and ask the owner to tick the ones to keep. Import only ticked chats; skip the rest without writing their content anywhere in the vault.
1. Store each conversation unedited in `sources/chats/<app>/raw/` as Markdown, named by title with a short ID suffix. `<app>` is `chatgpt` for ChatGPT and Codex, `claude` for Claude and Claude Code.
2. Create or update one note per conversation (template: [[system/templates/Chat capture]]). Where it goes, and its `kind`:
   - Regular chat → `sources/chats/<app>/`, `kind: chat`.
   - Chat inside a ChatGPT or Claude project → `sources/chats/<app>/projects/<Project name>/`, `kind: project`, `chatgpt_project: <Project name>`, `cssclasses: [project-chat]`.
   - Claude Code or Codex session → `sources/chats/claude/code/` or `sources/chats/chatgpt/codex/`, `kind: code`, `cssclasses: [code-session]`. **Use [[system/templates/Code session]], not Chat capture** (see "Code sessions" below).
   Each project folder has a hub note `<Project name>.md` (`type: chat-project`, `cssclasses: [project-chat]`): one line on what the project is for, its uploaded documents by name, a list of its chats (a search block on the folder), and `## Insights across this project`, refreshed when chats are added.
   The note has with `source` (`chatgpt`, `codex`, `claude` or `claude-code`), the exact original URL, `chat_id`, and `transcript` linking its raw file.
3. Fill the chat note in this order (template: [[system/templates/Chat capture]]). Right under the title, a link line: `> [!link] [Open in <App>](<url>) · [[<transcript path>|Full transcript]]`. Then the owner's sections:
   - `## About`: **Started as** (what the chat was first about) and **Turned into** (what it ended up being about; write "same" if it didn't drift). Also set the `about` property to one line.
   - `## Main insight`: the single most useful takeaway, 1–2 sentences. Also set the `main_insight` property. **Main insight rule (applies to single saves and bulk imports):** write the sentence the owner would want to retrieve, in your own words. Never paste a quote as the insight (no "Chat excerpt: …"). Keep any qualification that would change what the owner believes or does. When an action is only reported by the assistant ("I changed…", "I removed…"), say who reported it and that it's unconfirmed unless a real check is in the chat. Pick the opening by what the chat is: a decision, a method, a finding, an open question, or just a pointer. The `main_insight` property and the `## Main insight` section say the same thing.
   - `## My highlights`: an empty section (with its hidden `%% … %%` hint) right after Main insight. **The owner's own space: AIs never write, edit or move anything in it.** The same applies to `## My notes and highlights` in project notes. And to `## Scope of this vault` on Home, to [[system/How I like to work]], and to any `> [!mine]` callout anywhere (the owner's comments inside AI-written notes): read them, never edit them unless asked. **Who wrote it:** when an AI adds text inside a note that is mostly the owner's (project notes, Home, Inbox, kept how-tos), it goes in an `> [!ai]` callout. When updating a note, keep it exactly as it is.
   - `## Prompts and answers`: one `###` heading per owner prompt, in order, titled `N. <3–6 word label>`. Under it, the prompt verbatim as a `>` quote (if over ~120 words, quote the first lines, then "… (full prompt in transcript)"), then the condensed answer: a de-bloated version of the reply that keeps **all** substance (every option, approach, tool, list item, step, recommendation, number, decision and caveat; tables when things are compared) and drops filler (greetings, "I'll check…", tool narration, repetition, hedging, source lists). Follow-ups that only tweaked a file get one line on what changed. Skip trivial turns ("thanks", "ok", "continue") and note how many were skipped.
   - `## More`: everything else, below the owner's sections: `### Other insights`, an `> [!warning]- Unverified` callout for factual claims the assistant made (numbers, dates, studies, quotes, medical/legal/financial specifics) without a cited source, `### Next actions` (explicit ones only), `### Original chat`.
   **Compact mode** for very long chats (roughly 50+ prompts or 150,000+ characters), set `depth: compact`. After About and Main insight, use instead:
   - `## End result`: what the chat actually produced or decided by the end: files, setups, final answers, decisions. Concrete.
   - `## Key insights from the whole chat`: 5–8 bullets drawn from the entire conversation, not just the end.
   - `## Turning points`: only the 3–6 prompts that changed direction, each as a `>` quote plus its condensed answer. End result and key insights keep the same full substance (every option, list, decision, number).
   - `## More`, as above. Note how many prompts were not listed. The full transcript stays in `raw/`.
   Otherwise `depth: full`.
   When updating an existing note, never delete earlier text: add new prompts to the list and append dated additions under `## More`.
   **Code sessions** (Claude Code, Codex) use their own lighter format (template [[system/templates/Code session]], example in `system/template examples/`):
   - Sections: link line · `## About` (**Goal**, **Outcome**: worked / partly / failed) · `## Main insight` · `## My highlights` (owner only) · `## What I asked` (`### N. <label>`, prompt verbatim, then what was done: files changed, commands, result) · `## Decisions` (and why; rejected options) · `## What broke and the fix` · `## Prompts that worked` · `## Where` (repo/folder, files touched, commands worth keeping) · `## More`.
   - Properties as a chat note, plus `repo`, `outcome` (`worked` / `partly` / `failed`) and `coding_vault` (link to the project in your coding vault, when one exists).
   - **Slim transcript**: in `raw/`, keep only the owner's messages and the AI's final reply for each turn, verbatim. Leave out tool calls, command output, file contents and diffs. Put this line at the top: `Slim transcript: tool calls, output and diffs omitted. Full session: <url>.`
   - **Where it belongs**: sessions about the owner's own systems and tools (this vault, plugins, skills, setup) get a full code-session note here. Sessions that build an actual coding project get a short note here (About, Main insight, Outcome, Where) with `coding_vault` linking the project; the project's own notes belong in your coding vault.
   - **Getting them**: Claude Code: the owner picks sessions; read them from claude.ai, read-only. Codex: from the session files in the owner's `.codex` folder once they connect it, or from an export. Same approval rule as chats: only sessions the owner picks.
4. Draft reusable prompts found in the owner's own messages into `agent/outputs/prompt-candidates/`, and practical how-tos (setups, workflows, steps that worked) into `agent/outputs/howto-candidates/` using [[system/templates/How-to]] with `tested: false` — never directly into `shelves/prompts/` or `shelves/howto/`.
5. Link and synthesize (all in `agent/`):
   - Set each chat's `topics` to links to AI topic maps in `agent/topics/` (create a map when a new topic appears) and add the chat to that map's list and summary.
   - Add unresolved questions from the chat to [[agent/questions/Open questions]], under its topic, linking the chat.
   - Update or create theme pages in `agent/wiki/` when 2+ chats share a pattern.
   - Draft idea candidates into `agent/outputs/idea-candidates/` (template [[system/templates/Idea]]) and question candidates into `agent/outputs/question-candidates/` (template [[system/templates/Question]]) for the owner to promote into `shelves/ideas/` / `shelves/questions/`.
6. Update [[agent/index]], then append to [[agent/log]].
Re-running an ingest must not create duplicates. Identify chats by `chat_id`, then URL — never by title.

**Query** — answer from [[agent/index]] and wiki pages first, then raw sources. Cite the notes used. File answers worth keeping into `agent/outputs/` and log them.

**Lint** (on request) — report duplicate concepts, contradictions, stale summaries, orphan pages, missing sources and pages grown too broad, into `agent/outputs/`. Include the three-test health check: **retrieval** (can a chat be found by what it was about, months later?), **synthesis** (can an idea be followed across chats via topics, wiki and links?), **maintenance** (would everything still read fine with every community plugin off?). Fix only agent-owned files.

**Promote** (on request) — the owner names an agent note. Ask what part deserves to become *their* knowledge, draft it in plain language in `agent/outputs/`, keep a link to the source, and move it into a personal folder only when told to.


## What lives where

- **Scope:** AI chats, AI searches and research, research papers and reports (`sources/papers/`, template [[system/templates/Paper]]), and finds from X or the web. General reading and the owner's own writing belong in your notes vault.
- **Finds** (posts, threads, repos, pages from the owner's feed, mostly X, kept for their projects, workflows and setups) go in `sources/finds/`, one note each (template [[system/templates/Find]], hub [[sources/finds/Finds]]): `type: find`, exact URL without tracking parameters, author, `## The post` with the captured text **word for word** as a quote, `## My take` (the owner's own words from the capture, then owner-only), and one `> [!ai] Why it matters` box. Never invent a post's text: if only a link or title was captured, say so (X links can't be opened by AIs). A find joins a project through `projects`, like chats; the project note lists its finds and keeps `## Ideas`, where AI-proposed ideas stay in an `[!ai]` box until the owner accepts them. Finds come in through Inbox (or when handed over); filing one needs the owner's tick like any capture. When filing a find, set `find_type`, `area` (AI, CS or Other) and **one** `category` from the fixed lists (AI: Agents and orchestration; Coding with AI; Prompting; Skills, plugins and MCP; Memory and knowledge bases; Models and releases; Local and open-source AI; Design and media with AI; Writing and research with AI; Automation and workflows; Safety, evals and limits; AI apps and tools. CS: Learning and roadmaps; System design and interviews; Frontend and UI; Backend, APIs and data; Dev tools and CLI; Security; Open-source repos); if none fits, propose a new category to the owner instead of inventing one. For tools, also set `tool_kind` (one of: skill · plugin · MCP server · connector · ChatGPT app · browser extension · Obsidian plugin · CLI tool · agent harness · bot · app or service · library or repo · model · prompt · website · mixed) and `works_with`; definitions in [[shelves/howto/AI tool types]]. Don't call something a skill, plugin, MCP server or connector unless the source says which. Finds from X link [[sources/finds/X bookmarks]] in their top line. **Quotes and excerpts** (including excerpts of AI answers) don't become finds: append them, word for word with who and where, to [[sources/finds/Quotes and excerpts]] under the right heading; never edit or remove existing entries there. Never set the owner's `useful` score. Digests, rankings and "which finds help with X" follow [[system/prompts/Review finds]] and never change the finds.
- **Grok** is the third app, next to ChatGPT and Claude. Grok **chats** go in `sources/chats/grok/` (`source: grok`, transcripts in `raw/`), saved like any chat (share link `grok.com/share/…`, pasted text, or an export). Grok **search and bot outputs** go in `sources/searches/` with `source` containing `grok`. When the owner asks, the best individual findings from a Grok output become finds with `found_via: '[[<the Grok chat or search note>]]'`; they show on [[Grok home]] and in the AI/CS/X hubs. Hub: [[Grok home]].
- **Searches are not chats.** AI search outputs and research reports go in `sources/searches/` (originals unchanged in `raw/`, one search note per question). How to file them, including later rounds and duplicates: [[system/prompts/Sort my inbox]] (the only copy of the filing rules).

- Chats with AI — everyday questions, life research, building this vault — go in `sources/chats/chatgpt/` (ChatGPT, Codex) or `sources/chats/claude/` (Claude, Claude Code). Beyond the app, classify them with `topics`, not more folders. Each app has a hub: [[ChatGPT home]], [[Claude home]].
- A question being researched (for life or for knowledge) is a note in `shelves/questions/`; its sources link to it.
- Practical know-how — how something was set up, a workflow that worked — becomes a note in `shelves/howto/` once the owner keeps it.
- Deep research and article writing live in a separate vault, not here.

