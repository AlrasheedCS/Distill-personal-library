---
type: guide
about: 'The fastest ways to find a saved chat or project in Distill and reopen it in the app, with search tricks'
area: Navigation
saved: '2025-01-01'
review: ''
priority: ''
example: false
---

# Find a project or chat

> [!info] A guide shipped with Distill. Use the vault instead of scrolling through ChatGPT or Claude: find the chat here, then click **open ↗** to continue it in the app. Edit freely.

## Fastest ways, in order

1. **[[Launchpad]]**: every project from every app, each folded with its chats inside. Click a project to unfold it; click a chat's name for its note, **open ↗** to continue it in the app. Active chats sit at the top.
2. **Omnisearch** (⌘⇧O, or the search icon): search for what a chat was *about*, not its title. It reads titles, About lines, main insights, your highlights and the full notes, and tolerates typos.
3. **Notebook Navigator** (left sidebar): the **shortcuts** at the top (Home, Inbox, ChatGPT home, Claude home…), folders by app → `projects` → each project, and the **property browser** (click `priority` → high, `kind` → code, `source` → claude).
4. **The app homes**: [[ChatGPT home]], [[Claude home]] and [[Grok home]] group chats by project in a table you can sort by column.
5. **A project's hub note**: each project folder has one with what it's for and its chats. Open its **local graph** (command palette → "Open local graph") to see related chats, finds and projects around it.

## Search tricks (Obsidian's built-in search, ⌘⇧F)

| To find | Type |
|---|---|
| Chats in one project | `path:"projects/<project name>"` + words |
| Only ChatGPT or only Claude | `path:"sources/chats/chatgpt"` · `path:"sources/chats/claude"` |
| Code sessions | `[kind:code]` |
| Chats you marked | `[priority:high]` · `[review:"to review"]` |
| Your highlights | `/==[^=\n]+==/` |
| Your comments | `"[!mine]"` |
| A phrase exactly | `"exact words"` |
| Leave something out | `-word` |

Home's **Find something** tile has the most useful of these as one-click links.

## Keep the ones you use close

- **Mark a chat active:** open its note → Properties → tick `active`. It shows under **Active** on the Launchpad. Untick when you're done with it.
- **Bookmark it in Obsidian** (⋯ → Bookmark) for the handful you open every day.
- **`priority: high`** also puts a chat on the Launchpad's Active list.

## What Distill can't find

Only chats you've **saved** are here. For a chat you haven't saved: find it in the app, or save it ("save this chat" in Claude; share link → Inbox for ChatGPT) so it's findable next time.

[[Home]]
