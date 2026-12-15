---
type: guide
summary: 'Once a month: a report-only health check of the AI layer, plus 5–10 chats worth revisiting. Nothing is changed without the owner ticking it.'
---

# Monthly check

Run once a month when the owner asks (there is no scheduled task: the owner decides when). **Report only:** change nothing except writing the report, Home's *Worth revisiting* block, the log entry and the commits. Follow [[AGENTS]] (Quick reference first).

Write the report to `agent/outputs/monthly/Monthly check YYYY-MM.md` with `type: report`. Keep it to one screen where possible.

## Part 1 · Health of the AI layer (`agent/`)

Check, and list each problem as a row: *problem · file · suggested fix · `[ ]` fix it*.

1. **Wrong or unsupported claims:** lines in `agent/topics/`, `agent/wiki/`, `agent/questions/` with no label (`[source]`, `[inferred]`, `[mine]`, `[verified]`), or a `[source]` line whose linked chat doesn't say it. Sample 20 lines; don't read everything.
2. **Contradictions:** two AI pages, or an AI page and a newer chat, that disagree. Prefer the newer chat; suggest the fix.
3. **Stale claims:** a topic summary older than newer chats on the same topic that change it.
4. **Filler:** pages that only repeat a topic map or list links without synthesis (suggest delete or merge).
5. **Index gaps:** wiki or topic pages missing from [[agent/index]] or [[agent/topics/Topics]]; links in them to notes that don't exist (run `check_vault.py`).
6. **Leftovers:** drafts in `agent/outputs/` older than 30 days still waiting (count them; list the 5 oldest).
7. **Search test:** pick 20 things the owner has asked about or saved (short phrases they'd type, spread across topics; include up to five from this month) and check that each is found by a note's title, alias, About or main insight (not only deep in a body). Keep the list in the report so next month's check can reuse it. For each miss, suggest one fix: an alias, an About line, or a line in the topic map's "What you found".

## Part 2 · Chats worth revisiting

Pick **5–10** chats (any app) the owner would likely get value from now. Good reasons: it has `ask_again: true` and `last_asked` is over 60 days old (say "ask again"); it fits an active project in `projects/`; it has unfinished *Next actions*; a newer find or chat builds on it; it holds a clear final answer that could become a Keeper; it was saved over a month ago and never highlighted. One row each: *chat link · why now (one line) · `[ ] revisit`*. Never set `review`, `priority` or `projects` on the chats yourself.

Then put them on Home as a shelf: replace only what's between `%% REVISIT:START %%` and `%% REVISIT:END %%` (keep a blank line inside each marker) with one featured pick and two or three "also" links:

```
> [!shelf] Worth revisiting
> ### [[<chat path>|<title>]]
> <what it says, one or two sentences, from its main insight>
>
> **Why now:** <a real reason tied to a project, a recurring question or a new find; never "recent">
>
> Also: [[<path>|<title>]] (<reason>) · [[<path>|<title>]] (<reason>)
```

and run `python3 system/scripts/build_status.py` so the Picks count updates. This block is the only part of Home this check may change.

## Part 3 · What needs a project, a note, or a merge

The standing question: "what needs projects or notes, and what needs merging?" Ask it every month and propose; change nothing until the owner ticks.

1. **Needs a project:** a cluster of 4+ chats, searches or finds about one thing the owner is doing or deciding, with no note in `projects/` that pulls them together. One row each: the cluster, what the project would be for, the notes it would link.
2. **Needs a note:** something the owner keeps asking about or capturing with nowhere to collect it (a topic map, a wiki page, a keeper draft, a how-to).
3. **Needs merging:** two or more notes that cover the same thing (branch chats, repeated questions, overlapping guides or to-do pages). Say which one stays, what moves into it, and that nothing is deleted: the others get a pointer line.
4. **Needs splitting or retiring:** a note that has grown to cover two subjects, or one nothing links to and nobody opens.

## After the owner ticks

Only when the owner asks: apply ticked Part 1 fixes (with a snapshot before and after), and for ticked Part 2 rows set nothing on the chats unless the owner says so; just link them from the report's *Revisited* line.

## Finish

Append to [[agent/log]]: `## [YYYY-MM-DD] check | Monthly check YYYY-MM (<tool>)` with problem and pick counts. Commit with `vgit.sh snapshot`.
