---
cssclasses:
- hub
type: guide
summary: 'The shortcuts and habits that help you use the vault. AIs do the upkeep; this page is only what you do.'
---

# How to use Distill

> [!back]
> ← [[Home]]

<span class="lede">AIs keep the vault tidy. This page is just what helps *you*: finding, reading, capturing, marking.</span>

## The five to remember

| Mac | Does |
|---|---|
| **⌘⇧O** | Search everything (Omnisearch): titles first, then what a chat was about |
| **⌘O** | Jump to a note by its title |
| **⌘⇧K** | Capture form: paste or type, pick where it goes and how important |
| **⌘ + hover** | Preview any link without opening it |
| **⌘⌥← / ⌘⌥→** | Back / forward |

## Finding

| Mac | Does |
|---|---|
| ⌘⇧O | Omnisearch. Add `"exact words"` for a phrase, `-word` to leave a word out |
| ⌘⇧F | Obsidian search for exact text and filters: `path:finds` · `[type:find]` · `[important:true]` · `[review:"to review"]` · `tag:#sensitive` |
| ⌘F | Find in the open note |
| ⌘O | Quick switcher (titles) |
| ⌘P | Every command by name |
| ⌘G | Graph |

Transcripts and archives are left out of ⌘⇧F and ⌘O, so each chat shows once; Omnisearch still finds them, ranked last.

## Reading

| Mac | Does |
|---|---|
| ⌘E | Reading ↔ editing |
| ⌘ + click | Open in a new tab |
| ⌘T / ⌘W / ⌘⇧T | New tab / close tab / reopen the last closed tab |
| Click a heading's arrow | Fold or unfold a section |
| Hover the properties box | See all properties (only the useful few show) |

## Writing a little

| Mac | Does |
|---|---|
| ⌘⇧H | ==Highlight== the selection (your highlights feed *My highlights*) |
| ⌘B / ⌘I | Bold / italic |
| Two `[` brackets | Link to a note (then type a few letters) |
| ⌘L | Turn a line into a checkbox, or tick it |
| ⌘N | New note |

## Capturing

- **⌘⇧K** (or the QuickAdd icon) → the capture form. The quickest way to also say *where* and *how important*.
- **Paste** into [[inbox/Inbox|Inbox]] under *New captures*, blank line between items. Start your own thoughts with `me:`.
- **iPhone share sheet** → Obsidian → new note. **Mac browser** → Web Clipper button.

## Marking (the only properties worth touching)

⭐ `important` → [[shelves/Important|Important]] · `review: to review` → [[shelves/To review|To review]] · `pinned` → top of Home · `active` → Current focus · `ask_again` → [[shelves/questions/Recurring questions|Recurring questions]] · `useful` 1–5 on finds.

## iPhone

- **Quick capture from anywhere** (Lock Screen, Control Center, share sheet): Obsidian's own Quick Capture with three Locations, set up in [[shelves/howto/Quick capture on iPhone]].
- **Swipe from the left edge:** files and folders. **Swipe from the right edge:** outline of the open note.
- **Pull down on a note:** opens the **Capture** form (already set for the whole vault). To change it: Settings → Mobile → *Pull-down action*.
- **Toolbar:** *QuickAdd: Capture* and *Omnisearch* are already on it (Settings → Mobile → Manage toolbar options).
- **Tap and hold a link:** preview it.

## Ask an AI

What to ask beyond upkeep (ask your library, briefings, "have I asked this before?") with copy-paste prompts: [[system/Using AI with Distill]].

Upkeep phrases that work everywhere: "save this chat" · "sort my inbox" · "file my draft picks" · "keep this" · "run the monthly check" · "what's waiting for me?"

## Getting set up

Five steps, once. Then read [[system/How this vault works]] for the full picture.

Want to see it filled in first? Open the demo vault: `demo/Distill-demo.zip` (see [[demo/README|the demo guide]]).

### 1. Open the vault

In Obsidian: **Open folder as vault** → the folder you downloaded. To use it on your iPhone too, put the folder in `iCloud Drive › Obsidian` (then in Finder, right-click it → **Keep Downloaded** so files never go cloud-only).

### 2. Turn on the plugins

**Settings → Community plugins → Turn on community plugins**, then **Browse** and install: Notebook Navigator, Omnisearch, Quiet Outline, Hover Editor, Link Peek, Style Settings and QuickAdd (Readwise Official only if you use Readwise). Their settings are already in the vault. The Things theme and the `distill` snippet are already on. What each does: [[system/How this vault works#Features|Features]].

### 3. Capture

**Every capture becomes its own small note** in `inbox/captures/`, shown as cards on [[inbox/Inbox|Inbox]]. Set `goes_to` on a card yourself, or leave it and say **"sort my inbox"**.

**iPhone.** New notes already go to `inbox/captures` (set for the whole vault, so it applies on the iPhone too). When you share something to Obsidian, choose a **new note**, not an existing one. Test it with one capture. If your phone can only append to a note, keep appending to Inbox: the AI splits it into cards at the next sort.

**Mac.** In the [Obsidian Web Clipper](https://obsidian.md/clipper): Settings → Import → `system/clipper/to-sort-clipper.json` (template *Capture to inbox*). One click on any page, X post or chat share link makes a capture note; select text first to include it. For a quick thought: new note (⌘N) in `inbox/captures`.

**Capture form (asks where it goes and how important):** ⌘⇧K, the QuickAdd ribbon icon, or on iPhone add "QuickAdd: Capture" to the toolbar (Settings → Mobile → Manage toolbar options). QuickAdd is turned on for this; if it isn't, enable it in Settings → Community plugins.

**Marks you can set on a card:** `goes_to` (find, quote, keep, chat, search, project, skip) · `project` · ⭐ `important` → [[shelves/Important]] · `review: to review` → [[shelves/To review]].

### 4. Connect your AIs

- **Claude** (desktop app, or the phone app in a chat linked to this Mac): connect this vault folder (and the folder holding its version history, if you use `vgit.sh`), then say **"save this chat"**. Starter prompts: [[system/Handoff]].
- **Codex:** open this folder as its workspace. It reads [[AGENTS]] automatically.
- **ChatGPT** can't reach the vault: share a chat's link to Inbox, or paste it into a linked Claude chat.

### 5. Bring in your chats

Request the exports (ChatGPT: Settings → Data controls → Export data · Claude: Settings → Privacy → Export data), then ask an AI to import them. You'll get a tick-box list first, and only ticked chats are added. Checklist: [[system/How this vault works#Import checklist|Import checklist]]. Photos, screenshots, downloads and raw export files stay outside the vault by default; the notes link back to the original chats. Ask explicitly to retain a particular attachment.

> [!note]- About the example notes
> The notes in `system/template examples/` (and the starter prompts in `shelves/prompts/`) are fictional examples. The examples are hidden from your views; delete any of them whenever you like.

[[Home|Back to Home]]

## A ten-minute weekly reset

- [ ] **Inbox:** say "sort my inbox" to an AI; tick what it proposes. ([[inbox/Inbox]])
- [ ] **Waiting for you** on [[Home]]: keep, edit or skip a draft or two.
- [ ] **Mark a few chats** you'll want again: `priority: high` or `review: to review` (only marked chats get rewritten).
- [ ] **Projects:** glance at the AI-proposed Ideas in your project notes (e.g. [[projects/Improve this vault]]); move the ones you accept out of the `[!ai]` box.
- [ ] **How-tos to test**: tick `tested` on any you've actually done.
- [ ] **Random revisit:** command palette → *Random note: Open random note*. Fix a link, add a `[!mine]` comment, or leave it.

Leave the rest alone. The vault should save attention, not demand it.

[[Home]]

## Saving chats

Ways to bring a chat in. **Only chats you approve are added.** Quickest, by situation:

| Situation | Do this |
|---|---|
| Claude chat, linked to this Mac | Say **"save this chat"** in it |
| An older Claude chat | In a linked chat: **"save my chat about X"** |
| ChatGPT chat | **Share → Copy link**, then share it to **Inbox** on your iPhone, or paste it into a linked Claude chat or Codex |
| Claude Code or Codex session | Say **"save this session"** |
| On the Mac, any page, post or share link | **Web Clipper → "Inbox — capture"** (one click; select text first to keep it) |
| Grok chat | Share link (grok.com/share/…) or its text → **Inbox**; or paste into a linked Claude chat |
| Many chats at once | Export, then let an AI make a tick list (below) |

### 1. "Save this to my vault" (Claude)

In a Claude chat in the desktop app, linked to this Mac, say **save this to my vault** or **save my chat about X**. The *save-chat-to-vault* skill writes the transcript and the note to `sources/chats/claude/`, and drafts how-tos and prompts for review.

### 2. Codex (ChatGPT side)

Open this folder in Codex and ask it to save a chat following [[system/prompts/Save this chat]]. Codex can't see your ordinary ChatGPT chats: give it a ChatGPT **share link** or an export.

### 3. Exports (best for the backlog)

1. Request the export. ChatGPT: Settings → Data controls → Export data. Claude: Settings → Privacy → Export data.
2. Unzip it outside the vault, somewhere the AI can reach, and ask it to import.
3. It writes a tick-box list to `agent/outputs/import-candidates-<date>.md`. Tick what you want.
4. Only ticked chats are imported, in batches. Re-running never creates duplicates.
5. Import notes and text transcripts only. Photos, screenshots, PDFs, spreadsheets, ZIPs and raw export JSON stay in the original chat/export archive outside the vault. Copy a particular file only when you explicitly request it; use the original-chat link for details.

Steps: [[system/How this vault works#Import checklist|Import checklist]].

### 4. Web Clipper (a quick link, older method)

> [!note] Usually not needed now: sharing a chat's link to [[inbox/Inbox|Inbox]] does the same from the iPhone.

Set up once: install the [Obsidian Web Clipper](https://obsidian.md/clipper), then in its settings → **Import** `system/clipper/chatgpt-pointer-clipper.json`. It saves ChatGPT chat links to `sources/chats/chatgpt/`. (For Claude, "save this to my vault" does better.)

Each time: open the chat → click the Clipper → check the title and link → save. This saves a link only. The full text and summary come with the next export or save, into the same note.

> [!warning]- Clipper limits
> It doesn't check for duplicates: search the chat's link in Omnisearch first. Avoid clipping a home page, project page or temporary chat. Pinned and project fields are a snapshot you set by hand.

### Without any tool

> [!note]- Paste-in method
> Paste the prompt from [[system/prompts/Archive this chat]] into the chat itself. Create a note in `sources/chats/chatgpt/` or `sources/chats/claude/`, insert the [[system/templates/Chat capture|Chat capture]] template, paste the result, and add the chat's link. This adds a message to the chat.

[[ChatGPT home]] · [[Claude home]] · [[Home]]
