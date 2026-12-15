---
type: guide
summary: "Lists of repos, sites and tools you saved, grouped by category."
---

# Resource lists

Lists of repos, sites and tools you saved, grouped by category. Ask an AI to rank the items inside them for you (see [[system/prompts/Review finds]]).

```base
filters:
  and:
  - type == "find"
  - example != true
  - find_type == "list"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
  useful:
    displayName: Useful (yours)
views:
- type: table
  name: Resource lists
  groupBy:
    property: category
    direction: ASC
  order:
  - file.name
  - about
  - area
  - useful
  - saved
  sort:
  - property: saved
    direction: DESC
```

Review, rank or get a digest of these: [[system/prompts/Review finds]] · all finds: [[sources/finds/Finds]] · [[Home]]
