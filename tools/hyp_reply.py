"""Post Claude replies to Hypothes.is annotations. Usage: hyp_reply.py replies.json
replies.json: [{"parent": id, "text": "Claude: ..."}]"""
import json, sys, urllib.request
from pathlib import Path
STATE = "/Users/yosemite/githubs/grantmaking-toolkit/.hypothesis_processed.json"
tok = None
for line in Path.home().joinpath("githubs/claude_code_misc_work/scripts/.env").read_text().splitlines():
    if line.strip().startswith("hypothesis_PAT"):
        tok = line.split("=", 1)[1].strip().strip('"').strip("'")
assert tok, "no token"
H = {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}
st = json.load(open(STATE))
for r in json.load(open(sys.argv[1])):
    p = json.load(urllib.request.urlopen(urllib.request.Request(
        "https://api.hypothes.is/api/annotations/" + r["parent"], headers=H), timeout=30))
    body = {"uri": p["uri"], "references": p.get("references", []) + [p["id"]], "text": r["text"],
            "group": p["group"], "permissions": {"read": ["group:" + p["group"]]}}
    out = json.load(urllib.request.urlopen(urllib.request.Request(
        "https://api.hypothes.is/api/annotations", data=json.dumps(body).encode(), headers=H, method="POST"), timeout=30))
    print("posted", out["id"], "->", r["parent"], out["permissions"]["read"])
    if r["parent"] not in st["processed"]:
        st["processed"].append(r["parent"])
json.dump(st, open(STATE, "w"), indent=1)
