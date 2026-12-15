---
cssclasses:
- hub
type: guide
summary: 'What to ask an AI to do with your library besides upkeep, with copy-paste prompts; plus why AIs connect from outside rather than live inside Obsidian.'
---

# Using AI with Distill

> [!back]
> ← [[Home]] · [[system/How to use Distill|How to use]]

> [!lede]
> Answers land in [[agent/answers/Answers|Answers]]. Upkeep is the AIs' job. These are the things worth asking them for. Copy a prompt into Claude, ChatGPT or Codex with the vault connected.

## 1. Ask your library, not the internet

```text
From my Distill vault only: what have my chats, searches and finds concluded about <topic>? Cite each point with a link to the note. Mark where they disagree and what's still open. If the answer is settled, offer it as a Keeper candidate.
```

## 2. Have I asked this before?

```text
Before I ask a new question: check Distill's Questions asked and my chats for <question>. Show what I was told before, when, and by which AI. Then tell me whether it's worth asking again and what to ask differently.
```

## 3. Brief me before I work

```text
Brief me on the project <name> in Distill: one page from the project note and every chat, search and find linked to it. What I'm trying to do, what I've learned, what's open, and the next concrete step.
```

## 4. Where did my AIs disagree?

```text
In Distill, find where ChatGPT and Claude (or two chats) told me different things about <topic>. Show each side with links, and say which is better supported and why.
```

## 5. Turn a find into action

```text
Take the find <find name> in Distill and turn it into something I can use: steps, a prompt or a skill for my setup. Draft it in agent/outputs/ and link the find.
```

## 6. Write with my sources

```text
Draft <a message / a post / a plan> about <topic> using my quotes, highlights and Keepers in Distill. Show the source of each borrowed line. Keep my voice.
```

## 7. Continue a search

```text
Open the search note <name> in Distill, take its open leads (Turning points) and run the next search. Save the result as a new search note linked to the first.
```

## 8. Give a new chat my context

```text
I'm about to ask an AI about <question>. From Distill, pull only what it needs to know about my setup and past answers, as a short context block I can paste in.
```

## How AIs answer from the library

- Answer from the vault first; say clearly when something comes from outside it.
- Every point links the note it came from; label lines `[source]`, `[inferred]` or `[mine]` as everywhere else.
- Use [[agent/index]], topic maps and search; never read the whole vault or [[system/Index]] whole.
- Keep `#sensitive` notes out unless you include them in the request.
- Answers to questions about the library are saved as one note each in `agent/answers/` (`type: answer`, with `question` and `asked`), listed on [[agent/answers/Answers|Answers]]. A settled answer can also become a Keeper candidate.

## Inside Obsidian or connected from outside?

**Connected, as now.** An AI connected to the vault folder (Claude, Codex, ChatGPT) uses the strongest models on the subscriptions you already have, can read and write many files, runs the scripts, follows [[AGENTS]], and every change lands in the history. AI plugins inside Obsidian sit next to the note you're reading, but usually need their own API key and model, send note text to their provider, and add an index to keep up. For quick lookups inside Obsidian, Omnisearch (⌘⇧O) and hover previews already cover most of it. Add an in-app AI plugin only if you find yourself missing one.
