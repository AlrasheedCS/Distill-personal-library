#!/usr/bin/env python3
"""Automated X feed digests into Distill, using the xAI API's X Search tool.

Writes one note per topic and run to sources/feeds/<YYYY-MM-DD> <topic>.md,
shown on [[sources/feeds/Feeds]]. Topics live in system/feeds/feeds.json.

Run from the vault root:
  python3 system/scripts/x_feed_digest.py --dry-run           # show what it would search, no API call, no cost
  python3 system/scripts/x_feed_digest.py --topic ai-coding   # one topic
  python3 system/scripts/x_feed_digest.py --due               # every topic whose schedule is due
Key: put your xAI API key in the XAI_API_KEY environment variable, or in
~/.config/distill/xai_key (one line). Never inside the vault.
Cost: xAI charges per X post fetched plus model tokens (about $5 per 1,000 posts when this was written; check current pricing). Each run prints the counts.
Standard library only; no installs needed.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.request, urllib.error

ROOT = os.getcwd()
CONF = os.path.join(ROOT, "system/feeds/feeds.json")
OUT = os.path.join(ROOT, "sources/feeds")
API = "https://api.x.ai/v1/responses"
EVERY = {"daily": 1, "weekly": 7, "monthly": 30}

PROMPT = """You are building a digest of X posts for one reader. Topic: {name}.
What the reader wants: {focus}
Search X for posts from {start} to {end}{scope}. Search several distinct angles (tools, workflows, results, failures, plain-language descriptions), not just the topic name.
Select only posts with marginal information value: specific, firsthand, non-redundant. Ignore likes and follower counts. 5 to 12 posts at most; fewer is fine.
Write Markdown only, exactly in this shape:

## Top picks
### <short title>
- **Who / when:** @handle · YYYY-MM-DD · <original x.com URL>
- **What it says:** one or two sentences, concrete.
- **Why it matters:** one sentence.
- **Evidence:** demonstrated / firsthand / secondhand / speculation

(repeat for each pick)

## Ideas to try
- one line each, linking the post it came from

## Coverage
One or two lines: what you searched and what you could not check. Never invent posts or links; if nothing qualifies, say so."""

def key():
    k = os.environ.get("XAI_API_KEY")
    p = os.path.expanduser("~/.config/distill/xai_key")
    if not k and os.path.exists(p):
        k = open(p).read().strip()
    return k

def text_of(resp):
    if isinstance(resp.get("output_text"), str):
        return resp["output_text"]
    parts = []
    for item in resp.get("output", []):
        for c in item.get("content", []) or []:
            if c.get("type") in ("output_text", "text") and c.get("text"):
                parts.append(c["text"])
    return "\n".join(parts)

def call(model, prompt, tool, k):
    body = json.dumps({"model": model, "input": prompt, "tools": [tool]}).encode()
    req = urllib.request.Request(API, data=body, headers={"Authorization": "Bearer " + k, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)

def last_run(tid):
    if not os.path.isdir(OUT):
        return None
    ds = [f[:10] for f in os.listdir(OUT) if f.endswith(" " + tid + ".md")]
    return max(ds) if ds else None

def run_topic(t, model, dry, k):
    today = dt.date.today()
    start = today - dt.timedelta(days=t.get("lookback_days", 7))
    end = today + dt.timedelta(days=1)  # to_date is exclusive
    handles = [h.lstrip("@") for h in t.get("handles", []) if h.strip()]
    batches = [handles[i:i + 20] for i in range(0, len(handles), 20)]
    passes = [("your accounts", b) for b in batches]
    if t.get("also_all_x", True) or not batches:
        passes.append(("all of X", None))
    sections, usage = [], {"x_posts_fetched": 0, "calls": 0}
    for label, b in passes:
        tool = {"type": "x_search", "from_date": start.isoformat(), "to_date": end.isoformat()}
        scope = ""
        if b:
            tool["allowed_x_handles"] = b
            scope = ", only from these accounts: " + ", ".join("@" + h for h in b)
        prompt = PROMPT.format(name=t["name"], focus=t["focus"], start=start, end=today, scope=scope)
        if dry:
            print(f"  [{t['id']}] {label}: {len(b or [])} handles, {start} → {today}")
            continue
        try:
            resp = call(model, prompt, tool, k)
        except urllib.error.HTTPError as e:
            sys.exit(f"xAI API error {e.code}: {e.read().decode()[:400]}")
        usage["calls"] += 1
        d = (resp.get("usage") or {}).get("server_side_tool_usage_details") or {}
        usage["x_posts_fetched"] += int(d.get("x_posts_fetched", 0) or 0)
        sections.append((label, text_of(resp).strip()))
    if dry:
        return
    os.makedirs(OUT, exist_ok=True)
    fn = os.path.join(OUT, f"{today.isoformat()} {t['id']}.md")
    body = [f"""---
type: digest
topic: '{t['name']}'
topic_id: {t['id']}
period: '{start} → {today}'
saved: '{today}'
source: xai-api x_search
model: {model}
posts_fetched: {usage['x_posts_fetched']}
important: false
review: ''
status: new
cssclasses:
- note-search
---

# {t['name']}: {start:%d %b} – {today:%d %b %Y}

> [!back]
> ← [[sources/feeds/Feeds|Feeds]]

> [!info] Automated digest from X (xAI X Search). Picks and links come from the search; check a post before relying on it. Keep what's useful: tick it below or say "file my feed picks" and it becomes a find.
"""]
    for label, txt in sections:
        txt = re.sub(r"^## ", "### ", txt, flags=re.M) if len(sections) > 1 else txt
        body.append((f"\n## From {label}\n\n" if len(sections) > 1 else "\n") + txt + "\n")
    open(fn, "w", encoding="utf-8").write("".join(body))
    print(f"  wrote {os.path.relpath(fn, ROOT)} · {usage['calls']} searches · {usage['x_posts_fetched']} posts fetched (~${usage['x_posts_fetched'] * 0.005:.2f} + tokens)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic"); ap.add_argument("--due", action="store_true"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    conf = json.load(open(CONF, encoding="utf-8"))
    topics = conf["topics"]
    if a.topic:
        topics = [t for t in topics if t["id"] == a.topic]
    elif a.due:
        today = dt.date.today(); due = []
        for t in topics:
            lr = last_run(t["id"])
            if not lr or (today - dt.date.fromisoformat(lr)).days >= EVERY.get(t.get("schedule", "weekly"), 7):
                due.append(t)
        topics = due
    if not topics:
        print("Nothing to run."); return
    k = None if a.dry_run else key()
    if not a.dry_run and not k:
        sys.exit("No xAI API key: set XAI_API_KEY or create ~/.config/distill/xai_key (see the top of this script).")
    for t in topics:
        run_topic(t, conf.get("model", "grok-4"), a.dry_run, k)

if __name__ == "__main__":
    main()
