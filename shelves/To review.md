---
cssclasses:
- hub
type: dashboard
---

# To review

> [!back]
> ← [[Home]] · [[shelves/README|Shelves]]

<span class="lede">Everything marked to review, grouped by priority.</span>

```base
filters:
  and:
  - review == "to review"
  - '!file.inFolder("system")'
views:
- type: cards
  name: To review
  order:
  - file.name
  - type
  - about
  - saved
  groupBy:
    property: priority
    direction: ASC
- type: table
  name: Table
  order:
  - file.name
  - type
  - about
  - priority
  - saved
```
