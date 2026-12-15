---
cssclasses:
- hub
type: dashboard
summary: 'Answers to questions you ask about your library, answered from the vault with links to the notes.'
---

# Answers

> [!back]
> ← [[Home]] · [[system/Using AI with Distill|Using AI with Distill]]

<span class="lede">Questions you asked about your own library, answered from it. One note per question, newest first.</span>

```base
filters:
  and:
  - file.inFolder("agent/answers")
  - type == "answer"
views:
- type: cards
  name: Answers
  order:
  - file.name
  - question
  - asked
  sort:
  - property: asked
    direction: DESC
- type: table
  name: List
  order:
  - file.name
  - question
  - asked
```
