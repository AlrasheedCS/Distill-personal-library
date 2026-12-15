---
cssclasses:
- hub
type: project
about: 'A starter project: ideas and changes for the vault itself'
saved: '2025-01-01'
status: active
rank: ''
now: false
topics: []
projects: []
example: false
---

# Improve this vault

> [!back]
> ← [[Home]] · [[projects/Projects|Projects]]

A starter project: ideas and changes for the vault itself. "Sort my inbox" files vault ideas here (with your OK).

## Outcome

A vault that stays small, findable and safe for every AI to work in.

## Next action

- [ ] Fill in the Scope section on [[Home]].
- [ ] Rewrite [[system/How I like to work]] as your own.

## My notes and highlights

%% Yours. AIs never write in this section. %%

## Ideas

%% One line per idea, each linking the find or chat behind it. AI-proposed ideas sit in an [!ai] box until you accept them. %%

## Finds for this project

```base
filters:
  and:
  - file.hasLink(this.file)
  - type == "find"
views:
- type: table
  name: Finds for this project
  order:
  - file.name
  - about
  - author
  - saved
```

## Chats and searches in this project

```base
filters:
  and:
  - file.hasLink(this.file)
  - or:
    - type == "chat"
    - type == "search"
views:
- type: table
  name: Chats and searches
  order:
  - file.name
  - about
  - source
  - saved
```

## Decisions

## Done when
