#!/usr/bin/env python3
"""Rebuild Launchpad.md: every ChatGPT and Claude project with its chats, each linked to its note and
to the original chat. Read-only on chat notes. Run from the vault root (build_index.py runs it too)."""
import glob, re, os, collections, yaml
APPS = [("chatgpt", "ChatGPT & Codex", "ChatGPT home"), ("claude", "Claude & Claude Code", "Claude home"), ("grok", "Grok", "Grok home")]
def meta(p):
    t = open(p, encoding="utf-8").read()
    if not t.startswith("---"): return None, t
    try: return yaml.safe_load(t.split("---", 2)[1]) or {}, t
    except Exception: return None, t
def title(p, t):
    m = re.search(r"^# (.+)$", t, re.M); return (m.group(1) if m else os.path.basename(p)[:-3]).strip()
def line(p, d, t):
    u = d.get("url") or ""
    op = f" · [open ↗]({u})" if str(u).startswith("http") else ""
    a = str(d.get("about") or "").replace("|", "/").replace("\n", " ")
    a = re.sub(r"^[^—]{0,80}— ", "", a)[:110]
    star = "⭐ " if d.get("priority") == "high" or d.get("active") else ""
    return f"- {star}[[{p[:-3]}|{title(p, t)}]]{op}" + (f" · {a}" if a else "")
out = ["---\ncssclasses:\n- hub\ntype: dashboard\nmaintained_by: script\n---\n", "# Launchpad", "> [!back]\n> ← [[Home]]\n",
       "Every project and chat from ChatGPT and Claude in one place. Click a name to open the note, **open ↗** to continue the chat in the app. Find by meaning with Omnisearch (⌘⇧O): search what a chat was *about*, not its title. Guide: [[shelves/howto/Find a project or chat]]. Rebuilt by `system/scripts/build_launchpad.py`; edits here are overwritten.\n",
       "## Active\n\nChats with `active: true` (set it in a chat's properties) or `priority: high`, across both apps.\n\n```base\nfilters:\n  or:\n  - active == true\n  - priority == \"high\"\nproperties:\n  file.name:\n    displayName: Chat\n  url:\n    displayName: Open\nviews:\n- type: table\n  name: Active\n  order:\n  - file.name\n  - url\n  - about\n  - source\n```\n"]
total = 0
for app, label, home in APPS:
    base = f"sources/chats/{app}"
    projects = collections.defaultdict(list); loose = []; code = []
    hubs = {}
    for p in sorted(glob.glob(f"{base}/**/*.md", recursive=True)):
        if "/raw/" in p: continue
        d, t = meta(p)
        if not d: continue
        if d.get("type") == "chat-project":
            body = t.split("---", 2)[2]
            m = re.search(r"^# .+\n+([^\n#>%`].+)", body, re.M)
            hubs[os.path.dirname(p)] = (p, m.group(1).strip() if m else "")
            continue
        if d.get("type") != "chat" or d.get("example"): continue
        total += 1
        if d.get("kind") == "code": code.append((p, d, t))
        elif "/projects/" in p: projects[os.path.dirname(p)].append((p, d, t))
        else: loose.append((p, d, t))
    n = sum(len(v) for v in projects.values()) + len(loose) + len(code)
    out.append(f"## {label}\n\n{n} chats · {len(projects)} projects · hub: [[{home}]]\n")
    for folder in sorted(projects, key=lambda f: -len(projects[f])):
        name = os.path.basename(folder); chats = projects[folder]
        hp, purpose = hubs.get(folder, (None, ""))
        hub = f"[[{hp[:-3]}|hub]] · " if hp else ""
        out.append(f"> [!folder]- {name} ({len(chats)})\n> {hub}{purpose}\n>")
        for p, d, t in sorted(chats, key=lambda x: str(x[1].get("saved", "")), reverse=True):
            out.append("> " + line(p, d, t))
        out.append("")
    if loose:
        out.append(f"> [!folder]- Not in a project ({len(loose)})")
        for p, d, t in sorted(loose, key=lambda x: str(x[1].get("saved", "")), reverse=True): out.append("> " + line(p, d, t))
        out.append("")
    if code:
        out.append(f"> [!folder]- Code sessions ({len(code)})")
        for p, d, t in code: out.append("> " + line(p, d, t))
        out.append("")
out.append("[[Home]]")
open("Launchpad.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"Launchpad rebuilt: {total} chats.")
