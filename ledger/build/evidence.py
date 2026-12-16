import json, re, os, glob
R = "/Users/joehahn/Library/CloudStorage/Dropbox/prog/claude/agent-banking-watch/reviews/"
def findings(f):
    s = open(R + f).read(); s = s[s.index("## Review"):]
    out = {}
    for it in re.split(r"\n(?=\d+\. \*\*Type)", s)[1:]:
        n = int(it.split(".")[0]); ev = re.search(r"\*\*Evidence:\*\*(.*)", it)
        out[n] = ev.group(1).strip() if ev else "none"
    return out
G, P = findings("2026-11-03-grok.md"), findings("2026-11-04-gpt.md")
def ev(raw):
    urls = list(dict.fromkeys(re.findall(r"https?://[^\s)\];,]+", raw)))
    low = raw.lower()
    if not urls: basis = "Reviewer's own judgment; no source cited"
    elif "snippet" in low or "not full-page" in low: basis = "Search-result snippets the reviewer found (pages not read in full)"
    else: basis = "Pages the reviewer read during its review"
    return {"basis": basis, "urls": urls[:4]}
GMAP = {"p24": [1], "p03": [2], "p45": [2], "p47": [3], "p14": [4], "p09": [5], "p29": [5], "p05": [6], "p08": [6], "p26": [7],
        "p13": [8], "p18": [9], "p31": [10], "p23": [11], "p04": [11], "p16": [12], "p17": [12], "p20": [12], "p38": [12], "p43": [12]}
PMAP = {"p23": [1, 3], "p35": [2], "p16": [4, 11], "p05": [5], "p06": [6], "p02": [7], "p22": [7], "p11": [8], "p20": [8], "p40": [9],
        "p14": [10], "p13": [12], "p19": [13], "p43": [14], "p28": [15], "p24": [16], "p34": [17], "p03": [18], "p07": [19], "p17": [20], "p47": [20]}
SONAR = {"basis": "Sonar's own web search; it reports a source per claim but mostly couldn't open the pages", "urls": []}
TIE = {"basis": "Ruled only on the evidence Claude supplied (draft text, finding, Claude's verdict, the ledger's source passages); no web access", "urls": []}
AB2 = {"basis": "Pages the reviewer read during its review", "urls": ["https://www.americanbanker.com/news/banks-are-blocking-external-ai-agents-is-this-sustainable"]}
writes = []; os.makedirs("seed7", exist_ok=True)
for f in sorted(glob.glob("live/paragraphs/*.json")):
    doc = json.load(open(f)); pid = doc["id"]; gi = pi = 0; changed = False
    for r in doc.get("reviews", []):
        who = r["reviewer"]
        if who.startswith("Grok"):
            ns = GMAP.get(pid, [])
            r["evidence"] = AB2 if pid == "p02" else (ev(G[ns[min(gi, len(ns) - 1)]]) if ns else {"basis": "Reviewer's own judgment; no source cited", "urls": []}); gi += 1
        elif "tie-break" in who:
            r["evidence"] = TIE
        elif who.startswith("GPT"):
            ns = PMAP.get(pid, []); r["evidence"] = ev(P[ns[min(pi, len(ns) - 1)]]) if ns else {"basis": "unknown", "urls": []}; pi += 1
        elif who.startswith("Sonar"):
            r["evidence"] = SONAR
        changed = True
    if pid == "p08":
        for i in doc["issues"]:
            if "Morgan Stanley" in i["text"]: i["text"] = "Add Morgan Stanley to the blocking list, citing [2] (it names Morgan Stanley among five banks blocking agents)."
    if changed:
        json.dump({"reviews": doc["reviews"], "issues": doc["issues"]}, open(f"seed7/{pid}.json", "w"))
        writes.append({"op": "update", "collection": "paragraphs", "doc_id": pid, "file_path": os.path.abspath(f"seed7/{pid}.json")})
print(len(writes)); json.dump(writes, open("writes7.json", "w"))
x = json.load(open("seed7/p08.json")); print(json.dumps(x["reviews"][0]["evidence"])); print(x["issues"])
