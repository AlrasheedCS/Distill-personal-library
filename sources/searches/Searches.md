---
cssclasses:
- hub
type: guide
summary: 'Research you ran with AI search (Grok, ChatGPT, Perplexity…), kept separate from chats.'
---

# Searches

> [!back]
> ← [[Home]] · [[Launchpad]]

<span class="lede">What did I research with AI search, and what came out of it?</span>

**Not chats.** Outputs from searches you ran with AI tools (Grok or ChatGPT searching X and the web, deep-research reports) that you saved somewhere else, like Apple Notes. They have no conversation link or full transcript, only the answers you kept.

Each search note: About · Main insight · End result · Key insights · one section per output. The original text stays word for word in `raw/`.

```base
filters:
  and:
  - file.inFolder("sources/searches")
  - '!file.inFolder("sources/searches/raw")'
  - type == "search"
views:
- type: cards
  name: Searches
  order:
  - file.name
  - main_insight
  - saved
  sort:
  - property: saved
    direction: DESC
```

[[Home]] · [[Chats|All chats]]
