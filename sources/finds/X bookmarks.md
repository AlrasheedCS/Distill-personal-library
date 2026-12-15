---
type: guide
summary: "Every find that came from X (Twitter), newest first."
---

# X bookmarks

Every find that came from X (Twitter), newest first. Each of those finds links back here from its top line.

```base
filters:
  and:
  - type == "find"
  - example != true
  - source == "x"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
  useful:
    displayName: Useful (yours)
views:
- type: table
  name: X bookmarks
  order:
  - file.name
  - about
  - category
  - author
  - useful
  - saved
  sort:
  - property: saved
    direction: DESC
```

Review, rank or get a digest of these: [[system/prompts/Review finds]] · all finds: [[sources/finds/Finds]] · [[Home]]
