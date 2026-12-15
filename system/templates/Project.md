---
cssclasses:
- hub
type: project
about: ''
saved: '{{date:YYYY-MM-DD}}'
status: active
rank: ''
now: false
topics: []
projects: []
example: false
---

# {{title}}

> [!back]
> ← [[Home]] · [[projects/Projects|Projects]]

> [!cards] Start with these
> - **[[<note>|<title>]]** why to read it first

%% 3–5 notes to read first, each with a one-line reason. Keep it short; the automatic lists below hold the rest. %%

## Outcome

## Next action

- [ ] Define the next concrete step.

## My notes and highlights

%% Yours: notes you took and highlights you kept while researching this project, from chats, Readwise, X or anywhere. Paste, write, or link to them (e.g. [[<note>#<heading>]]). AIs never write in this section. %%

## Ideas

%% One line per idea for this project, each linking the find or chat behind it. AI-proposed ideas sit in an [!ai] box until you accept them: move the ones you keep out of the box. %%

## Finds for this project

%% Any find whose `projects` property links this note shows up here automatically. %%

```base
filters:
  and:
  - file.hasLink(this.file)
  - type == "find"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
views:
- type: table
  name: Finds for this project
  order:
  - file.name
  - about
  - author
  - saved
  sort:
  - property: saved
    direction: DESC
```

## Chats and searches in this project

%% Any chat or search whose `projects` property links this note shows up here automatically. %%

```base
filters:
  and:
  - file.hasLink(this.file)
  - or:
    - type == "chat"
    - type == "search"
properties:
  file.name:
    displayName: Chat
  about:
    displayName: About
  source:
    displayName: From
views:
- type: table
  name: Chats and searches
  order:
  - file.name
  - about
  - source
  - saved
  sort:
  - property: saved
    direction: DESC
```

## Supporting notes

## Decisions

## Done when
