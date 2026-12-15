---
cssclasses:
- hub
type: dashboard
summary: 'Digests of X (and other feeds) by topic, newest first. Optional; topics are set in system/feeds/feeds.json.'
---

# Feeds

> [!back]
> ← [[Home]] · [[sources/finds/Finds|Finds]]

<span class="lede">What your feeds turned up, by topic: X digests and saved Grok runs. Keep the good picks as finds; ignore the rest.</span>

> [!tiles]
> - **🤖 [[sources/chats/Grok home|Grok home]]** Grok chats, bot outputs, Grok finds
> - **𝕏 [[sources/finds/X bookmarks|X bookmarks]]** Posts you kept by hand
> - **🔁 [[shelves/questions/Recurring questions|Recurring questions]]** Bigger questions re-asked every few months

```base
filters:
  and:
  - file.inFolder("sources/feeds")
  - type == "digest"
properties:
  file.name:
    displayName: Digest
views:
- type: cards
  name: By topic
  groupBy:
    property: topic
    direction: ASC
  order:
  - file.name
  - period
  - posts_fetched
  - status
  sort:
  - property: saved
    direction: DESC
- type: table
  name: Newest first
  order:
  - file.name
  - topic
  - period
  - status
  sort:
  - property: saved
    direction: DESC
```

> [!fold]- How digests get here (optional)
> - **Paste one:** paste a Grok (or other AI) run into [[inbox/Inbox|Inbox]] and say "sort my inbox"; it is saved here from [[system/templates/Feed digest]].
> - **Script:** `python3 system/scripts/x_feed_digest.py --dry-run` shows what it would search. Topics and accounts live in `system/feeds/feeds.json`. It needs your own xAI API key, kept outside the vault, and each run costs money; read the top of the script first.
> - **Keep picks:** say "file my feed picks" and the ticked picks become finds.
