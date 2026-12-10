"""Fetch annotations for the toolkit page and print new ones (not in processed, not Claude replies)."""
import json, sys, urllib.request
STATE = "/Users/yosemite/githubs/grantmaking-toolkit/.hypothesis_processed.json"
URIS = ["https://grantmaking-toolkit.netlify.app/", "https://grantmaking-toolkit.netlify.app",
        "https://grantmaking-toolkit.netlify.app/index.html"]
st = json.load(open(STATE))
rows, seen = [], set()
for u in URIS:
    q = "https://api.hypothes.is/api/search?limit=200&sort=created&order=asc&uri=" + urllib.parse.quote(u, safe="")
    for r in json.load(urllib.request.urlopen(q, timeout=30))["rows"]:
        if r["id"] not in seen:
            seen.add(r["id"]); rows.append(r)
trusted = {"acct:daaronr@hypothes.is", "acct:unjournal@hypothes.is"}
newest = st.get("last_activity")
for r in rows:
    if r["user"] in trusted and not r["text"].startswith(("Claude:", "Codex:")):
        t = max(r["created"], r["updated"])
        if not newest or t > newest:
            newest = t
st["last_activity"] = newest
json.dump(st, open(STATE, "w"), indent=1)
new = [r for r in rows if r["id"] not in st["processed"] and not r["text"].startswith(("Claude:", "Codex:"))]
print("last_activity", newest, "| new:", len(new))
for r in new:
    ex = ""
    for t in r.get("target", []):
        for s in t.get("selector", []):
            if s.get("type") == "TextQuoteSelector":
                ex = s.get("exact", "")
    print(json.dumps({"id": r["id"], "user": r["user"], "created": r["created"], "refs": r.get("references", []),
                      "group": r["group"], "uri": r["uri"], "quote": ex, "text": r["text"],
                      "link": r["links"].get("incontext")}, ensure_ascii=False))
