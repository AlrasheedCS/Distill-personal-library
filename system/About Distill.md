---
type: guide
summary: "What Distill is for, what goes in it, and how it relates to your other vaults."
---

# About Distill

**Distill is your AI library: mainly AI chats and AI searches and research, plus papers and reports, finds from your feed (mostly X bookmarks) for your projects and setups, and your Readwise highlights if you use Readwise.**

1. **AI chats** (most of it): conversations with ChatGPT, Codex, Claude, Claude Code and Grok worth keeping, each with a full transcript and a short, high-signal note: what it was about, its main insight, every prompt with its answer de-bloated.
2. **AI searches and research**: outputs from searches you ran with Grok, ChatGPT and others (on X and the web) and saved somewhere like Apple Notes. No chat link, so they're kept apart from chats.
3. **Finds from your feed**, mostly X bookmarks: posts, threads, repos and tools about your projects, workflows and setups, with your own take. Each find is a small note in `sources/finds/` and shows up on the projects it serves.
4. **Papers and reports** you read: one note each in `sources/papers/`, with your highlights and a labelled AI summary.
5. **Projects** you research with AI: each project note gathers its chats, finds, ideas and your notes.

The useful know-how from all of these becomes how-tos, prompts and Keepers.

It is not where you write, think long-form or build projects. Those have their own vaults.

## What goes in

- **Chats you approved**: you asked to save one, or ticked it on an import list. Nothing comes in automatically.
- **Their transcripts**, word for word, never edited.
- **AI searches and research** you hand over, in `sources/searches/` (original kept word for word in `raw/`).
- **Occasional finds from X or the web**, in `sources/finds/`.
- **How-tos and prompts** you kept from those chats.
- **The AI's layer** (`agent/`): topic maps, open questions, cross-chat patterns, and drafts waiting for your review.

## What doesn't go in

- Important, timeless notes and tips → **your notes vault** (you decide what goes there).
- Your own writing, articles, life notes, general reading and quotes → **your notes vault**. (Here only the X or web finds that belong with your AI chats and research.)
- Coding projects in detail (decisions, checks, sessions, handoffs) → **your coding vault**.
- Code itself → its own repository, never a vault.

## How it sits next to your other vaults

Distill works on its own. If you also keep other vaults, this split works well; rename or drop rows to match yours.

| Vault | It holds | In one line |
| --- | --- | --- |
| **Your notes vault** | Your own thinking and writing, timeless notes and tips, life notes, general reading, your own idea and prompt library | **What you think** |
| **Distill** (this one) | AI chats, AI searches and research, finds from your feed, projects researched with AI, Keepers, quotes and excerpts, how-tos and prompts drawn from them | **What you learned with AI** |
| **Your coding vault** | Coding and CS projects in detail: goals, decisions, checks, sessions, handoffs | **What you build** |
| *A read-later app* (e.g. Readwise Reader) | Reading, with highlights synced into Distill | **What you read** |

How they connect:
- Another vault links to a chat here with `obsidian://open?vault=Distill&file=<path>`.
- A project hub in your coding vault links the chats that shaped it.
- Chats stay here even when they're about writing or code; the other vaults link to them instead of copying them.
- Use the same line labels everywhere: `[source]` · `[inferred]` · `[mine]` (plus `[verified]` here).

> [!note]- Still to decide
> Whether ideas, prompts and how-tos drawn from chats should be promoted into **your notes vault** (one home for your own material) instead of Distill's own `shelves/ideas/`, `shelves/prompts/` and `shelves/howto/`. If so, those folders here can be scaled back; see [[system/How this vault works#Scale back|Scale back]].

## Where to go next

[[Home]] · [[system/How this vault works|How this vault works]] · [[system/Index|Index]] · [[system/How this vault works#Features|Features]] · [[AGENTS]]
