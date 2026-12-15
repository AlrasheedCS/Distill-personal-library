---
cssclasses:
- hub
- home
type: dashboard
---

# Grok

> [!back]
> ← [[Home]] · [[Launchpad]]

<span class="lede">Where did I talk about X in Grok?</span>

> [!tiles]
> - **💬 [[#Grok chats|Grok chats]]** Saved Grok conversations
> - **🤖 [[#Grok searches and bot outputs|Searches and bot outputs]]** What Grok bots and searches returned
> - **🔍 [[#Grok finds|Grok finds]]** Findings pulled out of those outputs

Your Grok chats and the outputs of Grok bots and searches, and the finds that came from them. Grok sits alongside [[ChatGPT home|ChatGPT]] and [[Claude home|Claude]].

## Grok chats

Saved in `sources/chats/grok/` (transcripts in `raw/`). Save one by pasting its share link (grok.com/share/…) or its text into [[inbox/Inbox|Inbox]], or hand an AI a Grok export.

```base
filters:
  and:
  - file.inFolder("sources/chats/grok")
  - type == "chat"
properties:
  file.name:
    displayName: Chat
  url:
    displayName: Open
views:
- type: table
  name: Grok chats
  order:
  - file.name
  - url
  - about
  - saved
  sort:
  - property: saved
    direction: DESC
```

## Grok searches and bot outputs

```base
filters:
  and:
  - type == "search"
  - source.contains("grok")
properties:
  file.name:
    displayName: Search
views:
- type: table
  name: Grok searches
  order:
  - file.name
  - about
  - saved
```

## Grok finds

Individual findings pulled out of Grok outputs (each a find with `found_via` set to the Grok chat or search it came from). They also appear in the AI, CS and X hubs.

```base
filters:
  and:
  - type == "find"
  - found_via != ""
  - found_via.toString().contains("rok")
properties:
  file.name:
    displayName: Find
views:
- type: table
  name: Grok finds
  groupBy:
    property: category
    direction: ASC
  order:
  - file.name
  - about
  - useful
  - saved
```

[[Home]]
