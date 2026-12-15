# Property guide

Keep the keys stable so templates and Bases agree.

| Property | Type | Meaning |
| --- | --- | --- |
| `type` | Text | `chat`, `search`, `search-raw`, `find`, `paper`, `digest`, `capture`, `keeper`, `idea`, `question`, `topic`, `project`, `prompt`, `howto`, `guide`, `wiki`, `answer`, `report` |
| `source` | Text | Chats: `chatgpt`, `codex`, `claude`, `claude-code` or `grok`. Other sources: publication or website |
| `url` | Text | Original conversation or source URL |
| `saved` | Date | Date captured into this vault, YYYY-MM-DD |
| `chatgpt_project` | Text | Exact project name in ChatGPT or Claude; blank when none (key kept for compatibility) |
| `pinned` | Checkbox | Snapshot of the chat's pinned/starred status |
| `status` | Text | Chats: `inbox`, `saved`, `distilled`, `archived` |
| `topics` | List | Prefer links to topic notes; keep spelling consistent |
| `projects` | List | Links to local project notes |
| `why_saved` | Text | What makes the note worth keeping |
| `example` | Checkbox | True only for demonstrations; excluded from live Bases |
| `tags` | Tags | Optional cross-cutting labels. `#sensitive` = private (health, money, family): AIs never send it to outside services unless you include it |
| `search_by` | Text | Searches: which tool ran it and on what (e.g. Grok on your X following list) |
| `origin` | Text | Searches: where the original was saved (e.g. Apple Notes, note title) |
| `destination` | Text | Where a note should eventually live (e.g. `your coding vault`) |
| `kind` | Text | Chats: `chat` (regular), `project` (in a ChatGPT or Claude project) or `code` (Claude Code or Codex session). Project and code notes also get `cssclasses: [project-chat]` or `[code-session]` for a badge |
| `depth` | Text | Chats: `full` (every prompt listed) or `compact` (very long chats: end result + insights from the whole chat) |
| `review` | Text | **Yours.** `to review` · `reviewed` · `skip` (don't need to review). Blank = not decided |
| `priority` | Text | **Yours.** `high` · `medium` · `low`. Blank = none |
| `rank` | Number | **Yours.** On projects: your order, 1 = first. Blank = unranked. Shown in Home's "Pick or rank your projects" |
| `now` | Checkbox | **Yours.** On projects: tick the ones you're working on now; Home's Current focus shows them first |
| `about` | Text | One line on what the note is about. Chats: what the chat was (or turned out to be) about. Guides, how-tos, prompts, projects and answers have one too, so lists and search show a description |
| `aliases` | List | Other names the note can be found by in the quick switcher and search: a name in your other language, or a short nickname ("Maps plan", "City guide"). AIs may add them; they never replace the title |
| `main_insight` | Text | Chats: the single most useful takeaway |
| `chat_id` | Text | Conversation ID from ChatGPT or Claude; the stable identity for imported chats |
| `transcript` | Text | Chats: link to the full transcript in `sources/chats/<app>/raw/` |
| `purpose` | Text | Prompts: what the prompt is for |
| `variables` | List | Prompts: placeholders to fill in |
| `source_chats` | List | Prompts: links to the chats a prompt came from |
| `sources` | List | How-tos and agent wiki pages: links to the notes they draw on |
| `tested` | Checkbox | How-tos: `true` only once you've actually done it and it worked |

For ideas use `draft` or `evergreen`; for questions `open` or `answered`; for projects `active`, `paused`, or `done`; for prompts and how-tos `draft` or `keeper`. Do not use these values for chat statuses unless you also change the Base filters.

In source mode, write lists as `[]` or YAML list items. Quote wikilinks in YAML, for example `topics: ["[[agent/topics/<Topic>]]"]`. Keep booleans unquoted: `pinned: true`. Dates are capture dates, not the conversation creation date.

**Finds** (`type: find`, in `sources/finds/`): `find_type` (post, thread, list, tool, idea, paper), `area` (AI, CS, Other), `category` (one, from the lists in [[sources/finds/AI finds]] and [[sources/finds/CS and coding finds]]), `useful` (yours, 1–5), `source` (x, github, web), `author`, `url`, `about`, `published`, `saved`, `captured_via`, `projects`, `topics`, plus your `review` and `priority`.

**Keepers** (`type: keeper`, in `shelves/keepers/`): `area`, `kind` (pick, tip, prompt, how-to, verdict, list), `verdict` (the finding in one line), `confirmed`, `recheck` (date to check it's still true), `sources`, `status` (current or outdated).

**Tools (finds and keepers):** `tool_kind` (one of: skill · plugin · MCP server · connector · ChatGPT app · browser extension · Obsidian plugin · CLI tool · agent harness · bot · app or service · library or repo · model · prompt · website · mixed) and `works_with` (list: Claude, Claude Code, ChatGPT, Codex, Grok, Obsidian, any). Meanings: [[shelves/howto/AI tool types]].

**Finds:** `found_via` (link to the chat or search a find came from, e.g. a Grok output).

**Everywhere (chats, finds, searches):** `important` (checkbox, yours): a ⭐ mark for things that matter most. Only you set it, except when your own capture or message says the item is important; then an AI may set it and says so in the log.

**Chats:** `ask_again` (checkbox) and `last_asked` (date): questions worth re-asking now and then; listed on [[shelves/questions/Recurring questions|Recurring questions]], oldest first. When a re-asked chat is saved, an AI updates `last_asked`.

**Chats:** `active` (checkbox, yours): puts a chat on the Launchpad's Active list while you're working with it.

**Digests** (`type: digest`, in `sources/feeds/`): `topic`, `topic_id`, `period`, `source` (grok automation, xai-api x_search, pasted), `posts_fetched`, `status` (new → filed). Made by `system/scripts/x_feed_digest.py` or by the sort.

**Captures** (`type: capture`, in `inbox/captures/`): `captured`, `source`, `url`, `goes_to` (find, quote, keep, chat, search, project, skip, request for AI; blank = let the AI propose), `mark` (from the capture form), `project`, `important`, `review`, `status` (new → filed).

**Papers** (`type: paper`, in `sources/papers/`): `title`, `authors`, `year`, `venue`, `url`, `doi`, `about`, `main_finding`, `read`, plus `saved`, `status`, `topics`, `projects` and your `review` and `priority`.

**Answers** (`type: answer`, in `agent/answers/`): `question`, `asked`.

[[Home]]
