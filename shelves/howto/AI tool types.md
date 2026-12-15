---
type: guide
about: 'What skill, plugin, MCP server, connector and app each mean, where each lives, and why the difference matters'
area: AI
saved: '2025-01-01'
review: ''
priority: ''
example: false
---

# AI tool types

> [!info] A guide shipped with Distill. What the words mean, where each kind lives, and why the difference matters. Finds and keepers record it in `tool_kind` (one of: skill · plugin · MCP server · connector · ChatGPT app · browser extension · Obsidian plugin · CLI tool · agent harness · bot · app or service · library or repo · model · prompt · website · mixed) and `works_with` (Claude, Claude Code, ChatGPT, Codex, Grok, Obsidian, any). The tools change fast: check a definition before relying on it.

| Kind | What it is | Where it lives / how you add it | Can it act on its own? |
|---|---|---|---|
| **Skill** | A folder of instructions (a `SKILL.md`, sometimes scripts) an AI loads only when a task needs it | Claude (account or project), Claude Code, Codex; added as files or inside a plugin | No: it's guidance; it acts only through the AI's existing tools |
| **Plugin** (Claude Code, Codex) | A package that bundles skills, slash commands, subagents, hooks and MCP servers | Installed from a marketplace | Yes, if it includes hooks or MCP servers |
| **MCP server** | A program speaking the Model Context Protocol that gives an AI new tools or data | Runs on your computer or remotely; you register it in the AI app | Yes: it does whatever its tools do |
| **Connector** | An MCP server set up for you inside the Claude or ChatGPT app | Settings → Connectors | Yes, within what you allowed |
| **ChatGPT app** | An integration inside ChatGPT | ChatGPT's app directory | Yes, in that service |
| **Browser extension** | An add-on in your browser | The browser's extension store | Some act; a clipper only saves |
| **Obsidian plugin** | Runs inside Obsidian; AI only if it calls a model | Obsidian → Community plugins | Inside the vault |
| **CLI tool** | A command-line program | Terminal (Homebrew, npm, pip) | When an agent or you run it |
| **Agent harness** | The program that runs the model in a loop with tools | An app or CLI (e.g. Claude Code, Codex) | Yes |
| **Bot** | A standing or scheduled agent | A service or your own scheduler | Yes, on its schedule |
| **App or service** | A standalone product | Its own app or website | Depends |
| **Library or repo** | Code you build with | GitHub, a package manager | No, until you build with it |
| **Model** | The AI itself | Chosen in an app or API | — |
| **Prompt** | Reusable text you give a model | Your notes, keepers, skills | No |

## Why the difference matters

- **Risk:** skills and prompts only guide; MCP servers, connectors, plugins with hooks, extensions and bots can *do* things (read your data, change files, send messages). Check those before installing, and prefer ones from known makers.
- **Where it works:** a Claude Code plugin doesn't work in ChatGPT; a ChatGPT app doesn't work in Claude; an MCP server can work in several. That's what `works_with` records.
- **Cost and upkeep:** each MCP server or plugin adds tools to every session (more context, more usage); skills load only when needed. Keep the always-on set small.
- **Install level:** account- or user-level (every session gets it) vs a copy inside a project or vault (only there, and it has to be kept up to date).

Related: [[sources/finds/AI finds]] (view *Tools by kind*)
