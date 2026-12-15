---
type: guide
summary: "How an AI reviews your finds on request: a digest for a week or month, a usefulness ranking, or the finds that answer a question."
---

# Review finds

Run only when the owner asks. **Never change a find, its marks or Quotes and excerpts**: results go in new notes in `agent/outputs/`. Read finds through their properties and text; X links can't be opened.

**1. Digest** ("give me this week's / this month's findings")
- Every find, quote and excerpt saved in the period (`saved` date), grouped by area and category.
- For each: one line on what it is and why it might matter, linked.
- Then: **Top 5** worth your time, **ideas** for your projects, **resource lists** with their 3 best items, and anything that looks like a **keeper**.
- Save as `agent/outputs/digests/<YYYY-MM or YYYY-Www>.md`.

**2. Ranking** ("rank my AI finds", "rank the resource lists")
- Score each find (and each item inside resource lists) 1–5 for usefulness **to the owner** (their projects in `projects/`, their preferences in [[system/How I like to work]], their Keepers), with a one-line reason. Mark the owner's own `useful` score where set; never override it.
- Save as `agent/outputs/rankings/<YYYY-MM-DD> <what>.md`.

**3. Question** ("which finds help with X?")
- The finds, list items, quotes and chats that bear on the question, best first, each with why; say plainly if the vault has little on it.
- Save as `agent/outputs/rankings/<YYYY-MM-DD> <question>.md` if the owner wants to keep it.

**Ordering (from gwern's seriate):** put lists in a *logical* order (related items next to each other), not by date or alphabet. Then check the result holds **the same items**, none dropped, added or reworded, and say so at the end ("all N items kept").

Label lines `[source]` (a find says it) or `[inferred]` (your judgement). Log it in [[agent/log]].
