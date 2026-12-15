# How this vault works

Distill is your **AI library**: mainly your **ChatGPT, Codex, Claude, Claude Code and Grok chats** (what each was about, its main insight, your prompts and what came back), plus **AI searches and research** you ran with Grok, ChatGPT and others, **papers and reports**, and the occasional **find from X or the web**. The best of it becomes your own **how-tos** and **prompts**. Deep research and article writing live in a different vault.

> [!tip] The short version
> Chats come in only when you approve them → an AI writes a short, scannable note for each → it drafts how-tos and prompts → you keep, edit or skip them.

## The big picture

```text
Your chats (ChatGPT · Codex · Claude · Claude Code)
        │  you approve which ones
        ▼
sources/chats/<app>/raw/   full transcript, never edited
sources/chats/<app>/       one note per chat: About · Main insight · Prompts and answers
   └ projects/<name>/       project chats, with a hub page per project
   └ code/ · codex/         Claude Code and Codex sessions
        │  an AI drafts
        ▼
agent/outputs/             how-to and prompt drafts waiting for you
agent/wiki/                themes that recur across chats
        │  you keep the good ones
        ▼
shelves/howto/   shelves/prompts/   shelves/ideas/   shelves/questions/   ← yours
```

This follows Karpathy's "LLM wiki" pattern (raw sources → AI-maintained wiki → index and log) with Steph Ango's addition: your own notes stay separate, and nothing enters them without your review.

## Where things live

| Folder | What's in it | Who writes it |
| --- | --- | --- |
| `sources/chats/chatgpt/` | ChatGPT and Codex chats. Hub: [[ChatGPT home]] | AI, on import |
| `sources/chats/claude/` | Claude and Claude Code chats. Hub: [[Claude home]] | AI, on import |
| `sources/chats/grok/` | Grok chats. Hub: [[Grok home]] | AI, on import |
| `sources/chats/<app>/projects/<name>/` | Chats from a ChatGPT or Claude project, plus a hub page per project. Marked with a **PROJECT** badge | AI, on import |
| `sources/readwise/` | Your Readwise Reader highlights (Books, Articles, Tweets, Podcasts), synced by the Readwise plugin. Read-only for AIs; the same library also syncs to your notes vault | Readwise sync |
| `sources/chats/claude/code/` · `sources/chats/chatgpt/codex/` | Claude Code and Codex sessions, in a lighter format (goal, outcome, decisions, what broke and the fix) with a slim transcript. Marked with a **CODE** badge. Real coding projects get a short note here linking to your coding vault | AI, on import |
| `sources/chats/<app>/raw/` | Full transcripts, word for word | AI, never edited after |
| `sources/searches/` | **Not chats:** research you ran with AI search (Grok, ChatGPT on X and the web) saved from elsewhere; original in `raw/`. Hub: [[sources/searches/Searches]] | AI, when you hand it over |
| `sources/papers/` | Research papers and reports, one note each, with your highlights and a labelled AI summary | You, or an AI when you hand one over |
| `sources/feeds/` | Optional digests of your feeds by topic. Hub: [[sources/feeds/Feeds]] | A script or an AI, when you ask |
| `sources/finds/` | Occasional finds from X or the web (threads, posts, pages) that belong with your AI chats and research | You, the Clipper, or an AI when you hand it over |
| `inbox/` | Your captures, one small note each in `inbox/captures/`, shown on [[inbox/Inbox]] | You; AIs file them when you ask |
| `shelves/howto/` | Know-how you've kept: setups, workflows, steps that worked | **You** |
| `shelves/prompts/` | Reusable prompts you've kept | **You** |
| `shelves/keepers/` | Your best-of shelf: final findings | **You** |
| `shelves/ideas/` · `shelves/questions/` · `shelves/topics/` · `projects/` | Your own thinking and work | **You** |
| `agent/` | AI drafts (`outputs/`), cross-chat themes (`wiki/`), AI topic maps (`topics/`), open questions (`questions/`), answers from your library (`answers/`), `index.md`, `log.md` | AI |
| `system/` | Guides, templates and examples, table views, clipper templates, prompts, scripts | Setup only |
| [[AGENTS]] | The rules every AI follows here | Setup only |

Folders say what a note **is**. Properties and links say what it **relates to**: use `topics` to group chats by subject, not more folders.

## How a chat gets in

> [!important] Only chats you approve
> Nothing is imported automatically. You either ask for a specific chat, or tick it on a list.

| Way | Best for | Gets full text? |
| --- | --- | --- |
| Say **"save this to my vault"** in a Claude chat (desktop app, linked to this Mac) | Claude chats, anytime | ✅ |
| Ask **Codex** to follow [[system/prompts/Save this chat]] | Chats Codex can see | ✅ |
| **Export** from ChatGPT or Claude → an AI lists every chat with tick boxes → you tick → it imports those | Your backlog; ChatGPT in general | ✅ |
| **Web Clipper** button on chatgpt.com or claude.ai | Grabbing a link quickly | Link only; text arrives with the next export |

Chat imports keep notes and text transcripts. Photos, screenshots, downloads and raw export data stay in the original chat/archive outside the vault; use **Open in ChatGPT/Claude** for details. Import a specific attachment only when you ask for it.

Details: [[system/How to use Distill#Saving chats|Capture chats]].

## What a chat note looks like

```text
# Title
> Open in Claude / ChatGPT · Full transcript   (link line at the top)
## About            Started as … / Turned into …
## Main insight     the one takeaway
## My highlights    yours: what you highlight yourself (AIs never touch it)
## Prompts and answers
### 1. …            your prompt, word for word → the answer, de-bloated: every option, list, step, number kept
### 2. …            (each prompt folds)
## More             other insights · Unverified claims · next actions · link back
```

Very long chats use a **compact** version instead: About · Main insight · **End result** · **Key insights from the whole chat** · **Turning points** (only the prompts that changed direction).

Claims an AI made without a source go in a yellow **Unverified** box. A chat answer is a lead, not a fact.

## Mark anything

Every chat, how-to, prompt and draft has two fields of yours (in the **Properties** block at the top of the note):
- `review`: `to review` · `reviewed` · `skip`
- `priority`: `high` · `medium` · `low`

Marked notes show up on [[Home]] (**Marked to review**) and in the **To review** and **High priority** views in [[Chats]]. AIs never change your marks.

## Your part: keep, edit or skip

1. Open [[Home]] → **Waiting for you** lists new drafts.
2. Keep the good ones: move a how-to into `shelves/howto/`, a prompt into `shelves/prompts/`. Edit them into your own words if you like.
3. Tick `tested` on a how-to once you've actually done it and it worked. **How-tos to test** on Home shows the rest.

Ten minutes a week is enough: [[system/How to use Distill#A ten-minute weekly reset|Weekly reset]].

See a filled-in example of every template: [[system/template examples/Template examples]].

## Finding things

**[[system/Index]]** lists every note with a one-line summary. **[[agent/questions/Questions asked]]** lists every question you've asked in your chats, by topic, each linked to where you asked it. **[[agent/trails/Trails to follow]]** lists the links your chats pointed to (articles, papers, repos, discussions), by topic, to follow up on. All three are rebuilt by scripts.

**Finds hubs:** [[sources/finds/X bookmarks]], [[sources/finds/AI finds]], [[sources/finds/CS and coding finds]], [[sources/finds/Resource lists]] list your finds by source, area and category; quotes and excerpts live in [[sources/finds/Quotes and excerpts]]. Ask for a weekly or monthly digest, a ranking, or "which finds help with X" ([[system/prompts/Review finds]]).

**Keepers:** your best-of shelf in `shelves/keepers/` ([[shelves/keepers/Keepers]]): final findings in any area. Only you change it; AIs only propose candidates.

**Finds:** posts and pages from your feed live in `sources/finds/` (hub [[sources/finds/Finds]]), one note each, and show up on the projects they serve.

**Capture:** the iPhone share sheet, Quick Capture, the capture form (⌘⇧K) and the Web Clipper each make a small note in `inbox/captures/`, shown on [[inbox/Inbox]]; say "sort my inbox" and an AI follows [[system/prompts/Sort my inbox]].

**New AI chat?** Start with [[AGENTS]], then [[system/Handoff]] and [[system/Decisions]].

**Projects** live in `projects/`. A chat joins a project through its `projects` property; the project note lists its chats automatically.

> [!info]- Homes, search and views
> - **[[Home]]**: the live Inbox list, pinned chats, Worth revisiting, Current focus, recently added, waiting drafts.
> - **[[Launchpad]]**: every project and chat with an open ↗ link back into the app. **[[sources/Browse|Browse]]**: everything in one list.
> - **[[ChatGPT home]]**, **[[Claude home]]** and **[[Grok home]]**: each app's chats, all / pinned / by project. **[[Chats]]**: every chat.
> - **Omnisearch** (command palette → *Omnisearch: Vault search*): typo-tolerant search, best match first.
> - **Notebook Navigator**: Apple Notes–style browsing with previews, pinned and recent notes.
> - **Quiet Outline** (right sidebar): jump to any heading in a long note; search headings.
> - **Graph view**: a map of how notes link.
> - **Random note**: open a random old note to revisit it (part of the Weekly reset).
> - Search tip: `section:(word)` finds a word inside one section of a long note; `path:"sources/chats/claude"` limits search to a folder.
> - Fold hotkeys: Settings → Hotkeys → search "fold" → assign *Fold all headings and lists* and *Unfold all*.
> - iPhone: use the share sheet → Obsidian to send a link or thought into `inbox/captures/`.
> - Split a note that grew too big: select a section → command palette → *Note composer: Extract current selection*.
> - Headings fold: click the arrow beside any heading. Command palette → *Fold all headings and lists*.

## Several AIs, one rulebook

> [!info]- How AIs behave here
> Every AI (Claude, Codex, others) reads [[AGENTS]] first. Highlights:
> - Writes only to `sources/chats/`, `agent/`; your folders only when you ask.
> - **Their own area (`agent/`):** add and edit freely; delete only with your OK.
> - **Chat notes:** create for approved chats and add to them; rewriting or deleting needs your OK. **Transcripts** are never edited.
> - **Your folders, `system/` and settings:** nothing without your OK.
> - **Asking:** they name the exact files and the change; one yes covers that list (batches are fine). Suggestions can wait in [[agent/outputs/to-delete]].
> - Never changes your chats in ChatGPT or Claude.
> - Signs every action in [[agent/log]] with its name, e.g. "(codex)".
> - Labels every line on AI pages: `[source]` · `[inferred]` · `[mine]` · `[verified]`, the same labels as your notes vault.
> - Backs up (`agent/backups/`) and shows a sample before any batch change, then runs the health check.
> - Never sends `#sensitive` notes to outside services unless you include them.
> - Work one AI at a time to avoid clashes.

## Note states and properties

> [!info]- Status values and properties
> Chat `status`: `inbox` (waiting), `saved` (kept as a link), `distilled` (note written), `archived` (kept, inactive). These are vault states, not ChatGPT's or Claude's archive.
> `chatgpt_project` holds the project name from **either** app (the key kept its old name). `projects` links to your own project notes.
> Full list: [[system/Property guide]].

## Making it better later, or smaller

Ideas worth adding only when needed (qmd search and more): [[system/Improve later]]. Things that overlap or you may not need: [[system/How this vault works#Scale back|Scale back]].

[[Home]] · [[system/How to use Distill#Getting set up|Start here]] · [[AGENTS]]

## Features

Every feature added to this vault, what it does, and what removing it would mean. **Tick "Remove?" on anything you don't like**, then ask an AI: *"remove the features I ticked in Features"*. It will name the exact files before changing anything. For overlaps only, see [[system/How this vault works#Scale back|Scale back]].

### Structure

| Remove? | Feature | What it does | If removed |
| --- | --- | --- | --- |
| - [ ] | **Chat homes** ([[ChatGPT home]], [[Claude home]]) | One page per app: projects, code sessions, regular chats, pinned | Use [[Chats]] for everything |
| - [ ] | **Per-app chat folders** (`sources/chats/chatgpt/`, `claude/`) | Keeps each app's chats apart | All chats back in one folder; views still work |
| - [ ] | **Project folders + hub pages** (`…/projects/<name>/`) | Project chats grouped, each project with a summary page | Project chats become regular chats (project name stays as a property) |
| - [ ] | **Code folders** (`claude/code/`, `chatgpt/codex/`) | Claude Code and Codex sessions kept apart | They join regular chats |
| - [ ] | **Finds from X and the web** (`sources/finds/`) | Occasional threads, posts or pages that belong with your AI research | They'd go to your notes vault instead |
| - [ ] | **Searches** (`sources/searches/`) | AI search outputs you saved elsewhere (e.g. Grok on X), kept apart from chats | They'd go to your notes vault or your coding vault instead |
| - [ ] | **Raw transcripts** (`…/raw/`) | Word-for-word text copy of every imported chat | Notes keep summaries only; nothing to check against |
| - [ ] | **Text-only chat imports** | Images, downloads and export data stay in the original chat/archive; a specific attachment is copied only on request | Attachment handling needs a separate choice for each import |
| - [ ] | **How-tos** (`shelves/howto/`) | Practical know-how you keep, with a `tested` box | Keep how-tos as ideas or not at all |
| - [ ] | **Prompt library** (`shelves/prompts/`) | Reusable prompts you keep | Prompts stay inside chat notes only |

### Chat notes

| Remove? | Feature | What it does | If removed |
| --- | --- | --- | --- |
| - [ ] | **Link line at the top** (🔗 Open in… · Full transcript) | One click back to the chat and the transcript | Link stays at the bottom and in properties |
| - [ ] | **About** (Started as / Turned into) | What the chat was and became | Note starts with the main insight |
| - [ ] | **Main insight** | The one takeaway | — |
| - [ ] | **My highlights** | Your own section in every chat; AIs never write in it | Highlights stay as ==marks== in the text only |
| - [ ] | **Prompts and answers** | Each prompt word for word + the full de-bloated answer | Back to short takeaways, or summary only |
| - [ ] | **Compact mode** for very long chats | End result + key insights + turning points | Long chats get the full prompt list |
| - [ ] | **Unverified box** | Lists claims a chat made without a source | Claims sit in the text unmarked |
| - [ ] | **PROJECT / CODE badges** | Coloured label on the title of project and code chats | Only the folder and property show it |
| - [ ] | **Properties shown at the top** | All fields visible in each note | Hidden; see them in the Properties side panel |
| - [ ] | **Review / priority marks** (yours) | `to review` · `reviewed` · `skip`; `high` · `medium` · `low` | Fields and their views go |

### AI layer (`agent/`)

| Remove? | Feature | What it does | If removed |
| --- | --- | --- | --- |
| - [ ] | **AI topic maps** ([[agent/topics/Topics]]) | Topics with summaries and source links, kept up to date | Use your own `shelves/topics/` only |
| - [ ] | **Readwise sync** (`sources/readwise/`) | Your Reader highlights in the vault, with properties so Bases and search can use them | Keep them only in Readwise or only in your notes vault |
| - [ ] | **Code session format** ([[system/templates/Code session]]) | Lighter notes for Claude Code and Codex sessions: goal, outcome, decisions, fixes, prompts that worked; slim transcripts | Use the regular chat format |
| - [ ] | **Mac capture: Web Clipper → Inbox** (`system/clipper/to-sort-clipper.json`) | One click adds the page or post (and any selected text) as a capture note in Inbox | Paste into Inbox by hand |
| - [ ] | **Capture form** (QuickAdd, ⌘⇧K, [[system/templates/Quick capture form]]) | Asks where a capture goes and how important it is | Captures arrive unmarked |
| - [ ] | **Papers** (`sources/papers/`, [[system/templates/Paper]]) | One note per paper or report: why you saved it, the main finding, limits, your highlights, a labelled AI summary | Keep papers as finds or in a reference manager |
| - [ ] | **Feeds** ([[sources/feeds/Feeds]], `x_feed_digest.py`) | Optional digests of X by topic; the picks you keep become finds | Bookmark posts by hand |
| - [ ] | **Answers** ([[agent/answers/Answers]]) | Questions you ask about your own library, answered from it, one note each | Answers stay in the chat |
| - [ ] | **Monthly check** ([[system/prompts/Monthly check]]) | On request: a report-only health check of the AI layer and 5–10 chats worth revisiting | Lint on request only |
| - [ ] | **Important and To review shelves** ([[shelves/Important]], [[shelves/To review]]) | Everything you starred or marked to review, from any folder | Search for the marks |
| - [ ] | **Recurring questions** ([[shelves/questions/Recurring questions]]) | Questions worth re-asking every few months, with when you last asked | Re-ask from memory |
| - [ ] | **AI tool types** ([[shelves/howto/AI tool types]]) | What skills, plugins, MCP servers, connectors, apps, extensions and the rest are; `tool_kind` and `works_with` on tool finds; *Tools by kind* view | One "tools" bucket |
| - [ ] | **Grok** ([[Grok home]]) | Grok chats, Grok search and bot outputs, and the finds pulled from them, next to ChatGPT and Claude | Keep Grok outputs only as searches |
| - [ ] | **Launchpad** ([[Launchpad]], `build_launchpad.py`) | Every project and chat from both apps, folded by project, with open ↗ links into the app; Active chats on top; rebuilt with the index | Browse the app homes |
| - [ ] | **Find a project or chat** ([[shelves/howto/Find a project or chat]]) | How to find chats with Omnisearch, Notebook Navigator, search filters and the Launchpad | |
| - [ ] | **Finds hubs** (X bookmarks, AI finds, CS and coding finds, Resource lists) | Live lists of your finds by source, area and category; fill themselves | Browse the Finds folder |
| - [ ] | **Quotes and excerpts** ([[sources/finds/Quotes and excerpts]]) | One note for quotes and excerpts, word for word with who and where; AIs only add | Keep quotes in your notes vault |
| - [ ] | **Browse** ([[sources/Browse]]) | Everything in one list, by type or by how finished it is | Use the hubs |
| - [ ] | **Digests and rankings** ([[system/prompts/Review finds]]) | On request: this week's/month's findings, usefulness rankings, or finds that answer a question; never changes your finds | Read finds yourself |
| - [ ] | **Keepers** ([[shelves/keepers/Keepers]]) | Your best-of shelf across all areas; only you change it; AIs only propose; deletions blocked by the commit script unless you confirm | Keep final findings inside chats and projects |
| - [ ] | **Known issues** ([[system/Known issues]]) | Problems found and not yet fixed, with how to fix each; any AI can pick one up | Keep them in the log only |
| - [ ] | **Status counts on Home** (`build_status.py`) | "About N captures waiting" in Inbox and the number of drafts, refreshed on rebuild | Open Inbox to check |
| - [ ] | **Finds** ([[sources/finds/Finds]]) | Posts and pages from your feed as small notes (post, My take, why it matters), listed on the projects they serve, with an Ideas section per project | Paste links into project notes yourself |
| - [ ] | **Notebook Navigator setup** | Reading/Full profiles, shortcuts, property browser, About previews, folder notes, Home as homepage | Navigator's defaults |
| - [ ] | **How I like to work** ([[system/How I like to work]]) | Your preferences, read by every AI at the start, so you don't repeat yourself | Tell each AI yourself |
| - [ ] | **[!ai] and [!mine] callouts** | See at a glance who wrote what: AI additions in your notes, your comments in AI notes | Plain text, no marking |
| - [ ] | **Version history (git)** (`system/scripts/vgit.sh`) | Every AI change is a named commit you can inspect and undo; history kept outside iCloud | Zip backups only |
| - [ ] | **Handoff and Decisions** ([[system/Handoff]], [[system/Decisions]]) | Let any new AI chat pick up the vault: state, open work, gotchas, and why things are built this way | Rely on AGENTS.md and the log only |
| - [ ] | **Weekly sort of Inbox** ([[system/prompts/Sort my inbox]]) | On request, an AI proposes where each iPhone capture goes; you tick; it files them | Sort captures yourself |
| - [ ] | **Hover Editor** (plugin) | Hover a link to one of your notes (hold Cmd) for a popup you can pin, resize, stack and edit, like gwern.net | Built-in Page preview only |
| - [ ] | **Link Peek** (plugin, Mac only) | Hover a web link for a card with its title, description and image; hovering contacts that site | Plain links |
| - [ ] | **Trails to follow** ([[agent/trails/Trails to follow]]) | Links from your chats to read more on, by topic and kind, rebuilt by a script | Search chats for links instead |
| - [ ] | **Project notes** ([[projects/Projects]]) | A project note lists its chats automatically via the `projects` property | Use folders or tags |
| - [ ] | **Questions asked** ([[agent/questions/Questions asked]]) | Every prompt from your chats, by topic, linked to where you asked it; rebuilt by a script | Find old answers by searching chats instead |
| - [ ] | **Open questions** ([[agent/questions/Open questions]]) | Unresolved questions from chats, by topic | Questions stay inside chat notes |
| - [ ] | **Agent wiki** (`agent/wiki/`) | Patterns across several chats (e.g. how you keep building trackers in spreadsheets) | No cross-chat pages |
| - [ ] | **Drafts for review** (how-to, prompt, idea, question candidates) | AI drafts; you keep, edit or skip | AI writes nothing for you to promote |
| - [ ] | **Index and log** ([[agent/index]], [[agent/log]]) | Catalog and history of everything the AI did | Harder to see what changed and why |
| - [ ] | **Import tick-box lists** | You choose which chats come in from an export | Exports import everything (not recommended) |
| - [ ] | **To-delete list** ([[agent/outputs/to-delete]]) | Suggested deletions waiting for your yes | Suggestions only in chat |

### Rules for AIs ([[AGENTS]])

| Remove? | Feature | What it does |
| --- | --- | --- |
| - [ ] | **Approval-only chats** | No chat enters the vault unless you asked or ticked it |
| - [ ] | **Permissions by area** | AI edits freely only in `agent/`; your folders and `system/` need your OK; transcripts never change |
| - [ ] | **"A chat said X" + no source laundering** | AI pages link every claim to its chat; labels for AI inference and verified |
| - [ ] | **Keep guides current** | Any change updates the related guides in the same task |
| - [ ] | **Multi-AI rules** | Read the log first, sign entries, one AI at a time |
| - [ ] | **Line labels** `[source]` `[inferred]` `[mine]` `[verified]` | Every AI line on wiki/topic pages says where it comes from |
| - [ ] | **Backup + sample before batches** | Zip in `agent/backups/`, dry run, then the health check |
| - [ ] | **`#sensitive` tag** | Private notes never sent to outside services |

### Scripts (`system/scripts/`)

| Remove? | Feature | What it does |
| --- | --- | --- |
| - [ ] | **check_vault.py** | Health check: broken links, missing chat fields, unlabelled AI lines, files that won't load |
| - [ ] | **build_index.py** | Rebuilds [[system/Index]]: every note with a one-line summary; also runs `build_status.py` (Home's status line and Current focus) and `build_launchpad.py` |
| - [ ] | **build_questions.py** · **build_trails.py** | Rebuild Questions asked and Trails to follow |
| - [ ] | **add_jump_to.py** | Adds a folded *Jump to* list to long chat notes |
| - [ ] | **x_feed_digest.py** | Optional X digests by topic through the xAI API (your own key, kept outside the vault) |
| - [ ] | **vgit.sh** | Version history kept outside the vault |
| - [ ] | **backup.py** | Zips the vault into `agent/backups/` before batch changes |

### Views and pages

| Remove? | Feature | What it does |
| --- | --- | --- |
| - [ ] | **Home dashboard** | Live Inbox list, Pinned chats, Worth revisiting, "I want to…" tiles, Current focus, Recently added, Waiting for you, Marked to review |
| - [ ] | **Extra chat views** in Saved chats | Per app, per kind, To review, High priority, with Chat link as 2nd column |
| - [ ] | **Template examples** ([[system/template examples/Template examples]]) | A filled-in example of every template |
| - [ ] | **[[system/Improve later]]** | Upgrades to add only when needed |
| - [ ] | **[[system/How this vault works#Scale back|Scale back]]** | Overlaps and leftovers you could remove |
| - [ ] | **Weekly reset** with random revisit | 10-minute routine incl. opening a random old note |

### Plugins and settings

| Remove? | Feature | What it does | Turn off in |
| --- | --- | --- | --- |
| - [ ] | **Notebook Navigator** | Apple Notes–style browser | Settings → Community plugins |
| - [ ] | **Quiet Outline** | Searchable outline for long notes | Settings → Community plugins |
| - [ ] | **Omnisearch** | Typo-tolerant, ranked search | Settings → Community plugins |
| - [ ] | **Style Settings** | Tweak the theme by clicking | Settings → Community plugins |
| - [ ] | **Hover Editor** · **Link Peek** · **QuickAdd** | Link popups, web link cards, the capture form | Settings → Community plugins |
| - [ ] | **Graph view, Random note, Note composer, Slash commands** | Built-in extras switched on | Settings → Core plugins |
| - [ ] | **Fold arrows always visible + calmer callouts** | Apple Notes–style collapsing | Settings → Appearance → CSS snippets (`distill`) |
| - [ ] | **Web Clipper template** (ChatGPT) | One-click save of a ChatGPT chat link | Just don't import it |

### Save routes

| Remove? | Feature | What it does |
| --- | --- | --- |
| - [ ] | **"Save this to my vault"** (Claude skill) | Saves any Claude chat in the full format |
| - [ ] | **[[system/prompts/Save this chat]]** | The same procedure for Codex and other AIs |
| - [ ] | **[[system/prompts/Archive this chat]]** | Paste-in prompt when no AI can reach the vault |

[[Home]] · [[system/How this vault works]] · [[system/How this vault works#Scale back|Scale back]]

## Setup and appearance

### Included

**Things 2.2.4**, by Colin Eckert, is bundled under `.obsidian/themes/Things/`, including its MIT license. The vault selects Things, light mode, a blue accent, readable line length, and an 18 px base text size. No external font installation is required. A small `distill` CSS snippet adds spacing, a wider Home and always-visible fold arrows beside headings. Properties show at the top of each note (fold them with the arrow beside "Properties").

If Things is not active, go to **Settings → Appearance → Themes** and select Things. If necessary, use **Manage**, search Things, and install/update it from the community theme browser. Turn the snippet on/off under **Appearance → CSS snippets**. Change Base color scheme to dark if preferred; Things supports both.

### Core tools, already enabled

| Tool | Purpose |
| --- | --- |
| Bases | Saved-chat views and source library |
| Templates | Reusable note structures, folder `system/templates` |
| Search + Quick Switcher | Full-text search and quick navigation |
| Backlinks + Outgoing links | Follow connected ideas and sources |
| Properties view | Edit metadata consistently |
| Bookmarks | Home, chats, sources, and setup |
| Outline | Navigate longer summaries |
| File recovery | Recover recent local note changes; this is not a backup |

Also enabled: Graph view, Command palette, Slash commands, Random note, Note composer.

### Community plugins

Turn on community plugins once (**Settings → Community plugins → Turn on community plugins**), then install these from **Browse**; their settings are already in the vault.

| Plugin | Purpose |
| --- | --- |
| Omnisearch | Typo-tolerant search, best match first. Needs Obsidian 1.13.3+ |
| Style Settings | Adjust the Things theme by clicking: Settings → Style Settings |
| Notebook Navigator | Apple Notes–style browser: folders on the left, note previews on the right, pinned and recent notes, iPhone-friendly, right-to-left support. Replaces the file list (ribbon icon or *Notebook Navigator: Open*) |
| Quiet Outline | Better outline for long notes: search headings, remembers what you folded, hover previews |
| Hover Editor | Hover a link (hold Cmd) for a popup you can pin, resize and edit |
| Link Peek | Hover a web link for a card with its title, description and image (Mac only; hovering contacts that site) |
| QuickAdd | The capture form (⌘⇧K): asks where a capture goes and how important it is |
| Readwise Official | Optional: syncs your Readwise Reader highlights into `sources/readwise/` |

Add new plugins sparingly: each one can read the whole vault. Ideas for later: [[system/Improve later]].

### Manual step

The [official browser Web Clipper](https://obsidian.md/clipper) is a separate extension. Install it and import the provided JSON as described in [[system/How to use Distill#Saving chats|Capture chats]]. Its browser permissions and vault selection cannot be preconfigured inside a ZIP. The template is stored in `system/clipper/`, not in the core Templates folder.

### Search shortcuts

Open the command palette for **Quick switcher: Open quick switcher**, **Search: Search in all files**, and **Templates: Insert template**. Default platform shortcuts remain available. Try Omnisearch, or search `path:"sources/chats"`, a distinctive phrase, or a conversation URL. The Bases handle property filtering.

### Keep a backup

Back up the whole folder, including hidden `.obsidian` settings and attachments. If the vault syncs through iCloud, avoid editing the same note on two devices at once, which can create conflict copies; deleted files sit in iCloud's Recently Deleted for 30 days.

[[Home]]

### Who wrote it: [!ai] and [!mine] callouts

`distill.css` styles two callouts: `> [!ai]` (grey, dashed edge, bot icon) for text an AI adds inside your notes, and `> [!mine]` (amber, person icon) for your own comments inside AI-written notes, e.g. under an answer in a chat note. AIs never edit `[!mine]`.

### Notebook Navigator

- **Two vault profiles** (switch with the command "Notebook Navigator: Select vault profile"): **Reading** (default) hides raw transcripts, backups and system internals from the sidebar; **Full** shows everything. Hiding is sidebar-only: search, links and AIs still see every file.
- **Shortcuts** at the top: Home, Inbox, ChatGPT home, Claude home, Questions asked, Trails to follow, projects, searches.
- **Property browser:** click `review`, `priority`, `kind` or `source` in the sidebar to list notes by value (e.g. priority → high).
- **Previews** in the file list show each note's `about` (or `main_insight`, `summary`) instead of its first line.
- **Folder notes:** clicking a project folder opens its hub note. Home and the two app homes are pinned; Home is the homepage; calendar off.
- Quiet Outline opens two heading levels deep, so a chat's numbered prompts show as a list.

## Scale back

For a list of **every** feature with a remove checkbox, see [[system/How this vault works#Features|Features]].

The opposite of [[system/Improve later]]: things that overlap or that you may never use. Nothing here is broken. If the vault starts to feel like too much, remove from this list, top down. Ask an AI to do it and it will name the exact files first.

> [!tip] Rule of thumb
> If you haven't touched something in a month, it's a candidate. Turning a plugin off is always reversible.

### Plugins that overlap

| Keep one of | Overlap | If you scale back |
| --- | --- | --- |
| **Notebook Navigator** or the built-in **File explorer** | Both browse your notes | Turn Notebook Navigator off in Settings → Community plugins; the file list comes back |
| **Quiet Outline** or the built-in **Outline** | Both list a note's headings | Turn Quiet Outline off; Outline stays |
| **Omnisearch** or built-in **Search** | Both search text | Keep built-in Search regardless (it has `path:`, `section:` operators); drop Omnisearch if you never open it |
| **Style Settings** | Only useful while tweaking the theme | Turn off once the look is settled |

> [!note]- Built-in features you might not use
> **Graph view** (pretty, rarely actionable) · **Random note** (only for the weekly revisit) · **Canvas** · **Slash commands** · **Note composer**. Switch any off in Settings → Core plugins.

### Pages and views that overlap

> [!note]- Chat views
> [[Chats]] (every chat) overlaps with [[ChatGPT home]] and [[Claude home]]. If you only use the app homes, Chats can go. `Saved chats.base` has many views (all, pinned, by project, inbox, distilled, per app, per kind); unused views can be deleted from its menu.

> [!note]- Your folders vs. the AI's
> `shelves/topics/` vs. `agent/topics/` and `shelves/questions/` vs. `agent/questions/` overlap by design: yours hold your thinking, the AI's are maps it maintains. If you never write your own topic or question notes, you can rely on the AI's and leave yours empty.

> [!note]- Folders you may never use
> `projects/`, `shelves/ideas/`, `shelves/questions/`, `inbox/`. (`sources/finds/` now holds occasional finds from X and the web.) Empty folders cost nothing; delete one only if it's distracting.

### Ways of saving chats that overlap

> [!note]- Four routes, you may need two
> "Save this to my vault" (Claude) · exports (ChatGPT, Claude) · Web Clipper · the paste-in [[system/prompts/Archive this chat]] prompt. Most people only need **save this** + **exports**. The Clipper and the paste-in prompt are backups; their templates can stay unused.

### Files you can delete

> [!note]- Safe to delete when you like
> - The fictional notes in `system/template examples/` and the starter prompts in `shelves/prompts/`
> - `demo/` and `docs/` (the demo vault and the README's picture)
> - The `README.md` in each folder, once you know what the folder is for

### Properties you could drop

> [!note]- Fields that may not earn their place
> `why_saved` (About usually covers it) · `pinned` (only matters if you pin in ChatGPT/Claude) · `status` beyond inbox/distilled · `projects` on chats (links to your own project notes). Removing a property means updating the template, the Property guide and any view that shows it; ask an AI to do it as one change.

### Routines

> [!note]- If upkeep feels heavy
> The [[system/How to use Distill#A ten-minute weekly reset|Weekly reset]] is optional. The minimum that keeps the vault useful: glance at **Waiting for you** on Home now and then, and keep or skip drafts.

[[system/Improve later]] · [[Home]]

## Import checklist

For bringing in a backlog from an export. Only ticked chats are imported.

### ChatGPT

- [ ] Request: ChatGPT → Settings → Data controls → Export data.
- [ ] Unzip the download outside the vault, into a folder the AI can reach.
- [ ] Keep images, attachments and raw export data in that external archive. Import notes and text transcripts only unless you explicitly want a particular file.
- [ ] Ask the AI to import it. It writes `agent/outputs/import-candidates-<date>.md`.
- [ ] Tick the chats to keep (e.g. pinned and project chats).
- [ ] Say "import the ticked chats". Batches of 10–20 keep usage down.
- [ ] Check them in [[ChatGPT home]].

### Claude

- [ ] Request: Claude → Settings → Privacy → Export data.
- [ ] Same steps as above. Claude Code sessions aren't in the export; they're saved one by one with "save this to my vault" or listed through the browser.
- [ ] Check them in [[Claude home]].

### Afterwards

- [ ] Review drafts in **Waiting for you** on [[Home]].
- [ ] If search stops finding things, see qmd in [[system/Improve later]].

[[system/How to use Distill#Saving chats|Capture chats]] · [[Home]]

## Source library

Keep the source close to the thinking it supports.

| Source | Where it goes | Start with |
| --- | --- | --- |
| Chat | `sources/chats/chatgpt/`, `sources/chats/claude/` or `sources/chats/grok/` | Title + original URL |
| Paper or report | `sources/papers/` | Link or DOI + why you saved it |
| Search (AI) | `sources/searches/` | Original text in `raw/` + one search note |
| Find from X or the web | `sources/finds/` | URL + author + useful point; for an X thread, the main posts quoted |

Web pages you keep come in as captures ([[system/templates/Capture]]) and are filed by the sort. Move the new note to its source folder. Store local PDFs and images in `system/attachments/` and link them from the source note.

![[system/bases/Source library.base]]

[[Home]]
