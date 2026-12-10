import json, urllib.request, urllib.parse
uris = ["https://grantmaking-toolkit.netlify.app/", "https://grantmaking-toolkit.netlify.app", "https://grantmaking-toolkit.netlify.app/index.html"]
rows = {}
for u in uris:
    q = urllib.parse.urlencode({"uri": u, "limit": 200, "sort": "created", "order": "asc"})
    with urllib.request.urlopen("https://api.hypothes.is/api/search?" + q, timeout=30) as r:
        for a in json.load(r)["rows"]:
            quote = ""
            for t in a.get("target", []):
                for sel in t.get("selector", []) or []:
                    if sel.get("type") == "TextQuoteSelector":
                        quote = sel.get("exact", "")
            rows[a["id"]] = {"id": a["id"], "user": a["user"].replace("acct:", "").replace("@hypothes.is", ""),
                             "created": a["created"], "references": a.get("references", []),
                             "quote": quote, "text": a["text"], "link": a["links"].get("incontext", "")}
rows = sorted(rows.values(), key=lambda x: x["created"])
json.dump(rows, open("/Users/yosemite/githubs/grantmaking-toolkit/provenance/hypothesis_threads.json", "w"), indent=1, ensure_ascii=False)
top = [r for r in rows if not r["references"]]
replies = {}
for r in rows:
    if r["references"]:
        replies.setdefault(r["references"][0], []).append(r)
L = ["# Hypothes.is comment threads on the page", "",
     "Exported " + rows[-1]["created"][:10] + " from the public Hypothes.is API. David Reinstein's comments (account `daaronr`) drove the edits; replies starting \"Claude:\" were posted by Claude from The Unjournal's account after each change was deployed.", ""]
for i, t in enumerate(top, 1):
    L.append(f"## {i}. On \"{t['quote'][:90]}\"")
    L.append("")
    L.append(f"**David ({t['created'][:16].replace('T', ' ')} UTC):** {t['text'].strip()}")
    L.append("")
    for rp in replies.get(t["id"], []):
        who = "Claude" if rp["text"].startswith("Claude:") else rp["user"]
        L.append(f"> **{who}:** {rp['text'].strip().removeprefix('Claude:').strip()}")
        L.append("")
    L.append(f"[Open in context]({t['link']})")
    L.append("")
open("/Users/yosemite/githubs/grantmaking-toolkit/provenance/hypothesis_threads.md", "w").write("\n".join(L))
print(len(rows), "annotations,", len(top), "top-level")
