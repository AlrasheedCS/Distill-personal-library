---
cssclasses:
- hub
type: dashboard
summary: 'Questions worth asking AI again every few months, with when you last asked and the last answer.'
---

# Recurring questions

> [!back]
> ← [[Home]] · [[shelves/questions/Questions|Questions]]

<span class="lede">Questions whose answer keeps changing. Visit now and then, re-ask the ones that are due, and compare with last time.</span>

> [!tip] Re-ask prompt (copy, fill in, paste into Claude or ChatGPT)
> ```text
> Re-ask: <question>. First read my last answer in Distill (<note>), then search for what has changed since <last asked>. Tell me only what's new, what changed, and what I should switch to now. Do a deep dive; cite sources.
> ```
> When you save the new chat ("save this chat"), the AI updates the *Last asked* date and link here.

## Questions

%% One row per question. Replace the example rows with your own. %%

| Question | Ask every | Last asked | Last answer |
|---|---|---|---|
| What's the best coding workflow with AI agents right now? | 3 months | | |
| Which plugins, skills and connectors are worth using now, and which of mine should I cut? | 3 months | | |
| Best general instructions for my AI apps? | 6 months | | |

## Chats marked to ask again

Any chat with `ask_again: true`, oldest first.

```base
filters:
  and:
  - type == "chat"
  - ask_again == true
views:
- type: table
  name: Ask again
  order:
  - file.name
  - last_asked
  - about
  sort:
  - property: last_asked
    direction: ASC
```
