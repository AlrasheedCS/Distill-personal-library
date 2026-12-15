---
cssclasses:
- hub
type: dashboard
aliases: ['To sort']
---

# Inbox

> [!back]
> ← [[Home]]

<span class="lede">What have I captured that still needs a home?</span>

> [!fold]- How this works
> Every share or Quick Capture from your phone, and every Web Clipper capture, becomes **its own small note** in `inbox/captures/`. They show up below as a list (switch to cards with the view menu).
> - **Want to decide yourself?** Open a card and set `goes_to` (find, quote, keep, chat, search, project, skip), and if you like `project`, ⭐ `important` or `review: to review`.
> - **Leave it blank** and the AI proposes a place when you say "sort my inbox" ([[system/prompts/Sort my inbox|how it works]]).
> - **Want to choose while capturing?** Use the capture form: ⌘⇧K, or the QuickAdd button on iPhone. It asks where it goes, importance and project.
> - **Just pasting?** Paste at the bottom of this note, under *New captures*. The next sort splits it into cards.
> - Filed captures get `status: filed` and drop off this board; the original text is kept in `inbox/archive/`.
> Setup on iPhone and Mac: [[system/How to use Distill#3. Capture|Start here]].

```base
filters:
  and:
  - file.inFolder("inbox/captures")
  - status != "filed"
properties:
  file.name:
    displayName: Capture
  goes_to:
    displayName: Goes to
views:
- type: table
  name: List
  order:
  - file.name
  - goes_to
  - review
  - important
  - project
  - captured
  - source
  sort:
  - property: captured
    direction: DESC
- type: cards
  name: By where it goes
  groupBy:
    property: goes_to
    direction: ASC
  order:
  - file.name
  - review
  - important
  - project
  - captured
  - source
  sort:
  - property: captured
    direction: DESC
```

Past captures are kept in `inbox/archive/` · [[shelves/Important|⭐ Important]] · [[shelves/To review|To review]]

## New captures

%% Paste anything below this line, on iPhone or Mac: links, posts, thoughts, several at once. Leave a blank line between items if you can. The next sort turns each into its own card. %%
