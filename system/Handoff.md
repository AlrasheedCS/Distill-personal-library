---
type: guide
summary: "Start here in a new AI chat: how to open the vault from each tool, its current state and open work."
---

# Handoff: picking up Distill in a new chat

Read this when you open the vault in a new chat with any AI. Together with [[AGENTS]] (the rules) and [[system/Decisions]] (why things are the way they are), it's everything a new AI needs. Nothing depends on remembering an old conversation.

**Read in this order:** [[AGENTS]] → [[system/How I like to work]] → this page → [[system/Decisions]] → the last ~10 entries of [[agent/log]]. For a specific job: [[system/How this vault works]] (the map), [[system/Property guide]] (properties), [[system/prompts/Save this chat]] (saving), [[system/prompts/Sort my inbox]] (sorting captures).

## Opening the vault from each tool

| Tool | Can it read and write the vault? | How |
|---|---|---|
| **Claude desktop app** (a chat or Claude Code session linked to your computer) | Yes | Connect the vault folder, and the version-history folder if you use `vgit.sh`. Then paste a starter prompt below |
| **Claude Code** (terminal, in the vault folder) | Yes | It reads [[CLAUDE]], which points to AGENTS.md |
| **Codex** (app or CLI, in the vault folder) | Yes | It reads AGENTS.md by itself. Allow it to write to the history folder too (it's outside the vault), or it can't commit |
| **ChatGPT** (web or app chat) | No, not directly | Use Codex for vault work, or upload AGENTS.md and the notes you want it to read |
| **A chat not linked to your computer** | No | Upload AGENTS.md, this page and the notes needed; copy its output in yourself |

**Lean starter prompt** (for just saving a chat or filing captures; much cheaper):

> This is my Obsidian vault "Distill". Read AGENTS.md's lean start and follow it, then [task, e.g. save this chat / sort my inbox]. Ask before changing or deleting anything that isn't new.

**Full starter prompt** (for anything bigger; paste into a new chat that has the vault folder):

> This is my Obsidian vault "Distill". Before doing anything, read AGENTS.md in full, then system/How I like to work.md, system/Handoff.md, system/Decisions.md and the last 10 entries of agent/log.md (don't read system/Index.md whole; search it). Follow AGENTS.md exactly: add freely in agent/, ask me before changing or deleting anything else, never touch My highlights, My notes and highlights, the Scope section on Home, or my review/priority marks. Sign your log entries with your tool name. Then tell me in 3 lines what state the vault is in, and wait for my request.

## Current state

%% AIs keep this current: counts of chats, searches, finds and projects; what the script-built views are; plugins in use; how many problems the vault check reports. %%

- A fresh vault: no chats saved yet. Start with [[system/How to use Distill#Getting set up|Getting set up]].
- **Script-built views:** [[system/Index]], [[Launchpad]], [[agent/questions/Questions asked]], [[agent/trails/Trails to follow]], Home's status line and Current focus. Rebuild them with `build_index.py`, `build_questions.py` and `build_trails.py`; never edit them by hand.
- **Version history:** optional, kept outside the vault. Create it once with `bash system/scripts/vgit.sh init`; then commit before and after every change with `vgit.sh snapshot`.

## Open work

- [ ] 

## Last session
