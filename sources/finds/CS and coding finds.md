---
type: guide
summary: "Finds about computer science and coding (not AI-specific), grouped by category."
---

# CS and coding finds

Finds about computer science and coding (not AI-specific), grouped by category. Categories: Learning and roadmaps · System design and interviews · Frontend and UI · Backend, APIs and data · Dev tools and CLI · Security · Open-source repos.

```base
filters:
  and:
  - type == "find"
  - example != true
  - area == "CS"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
  useful:
    displayName: Useful (yours)
views:
- type: table
  name: CS and coding finds
  groupBy:
    property: category
    direction: ASC
  order:
  - file.name
  - about
  - find_type
  - useful
  - saved
  sort:
  - property: saved
    direction: DESC
```

Review, rank or get a digest of these: [[system/prompts/Review finds]] · all finds: [[sources/finds/Finds]] · [[Home]]
