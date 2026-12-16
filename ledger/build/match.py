import json, re, math, collections
d = json.load(open("units.json"))
STOP = set("""a an the and or of to in on for with by from as at is are was were be been it its this that these those
their them they he she his her we our you your not no can could would should may might will has have had do does did
than then so such into over under about after before more most less other some any each every which who whom what when
where how also only just very most many much one two three new says said""".split())
def norm(t): return re.sub(r"\s+"," ",t).replace("’","'").replace("“",'"').replace("”",'"').replace("–","-").replace("—","-")
def toks(t):
    return [w for w in re.findall(r"[a-z0-9$%][a-z0-9$%.'-]*[a-z0-9%]|[a-z0-9]", norm(t).lower()) if w not in STOP]
def chunks(text):
    text = norm(re.sub(r"[ \t]+", " ", text))
    sents = re.split(r"(?<=[.!?])\s+|\n+", text)
    sents = [s.strip() for s in sents if len(s.strip()) > 25]
    out = []
    for i in range(len(sents)):
        c = sents[i]
        if len(c) < 160 and i + 1 < len(sents): c = c + " " + sents[i+1]
        out.append(c[:600])
    return out
src = {}
for n in d["sources"]:
    try: src[int(n)] = open(f"src/{int(n):02d}.txt").read()
    except FileNotFoundError: src[int(n)] = ""
df = collections.Counter()
allch = {n: chunks(t) for n, t in src.items()}
for n, cs in allch.items():
    for c in cs: df.update(set(toks(c)))
N = sum(len(c) for c in allch.values()) or 1
def weight(w):
    base = math.log(N / (1 + df[w]))
    if re.search(r"\d", w): base *= 3
    return base
results = {}
for u in d["units"]:
    text = re.sub(r"\*+", "", u["md"])
    sents = re.split(r"(?<=[.!?\]])\s+(?=[A-Z\"(])", text.replace("\n", " "))
    per = {}
    for s in sents:
        for n in map(int, re.findall(r"\[(\d+)\]", s)):
            per.setdefault(n, []).append(re.sub(r"\[\d+\]", "", s).strip())
    out = []
    for n, ss in per.items():
        claim = " ".join(ss)
        q = set(toks(claim))
        scored = sorted(((sum(weight(w) for w in q & set(toks(c))), c) for c in allch.get(n, [])), reverse=True)
        seen, top = set(), []
        for sc, c in scored:
            if c[:60] in seen: continue
            seen.add(c[:60]); top.append((round(sc,1), c))
            if len(top) == 3: break
        bs, best = top[0] if top else (0, "")
        quotes = re.findall(r'"([^"]{8,})"', norm(claim))
        srcn = norm(src[n]).lower()
        qcheck = []
        for qt in quotes:
            core = re.sub(r"\[[^\]]*\]", "", qt).strip(" .,").lower()
            parts = [p.strip() for p in re.split(r"\.\.\.|…", core) if len(p.strip()) > 5]
            qcheck.append({"quote": qt, "found": all(p in srcn for p in parts)})
        out.append({"n": n, "claim": claim, "passage": best, "score": bs, "alts": [c for _, c in top], "quotes": qcheck})
    results[u["id"]] = out
json.dump(results, open("matches.json", "w"), indent=1)
