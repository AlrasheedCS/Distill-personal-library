---
cssclasses:
- hub
type: dashboard
summary: 'Everything in the library in one list: chats, searches, finds, digests, keepers, guides, how-tos, prompts and projects, with how finished each one is.'
aliases:
- 'Everything'
- 'All notes'
---

# Browse

> [!back]
> ← [[Home]] · [[Launchpad]]

<span class="lede">Everything in one list, newest first. Pick a view from the menu: by type, by how finished it is, or as cards.</span>

%% Optional topic cloud: add a `> [!cloud] Topics` callout here with links to your AI topic maps in agent/topics/; they render as pills. %%

**How finished is it?** 🌱 imported (a pasted quote stands in for the insight; treat as raw) · 🌿 distilled (the insight was written) · ⭐ keeper (your settled answer) · 📘 guide (guides, how-tos, prompts, projects and answers written for you).

```base
filters:
  and:
  - or:
    - type == "chat"
    - type == "search"
    - type == "find"
    - type == "digest"
    - type == "keeper"
    - type == "guide"
    - type == "howto"
    - type == "prompt"
    - type == "project"
    - type == "answer"
    - type == "wiki"
  - example != true
  - '!file.inFolder("system")'
  - '!file.inFolder("agent/outputs")'
formulas:
  stage: 'if(type == "keeper", "⭐ keeper", if(type == "guide" || type == "howto" || type == "prompt" || type == "project" || type == "answer" || type == "wiki", "📘 guide", if(main_insight && main_insight.startsWith("Chat excerpt:"), "🌱 imported", "🌿 distilled")))'
properties:
  file.name:
    displayName: Note
  formula.stage:
    displayName: Stage
  about:
    displayName: About
views:
- type: table
  name: Newest first
  order:
  - file.name
  - type
  - formula.stage
  - about
  - saved
  sort:
  - property: saved
    direction: DESC
  limit: 200
- type: table
  name: By type
  groupBy:
    property: type
    direction: ASC
  order:
  - file.name
  - formula.stage
  - about
  - saved
  sort:
  - property: saved
    direction: DESC
- type: table
  name: By stage
  groupBy:
    property: formula.stage
    direction: ASC
  order:
  - file.name
  - type
  - about
  - saved
  sort:
  - property: saved
    direction: DESC
- type: cards
  name: Cards
  order:
  - file.name
  - about
  - type
  - formula.stage
  sort:
  - property: saved
    direction: DESC
  limit: 60
```
