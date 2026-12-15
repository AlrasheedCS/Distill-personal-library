---
cssclasses:
- hub
type: dashboard
maintained_by: script
---

# Launchpad
> [!back]
> ← [[Home]]

Every project and chat from ChatGPT and Claude in one place. Click a name to open the note, **open ↗** to continue the chat in the app. Find by meaning with Omnisearch (⌘⇧O): search what a chat was *about*, not its title. Guide: [[shelves/howto/Find a project or chat]]. Rebuilt by `system/scripts/build_launchpad.py`; edits here are overwritten.

## Active

Chats with `active: true` (set it in a chat's properties) or `priority: high`, across both apps.

```base
filters:
  or:
  - active == true
  - priority == "high"
properties:
  file.name:
    displayName: Chat
  url:
    displayName: Open
views:
- type: table
  name: Active
  order:
  - file.name
  - url
  - about
  - source
```

## ChatGPT & Codex

0 chats · 0 projects · hub: [[ChatGPT home]]

## Claude & Claude Code

0 chats · 0 projects · hub: [[Claude home]]

## Grok

0 chats · 0 projects · hub: [[Grok home]]

[[Home]]
