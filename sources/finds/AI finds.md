---
type: guide
summary: "Finds about AI, grouped by category."
---

# AI finds

Finds about AI, grouped by category. Categories: Agents and orchestration · Coding with AI · Prompting · Skills, plugins and MCP (see `tool_kind` for which) · Memory and knowledge bases · Models and releases · Local and open-source AI · Design and media with AI · Writing and research with AI · Automation and workflows · Safety, evals and limits · AI apps and tools.

```base
filters:
  and:
  - type == "find"
  - example != true
  - area == "AI"
properties:
  file.name:
    displayName: Find
  about:
    displayName: About
  useful:
    displayName: Useful (yours)
views:
- type: table
  name: AI finds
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

## Tools by kind

Finds that are tools, grouped by kind (see [[shelves/howto/AI tool types]]).

```base
filters:
  and:
  - type == "find"
  - tool_kind != ""
properties:
  file.name:
    displayName: Tool
  works_with:
    displayName: Works with
views:
- type: table
  name: Tools by kind
  groupBy:
    property: tool_kind
    direction: ASC
  order:
  - file.name
  - works_with
  - about
  - useful
```

Review, rank or get a digest of these: [[system/prompts/Review finds]] · all finds: [[sources/finds/Finds]] · [[Home]]
