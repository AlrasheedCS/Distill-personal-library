#!/usr/bin/env python3
"""Rebuild agent/status.md: small live-ish counts shown on Home (captures waiting in To sort, drafts waiting).
Read-only on everything except agent/status.md. Run from the vault root (build_index.py runs it too)."""
import re, glob, datetime
t = open("inbox/Inbox.md", encoding="utf-8").read()
new = t.split("## New captures", 1)[1] if "## New captures" in t else ""
new = re.sub(r"%%.*?%%", "", new, flags=re.S)
# only what came after the last "[!ai] Filed" box
parts = re.split(r"^> \[!ai\] Filed[^\n]*\n(?:>[^\n]*\n?)*", new, flags=re.M)
tail = parts[-1]
lines = [l for l in tail.split("\n") if l.strip()]
boxes = sum(1 for l in lines if re.match(r"\s*- \[ \]", l))
urls = sum(len(re.findall(r"https?://", l)) for l in lines if not re.match(r"\s*- \[[ x]\]", l))
paras = len([p for p in re.split(r"\n\s*\n", tail) if p.strip()])
waiting = boxes + urls if (boxes + urls) else paras
import os as _os
caps = [f for f in glob.glob("inbox/captures/*.md") if "status: filed" not in open(f, encoding="utf-8").read()[:600]]
waiting = len(caps) + (waiting if lines else 0)
lines = lines or caps
drafts = len([f for f in glob.glob("agent/outputs/*-candidates/*.md") if not f.endswith("README.md")])
now = datetime.date.today().isoformat()
out = f"""---
type: status
maintained_by: script
---

# Status

Rebuilt by `system/scripts/status` whenever an AI runs the rebuild scripts (not live). Last rebuilt {now}.

## To sort

📥 **[[inbox/Inbox|Inbox]]**: {"nothing waiting" if not lines else f"about {waiting} capture{'s' if waiting != 1 else ''} waiting"} · say "sort my inbox" to file them

## Drafts

🗂 {drafts} AI drafts waiting for you (how-tos, prompts, ideas, questions): see *Waiting for you* below
"""
out = out.replace("`system/scripts/status`", "`system/scripts/build_status.py`")
open("agent/status.md", "w", encoding="utf-8").write(out)
print(f"Status rebuilt: {waiting if lines else 0} captures waiting, {drafts} drafts.")

# ---- Home v2: refresh the script-kept blocks between markers (status line, current focus) ----
import os
def fm(text, key):
    m = re.search(r"^---\n(.*?)\n---", text, re.S)
    if not m: return ""
    k = re.search(r"^" + key + r":\s*(.*)$", m.group(1), re.M)
    return k.group(1).strip().strip("'\"") if k else ""
home_p = "Home.md"
if os.path.exists(home_p):
    home = open(home_p, encoding="utf-8").read()
    rev = re.search(r"(?:<!-- REVISIT:START -->|%% REVISIT:START %%)(.*?)(?:<!-- REVISIT:END -->|%% REVISIT:END %%)", home, re.S)
    picks = len(re.findall(r"\[\[", rev.group(1))) if rev else 0
    waiting_n = waiting if lines else 0
    # To sort has no number here: it went stale between script runs. Home shows a live list instead (Home.base, "To sort").
    status = ('> [!status]\n> 📥 [[inbox/Inbox|Inbox]] (live list below) · 📝 Drafts **%d** · ✨ Picks **%d** · '
              '⚡ [[shelves/prompts/Short prompts and tips|Short prompts]] · '
              '🔎 [[shelves/howto/Find a project or chat|Search]]') % (drafts, picks)
    allmd = {}
    skipped = 0
    for p in glob.glob("**/*.md", recursive=True):
        if p.startswith((".obsidian", "system/archive/")) or "/raw/" in p: continue
        try: allmd[p] = open(p, encoding="utf-8", errors="ignore").read()
        except OSError: skipped += 1  # iCloud-only file (not downloaded on this Mac)
    if skipped: print(f"Note: {skipped} notes are in iCloud only and were skipped; set the vault folder to Keep Downloaded.")
    items = []
    projs = []
    for p in sorted(glob.glob("projects/*.md") + glob.glob("projects/*/*.md")):
        t = allmd.get(p, "")
        if fm(t, "type") != "project" or fm(t, "status") != "active": continue
        now = fm(t, "now") == "true"
        try: rank = float(fm(t, "rank"))
        except ValueError: rank = 9999
        projs.append((not now, rank, p))
    # Owner's picks first (now: true), then by the owner's rank (1 = first), then by name.
    for notnow, rank, p in sorted(projs):
        name = os.path.basename(p)[:-3]
        n = sum(1 for q, s in allmd.items() if q != p and ("[[" + p[:-3]) in s and q.startswith("sources/"))
        label = ("Picked now" if not notnow else "Active project") + (f" · rank {rank:g}" if rank != 9999 else "")
        items.append(f"> - **[[{p[:-3]}|{name}]]** {label} · {n} linked note{'s' if n != 1 else ''}")
    for p, t in allmd.items():
        if p.startswith("sources/chats/") and fm(t, "active") == "true":
            about = fm(t, "about")[:90]
            items.append(f"> - **[[{p[:-3]}|{os.path.basename(p)[:-3]}]]** Active chat · {about}")
    focus = "> [!cards] Current focus\n" + ("\n".join(items[:6]) if items else "> - **Nothing marked active** Set `active: true` on a chat or `status: active` on a project")
    def put(h, tag, body):
        # Markers are Obsidian comments (%% … %%), hidden in both views; blank lines keep the callout between them rendering in editing view.
        pat = r"(?:<!-- %s:START -->|%%%% %s:START %%%%).*?(?:<!-- %s:END -->|%%%% %s:END %%%%)" % (tag, tag, tag, tag)
        return re.sub(pat, lambda m: "%%%% %s:START %%%%\n\n" % tag + body.strip("\n") + "\n\n%%%% %s:END %%%%" % tag, h, flags=re.S)
    new_home = put(put(home, "STATUS", status), "FOCUS", focus)
    if new_home != home:
        open(home_p, "w", encoding="utf-8").write(new_home)
        print("Home status line and Current focus refreshed.")
