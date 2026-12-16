import json, re, urllib.parse
from content import OVERRIDE, SUPPORT, WHY, REVIEWS, ISSUES, SUGGEST
from find import text
d = json.load(open("units.json")); M = json.load(open("matches.json")); S = d["sources"]
def clean(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*|__|\\\*", "", t)
    return re.sub(r"\s+", " ", t).strip()
def plainphrase(p): return re.sub(r"[\[\]]", "", clean(p))
def window(n, phrase, b=260, a=380):
    t = text(n); i = t.lower().find(phrase.lower())
    if i < 0: return None
    s = clean(t[max(0, i-b): i+len(phrase)+a]).replace("[", "").replace("]", "")
    p = plainphrase(phrase)
    k = s.lower().find(p.lower())
    if k < 0: return s[:500]
    bounds = [m.end() for m in re.finditer(r"[.!?][\"”’)]?\s+(?=[A-Z\"“*])", s[:k])]
    start = bounds[-1] if bounds else max(0, s.rfind(" ", 0, max(0, k - 60)) + 1) if k > 60 else 0
    ends = [m.end() for m in re.finditer(r"[.!?][\"”’)]?(?=\s|$)", s[k+len(p):])]
    base = k + len(p)
    end = next((base + e for e in ends if base + e - start >= 150), len(s))
    return s[start:end].strip(" *")
TELLS = [r"\bthe deeper problem\b", r"\bis not [^.]{0,60}\. It is\b", r"\bprecisely because\b", r"\bthat tension\b", r"\bruns both ways\b", r"\bstopgap\b"]
docs = []
for u in d["units"]:
    uid = u["id"]; refs = []
    by_n = {m["n"]: m for m in M.get(uid, [])}
    for n in u["cites"]:
        s = S[str(n)]; m = by_n.get(n, {})
        ph = OVERRIDE.get((uid, n), "")
        passage = (window(n, ph) if ph else None) or clean(m.get("passage", ""))
        sup, note = SUPPORT.get((uid, n), ("supports", ""))
        if ph is None: passage = ""
        link = s["url"]
        if ph and window(n, ph):
            frag = plainphrase(ph).strip(" .")
            link = s["url"].split("#")[0] + "#:~:text=" + urllib.parse.quote(frag, safe="")
        refs.append({"n": n, "title": s["title"], "url": s["url"], "link": link, "support": sup, "note": note,
                     "passage": passage[:700],
                     "quotes": [{"q": q["quote"], "found": q["found"]} for q in m.get("quotes", [])]})
    issues = [{"kind": k, "text": t} for k, t in ISSUES.get(uid, [])]
    plain = re.sub(r"\[\d+\]|\*+", "", u["md"]).replace("\n", " ")
    for sent in re.split(r"(?<=[.!?])\s+", plain):
        w = len(sent.split())
        if w > 38: issues.append({"kind": "style", "text": f"Long sentence ({w} words): \"{sent[:70]}…\""})
    for r in refs:
        if r["support"] in ("not found", "weak") and not any(i["kind"] == "source" and f"[{r['n']}]" in i["text"] for i in issues):
            issues.append({"kind": "source", "text": f"[{r['n']}]: {r['note']}"})
        for q in r["quotes"]:
            if not q["found"] and "[" not in q["q"] and len(q["q"]) > 12 and r["support"] != "partly":
                issues.append({"kind": "source", "text": f"Quote not found verbatim in [{r['n']}]: \"{q['q'][:60]}\""})
    for k, i in enumerate(issues): i["id"] = f"{uid}-i{k + 1}"  # each Use/Skip needs its own key
    sev = "fix" if any(i["kind"] in ("fix", "source") for i in issues) else ("style" if issues else "ok")
    docs.append({"id": uid, "order": u["order"], "section": u["section"] if u["order"] > 1 else "Front matter",
                 "group": u.get("group") or "", "md": u["md"], "words": u["words"],
                 "why": WHY.get(uid, ""), "refs": refs,
                 "reviews": [{"reviewer": a, "finding": b, "verdict": c, "comment": e} for a, b, c, e in REVIEWS.get(uid, [])],
                 "issues": issues, "state": sev, "suggest": SUGGEST.get(uid, "keep"), "version": "v1"})
for x in docs:
    if x["section"] == "What to watch" and x["order"] >= 48: x["section"] = "Back matter"
summary = {"version": "v1", "draft": "drafts/paper-v1.md", "asOf": "2026-11-04", "words": sum(x["words"] for x in docs),
           "target": 2000, "paragraphs": len(docs), "sources": len(S),
           "reviewersRun": ["Grok 4.7 (2026-11-03)"], "reviewersPending": ["GPT-6.1 Sol", "Sonar Pro (fact-check)"],
           "note": "Passages were read from each source with Tavily on 2026-11-04 and matched to the citing sentence; the closest passage is shown, so click through when it looks off."}
json.dump({"paragraphs": docs, "summary": summary}, open("ledger.json", "w"), indent=1)
from collections import Counter
print(len(docs), summary["words"], Counter(x["state"] for x in docs), Counter(r["support"] for x in docs for r in x["refs"]))
print(sum(len(x["issues"]) for x in docs), "issues;", max(len(json.dumps(x)) for x in docs), "max doc bytes")
for x in docs:
    for r in x["refs"]:
        if len(r["passage"]) < 60: print("SHORT", x["id"], r["n"], repr(r["passage"][:80]))
