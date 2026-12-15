---
cssclasses:
- hub
type: guide
summary: "Finds: posts, threads, repos and pages from your feed (mostly X) kept for your projects and setups."
---

# Finds

> [!back]
> ← [[Home]] · [[Launchpad]]

<span class="lede">What did I see in my feed that's useful for my projects and setup?</span>

> [!tiles]
> - **📡 [[sources/feeds/Feeds|Feeds]]** Automated digests; kept picks become finds
> - **𝕏 [[sources/finds/X bookmarks|X bookmarks]]** Posts and threads you bookmarked
> - **🤖 [[sources/finds/AI finds|AI finds]]** Tools, workflows, prompts, by category
> - **💻 [[sources/finds/CS and coding finds|CS and coding]]** Repos, papers and coding ideas
> - **📚 [[sources/finds/Resource lists|Resource lists]]** Lists of repos, sites and tools
> - **❝ [[sources/finds/Quotes and excerpts|Quotes and excerpts]]** Lines worth keeping

Things you bookmarked from your feed, mostly X: one small note each, with the post as captured, **My take** (yours) and a short AI line on why it matters. A find joins a project through its `projects` property and then shows up on that project's note. Captured through [[inbox/Inbox|Inbox]]; filed at the sort. Not chats, not searches.

**Browse:** [[sources/finds/X bookmarks|X bookmarks]] · [[sources/finds/AI finds|AI finds]] · [[sources/finds/CS and coding finds|CS and coding finds]] · [[sources/finds/Resource lists|Resource lists]] · [[sources/finds/Quotes and excerpts|Quotes and excerpts]] · digests and rankings: [[system/prompts/Review finds]]

```base
filters:
  and:
  - file.inFolder("sources/finds")
  - type == "find"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
views:
- type: cards
  name: Cards
  order:
  - file.name
  - about
  - category
  sort:
  - property: saved
    direction: DESC
- type: table
  name: All finds
  order:
  - file.name
  - about
  - projects
  - priority
  - saved
  sort:
  - property: saved
    direction: DESC
```

[[Home]]
