import json, os, urllib.request, sys
ENV = "/Users/joehahn/Library/CloudStorage/Dropbox/prog/claude/agent-banking-watch/.env"
key = next(l.split("=",1)[1].strip() for l in open(ENV) if l.startswith("TAVILY_API_KEY="))
d = json.load(open("units.json")); S = d["sources"]
todo = [s for s in S.values() if not os.path.exists(f"src/{int(s['n']):02d}.txt")]
status = {}
for i in range(0, len(todo), 10):
    batch = todo[i:i+10]
    body = json.dumps({"urls": [s["url"] for s in batch], "extract_depth": "advanced"}).encode()
    req = urllib.request.Request("https://api.tavily.com/extract", data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    try:
        out = json.load(urllib.request.urlopen(req, timeout=180))
    except Exception as e:
        print("batch error", type(e).__name__, e); continue
    got = {r["url"]: r.get("raw_content") or "" for r in out.get("results", [])}
    for s in batch:
        txt = got.get(s["url"], "")
        n = int(s["n"])
        if len(txt) > 500:
            open(f"src/{n:02d}.txt", "w").write(txt)
        print(n, len(txt), s["url"][:80])
