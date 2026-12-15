#!/usr/bin/env python3
"""Add a folded "Jump to" list to long chat notes (over 30,000 characters).

Safe to re-run: notes that already have the list are skipped, and nothing else
in the note is changed. Run from the vault root after saving or importing long
chats:  python3 system/scripts/add_jump_to.py   (add --dry to only count)
"""
import os, re, sys

LIMIT = 30000
DRY = "--dry" in sys.argv
MARK = "> [!note]- Jump to"

def link_target(h):
    # the same characters Obsidian drops when it builds a heading link
    t = re.sub(r"([:#|^\\\r\n]|%%|\[\[|\]\])", " ", h)
    return re.sub(r"\s+", " ", t).strip()

def label(h, n=72):
    t = re.sub(r"&#x20;|[\[\]|]", " ", h)
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"

def jump_block(body):
    h2 = [m.group(1).strip() for m in re.finditer(r"^## (.+)$", body, re.M)]
    h2 = [h for h in h2 if h not in ("About", "My highlights", "My notes and highlights")]
    nums = [m.group(1).strip() for m in re.finditer(r"^### (\d+\. .+)$", body, re.M)]
    if len(h2) + len(nums) < 4:
        return None
    parts = f"{len(nums)} prompts" if nums else f"{len(h2)} sections"
    L = [f"{MARK} ({parts})"]
    if h2:
        L.append("> " + " · ".join(f"[[#{link_target(h)}|{label(h, 40)}]]" for h in h2))
    if nums:
        L.append(">")
        for h in nums:
            num, rest = h.split(". ", 1)
            L.append(f"> - **{num}** [[#{link_target(h)}|{label(rest)}]]")
    return "\n".join(L)

done = skipped = 0
for d, ds, fs in os.walk("sources/chats"):
    if "/raw" in d or d.endswith("raw"):
        continue
    for f in fs:
        if not f.endswith(".md"):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        if len(s) < LIMIT or MARK in s:
            skipped += 1
            continue
        m = re.match(r"---\n.*?\n---\n", s, re.S)
        if not m:
            continue
        body = s[m.end():]
        block = jump_block(body)
        if not block:
            continue
        lines = body.split("\n")
        at = None
        for i, l in enumerate(lines[:12]):
            if l.startswith("> [!link]"):
                at = i
                while at + 1 < len(lines) and lines[at + 1].startswith(">"):
                    at += 1
                break
        if at is None:
            for i, l in enumerate(lines[:12]):
                if l.startswith("# "):
                    at = i
                    break
        if at is None:
            continue
        lines[at + 1:at + 1] = ["", block]
        if not DRY:
            open(p, "w", encoding="utf-8").write(s[:m.end()] + "\n".join(lines))
        done += 1
print(f"Jump to: {'would add to' if DRY else 'added to'} {done} long chat notes ({skipped} short or already done).")
