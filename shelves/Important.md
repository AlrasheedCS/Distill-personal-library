---
cssclasses:
- hub
type: dashboard
---

# Important

> [!back]
> ← [[Home]] · [[shelves/README|Shelves]]

<span class="lede">Everything you marked ⭐ important, from chats, finds, searches and captures.</span>

```base
filters:
  and:
  - important == true
  - '!file.inFolder("system")'
views:
- type: cards
  name: Important
  order:
  - file.name
  - type
  - about
  - saved
- type: table
  name: Table
  order:
  - file.name
  - type
  - about
  - priority
  - saved
```
