---
type: howto
about: "Setting up Obsidian's own Quick Capture and share sheet on iPhone to save into Inbox"
saved: '2025-01-01'
tested: false
review: ''
priority: ''
topics: []
example: false
---

# Quick capture on iPhone

> [!back]
> ← [[system/How to use Distill#iPhone|How to use Distill › iPhone]] · [[inbox/Inbox|Inbox]]

> [!lede]
> Obsidian's own Quick Capture and share sheet, set to save into Inbox. No Shortcuts needed.

> [!info] A guide shipped with Distill. It needs a recent Obsidian on iOS; menu names can differ between versions ([Obsidian Help: iOS](https://obsidian.md/help/ios)). Tick `tested` once a capture lands on Inbox.

## 1. Make Locations (once, a few minutes)

A **Location** is where a capture goes. Open Quick Capture (or Share → Obsidian), tap the **Location name at the top**, tap **+**, and create:

| Name | Behavior | Folder | Template | Use it for |
|---|---|---|---|---|
| **Inbox** | New note | `inbox/captures` | `system/templates/Capture` | Everything, by default |
| **⭐ Important** | New note | `inbox/captures` | `system/templates/Capture important` | Things you mark important |
| **Request for AI** | New note | `inbox/captures` | `system/templates/Capture request` | Things you want an AI to do |

- **Note name:** leave the default, or use the date and time so names never clash.
- **Share sheet links:** set **URL** (not Full Text) for the Inbox Location, so a post or page comes in as its link. Use Full Text only when you want the page's text.
- Turn **Open Note after Capture** off, so you stay where you were.

All of them save into `inbox/captures`, so every capture shows up on [[inbox/Inbox|Inbox]]. The templates add the right marks.

## 2. Put it where your thumb is

- **Lock Screen:** touch and hold the Lock Screen → Customize → add the Obsidian widget, set to the **Inbox** Location.
- **Control Center:** open it → **+** → add the Obsidian Quick Capture control.
- **Share sheet:** Share → Obsidian → pick the Location → Save. Pin Obsidian near the start of the share row with *Edit Actions*.

## 3. Write a note of your own (optional)

Type a line starting `me:` under what you captured, for example `me: good example for the essay`. When you sort, that line is kept as your own note.

## What happens next

Say "sort my inbox" (or let the captures wait). ⭐ marks an item important, requests are listed first as tasks, and bare X links get a reminder to fetch their text.

## Inside Obsidian

When a note is open: **pull down** for the Capture form (asks where it goes and how important), or tap **Capture** in the toolbar. Both are already set for this vault once QuickAdd is installed.
