#!/usr/bin/env python3
"""Outside reviews of a draft by non-Anthropic models through OpenRouter.

  python3 -I scripts/review.py drafts/paper-v1.md            # all three reviewers
  python3 -I scripts/review.py drafts/paper-v1.md --dry-run  # show models and prompt size only
  python3 -I scripts/review.py drafts/paper-v1.md --only grok,gpt
  python3 -I scripts/review.py drafts/paper-v1.md --model grok=x-ai/grok-4
  python3 -I scripts/review.py drafts/oped-outline.md --outline drafts/paper-v2.md --only grok,gpt
      # op-ed outline review: the paper is given as background; only Grok gets search tools
  python3 -I scripts/review.py drafts/oped-v1.md --oped drafts/paper-v2.md --only gpt --style style.md
      # draft op-ed review: same rules
  ... --focus "Is the claim that ... supported?"
      # adds a question every reviewer must answer, checking it with tools if it has them
  python3 -I scripts/review.py drafts/oped-submission.md --verify drafts/oped-judgments.md
      # claim-by-claim check of a linked draft against its sources, plus the author's
      # judgments; every reviewer searches (Grok and GPT through the tools, Sonar natively)
  python3 -I scripts/review.py drafts/oped-submission.md --compare DIR --only grok,gpt
      # compare the draft with published op-eds (DIR/*.body.txt, kept out of the repo); no tools
      # adds a question every reviewer must answer, checking it with tools if it has them

Two kinds of reviewer:
  - grok, gpt: full review, with web_search and read_page tools backed by Tavily, so every
    reviewer searches the same way and each search is logged.
  - sonar: fact-check only. Perplexity Sonar Pro searches on its own; no tools.

Default models are pinned in REVIEWERS and checked against OpenRouter's list at run time;
override with --model. Output: reviews/<date>-<reviewer>.md, raw and unedited; a second
run on the same day gets -2, -3 and so on rather than overwriting.
Needs OPENROUTER_API_KEY and TAVILY_API_KEY in ../.env.
"""
import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OPENROUTER = "https://openrouter.ai/api/v1"
MAX_TOOL_TURNS = 12
PAGE_CHARS = 8000
TODAY = datetime.date.today().isoformat()

CUTOFF_NOTE = f"""Today's date is {TODAY}. The draft describes events through late October
2026, many of them after your training cutoff. An event you have not heard of is NOT an
error. Mark it "can't verify" unless you find evidence against it."""

REVIEW_PROMPT = f"""You are reviewing a draft paper before publication. It is written for
community banks and credit unions (executives, risk and compliance, security and fraud
teams), and also for AI developers and agent-centric investing startups. It is about AI
agents that customers bring to their bank accounts. Target length is 3-4 pages, about
2,000 words. Flag sentences or passages that could be cut without losing an argument
(Type: cut), and say roughly how many words each saves.

{CUTOFF_NOTE}

You have two tools: web_search and read_page. Use them to check any claim you doubt and to
look for important developments the draft misses. Prefer primary sources.

Return numbered findings, most important first. For each finding give:
- **Type:** factual-error | unsupported | missing | unclear | cut | style | other
- **Severity:** high | medium | low
- **Where:** a short exact quote from the draft
- **Finding:** what is wrong or could be better, in one to three sentences
- **Evidence:** source URLs, or "none" (say whether you read the page)

After the findings, add three short sections: "Strongest parts", "Weakest parts", and
"What a skeptical community-bank CEO would push back on". Be direct; don't pad."""

FACTCHECK_PROMPT = f"""You are fact-checking a draft paper before publication.

{CUTOFF_NOTE}

Go through every factual claim in the draft that carries a number, a date, a quotation,
or a named organization's action. For each, search the web and report it as one line in a
table with columns: # | Claim (short quote) | Verdict | Source URL | Note.
Verdict is one of: confirmed | contradicted | partly-right | not-found.
Do not review the writing, structure or argument; facts only. List contradicted and
partly-right items again at the end with a one-sentence explanation each."""

VERIFY_PROMPT = f"""You are checking an op-ed before it is submitted to American Banker's
BankThink. Each factual claim links to its source. Try to find what is wrong, not to agree.

{CUTOFF_NOTE}

Part 1, claims. For every sentence that states a fact, open its linked source (with
read_page if you have it) and report one row in a table: # | Claim (short quote) | Verdict
| Note. Verdict is one of: supported | overstated | not supported | can't verify |
unsourced. "Overstated" means the source supports only a weaker version; say what it does
say. A factual claim with no link that needs one is "unsourced". For any verdict other than
supported, quote the source's own words or say why you could not.

Part 2, judgments. The author marks the lines listed after the op-ed as his own judgment or
inference. For each: is it reasonable, can a reader tell it is judgment rather than fact,
and what is the strongest objection a bank lawyer or a skeptical community-bank CEO would
raise?

Part 3, anything else wrong or misleading, including an omission that would change a
reader's conclusion. Do not review style or structure. Be direct; don't pad."""

COMPARE_PROMPT = """You are an op-ed editor at American Banker's BankThink. Below are several
op-eds BankThink has published, then a new submission. Compare the submission with the
published pieces as an editor deciding whether to run it.

Answer, with short quotes as evidence:
1. Register and style: is the submission comparable in tone, sentence and paragraph length,
   use of first person, how it opens and closes, and how it uses evidence? Where does it
   differ, and does the difference help or hurt?
2. Interest: rank all the pieces, the submission included, by how likely a busy bank
   executive is to read to the end, and say why. What makes the best ones compelling?
3. Gaps: what do the published pieces do that the submission doesn't (a news hook, a
   sharper headline, a clearer single takeaway, a vivid example, a stronger close, a
   stated stake for the reader)? Be specific and suggest the change, without adding facts
   the submission doesn't source.
4. Anything in the submission that an editor would cut or query.
Do not rewrite the piece. Be direct; don't pad."""

TOOLS = [
    {"type": "function", "function": {
        "name": "web_search",
        "description": "Search the web. Returns titles, URLs, dates and snippets.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string"},
            "days": {"type": "integer", "description": "Optional: news from the last N days"}},
            "required": ["query"]}}},
    {"type": "function", "function": {
        "name": "read_page",
        "description": "Read the text of a web page, including many paywalled news pages.",
        "parameters": {"type": "object", "properties": {"url": {"type": "string"}},
                       "required": ["url"]}}},
]

# reviewer -> (kind, default OpenRouter model). Chosen 2026-11-03 from OpenRouter's list:
# newest Grok; GPT-6.1 Sol (the tier below the flagship GPT-6 Astra, at a fifth of its
# price); Sonar Pro Search, Perplexity's agentic search mode. Override with --model.
REVIEWERS = {
    "grok": ("review", "x-ai/grok-4.7"),
    "gpt": ("review", "openai/gpt-6.1-sol"),
    "sonar": ("factcheck", "perplexity/sonar-pro-search"),
}


def env(name):
    v = os.environ.get(name)
    path = os.path.join(ROOT, ".env")
    if not v and os.path.exists(path):
        for line in open(path):
            if line.startswith(name + "="):
                v = line.split("=", 1)[1].strip()
    if not v or "REPLACE-ME" in v:
        sys.exit(f"{name} missing: put it in .env")
    return v


def http(url, body=None, headers=None, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def pick_models(overrides):
    listed = {m["id"]: m for m in http(f"{OPENROUTER}/models")["data"]}
    chosen = {}
    for name, (kind, default) in REVIEWERS.items():
        model = overrides.get(name, default)
        if model not in listed:
            sys.exit(f"{model} is not on OpenRouter; pass --model {name}=<id>")
        if kind == "review" and "tools" not in (listed[model].get("supported_parameters") or []):
            sys.exit(f"{model} does not support tools, which the {name} reviewer needs")
        chosen[name] = model
    return chosen


def log_cost(name, model, usage, log):
    """Append one line per review to reviews/costs.jsonl. Dollars come from OpenRouter's
    per-response cost (exact, includes search fees); Tavily credits are counted from the
    calls made (1 per search, 1 per page read), since Tavily's usage counter lags."""
    searches = sum(l.startswith("web_search") for l in log)
    reads = sum(l.startswith("read_page") for l in log)
    row = {"date": TODAY, "reviewer": name, "model": model, "usd": round(usage["cost"], 4),
           "tavily_searches": searches, "tavily_reads": reads, "tavily_credits": searches + reads,
           "tokens_in": usage["prompt_tokens"], "tokens_out": usage["completion_tokens"]}
    with open(os.path.join(ROOT, "reviews", "costs.jsonl"), "a") as f:
        f.write(json.dumps(row) + "\n")
    return row


def tavily(endpoint, body):
    try:
        return http(f"https://api.tavily.com/{endpoint}", body,
                    {"Authorization": f"Bearer {env('TAVILY_API_KEY')}"}, timeout=60)
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}"}


def run_tool(name, args):
    if name == "web_search":
        body = {"query": args["query"], "max_results": 6}
        if args.get("days"):
            body.update(topic="news", days=int(args["days"]))
        out = tavily("search", body)
        if "error" in out:
            return out["error"]
        return "\n\n".join(f"{r['title']}\n{r['url']} {r.get('published_date', '')}\n"
                           f"{r.get('content', '')}" for r in out.get("results", []))
    if name == "read_page":
        out = tavily("extract", {"urls": [args["url"]]})
        pages = out.get("results", [])
        return pages[0].get("raw_content", "")[:PAGE_CHARS] if pages else "Could not read page."
    return f"Unknown tool {name}"


def chat(model, messages, tools=None):
    body = {"model": model, "messages": messages, "usage": {"include": True}}
    if tools:
        body["tools"] = tools
    for attempt in range(3):
        try:
            return http(f"{OPENROUTER}/chat/completions", body,
                        {"Authorization": f"Bearer {env('OPENROUTER_API_KEY')}",
                         "X-Title": "agent-banking-watch review"})
        except urllib.error.HTTPError as e:
            sys.exit(f"OpenRouter HTTP {e.code} for {model}: {e.read().decode()[:400]}")
        except OSError as e:  # dropped connection or SSL reset; retry the same request
            if attempt == 2:
                raise
            print(f"  network error ({e}); retrying", file=sys.stderr)
            time.sleep(5 * (attempt + 1))


OUTLINE_PROMPT = f"""You are reviewing the OUTLINE of an op-ed before it is drafted. The
author will pitch it to American Banker's BankThink, whose rules are: under 1,000 words
(this one targets about 700); opinion valued over advice, and any advice aimed at the
industry; every piece makes an argument and backs it up; exclusive to American Banker; no
explicit or veiled promotion, and no conclusion that recommends a category of product or
service the author sells; conflicts of interest disclosed. The readers are bank and credit
union executives. The op-ed is drawn from a longer sourced paper, given after the outline
as background; the op-ed may use only facts the paper sources.

{CUTOFF_NOTE}

Judge the outline as an editor would. Return numbered findings, most important first, each
with **Type:** (claim | structure | objection | evidence | promotional | novelty | headline
| other), **Severity:** high | medium | low, **Where:** (a short quote from the outline),
**Finding:** (one to three sentences) and **Suggestion:** (the concrete change).

Answer these in your findings: Is this one argument, or a checklist dressed as one? Is the
claim the strongest one these facts support, and if not, what is? Is the objection the
one a skeptical community-bank CEO would actually raise? Does any step read as
promotional? Is the close strong? Which headline works, or offer a better one.
{{novelty}}

Then add a short section "If I were the editor": accept, ask for changes, or reject, and
why. Be direct; don't pad."""

OPED_PROMPT = OUTLINE_PROMPT.replace(
    "You are reviewing the OUTLINE of an op-ed before it is drafted.",
    "You are reviewing a DRAFT op-ed before it is pitched.").replace(
    "(this one targets about 700)", "(check the length)").replace(
    "given after the outline", "given after the draft").replace(
    "Judge the outline as an editor would", "Judge the draft as an editor would").replace(
    "a short quote from the outline", "a short quote from the draft").replace(
    "| other)", "| style | length | other)").replace(
    "Does any step read as\npromotional? Is the close strong? Which headline works, or offer a better one.",
    "Does anything read as\npromotional? Does the close argue, or just advise? Is every fact one the paper\n"
    "sources? Which sentences are too long or read as machine-written, under the style guide?\n"
    "Does the headline work, or offer a better one.")

NOVELTY_TOOLS = """You have web_search and read_page tools. Use them to check whether American
Banker (BankThink or news), ABA Banking Journal, The Financial Brand, CU Times or similar
outlets have already run an op-ed making this argument; a near-duplicate is a common reason
for rejection. Report what you find with URLs and dates, and suggest a fresher angle or hook
from recent news if there is one."""

FOCUS_NOTE = """The author asks you specifically, and wants it answered as your first finding
(Type: evidence): {focus} If you have tools, check it independently with them rather than
relying only on the paper's sources, and give URLs and dates for what you find."""

STYLE_NOTE = """The author's style guide follows. Flag violations of it as Type: style,
quoting the sentence. Don't rewrite the paper in your own style.

"""


LOST_PROMPT = """You are checking a shortened paper before publication. It is written for
community banks and credit unions (executives, risk and compliance, security and fraud
teams), and also for AI developers. The author cut the paper from about 3,100 words to about
2,500. Below are the BEFORE and AFTER versions. Some detail was deliberately left to the
cited sources or moved to a companion page for developers.

Your one job: find every point in BEFORE that is missing or weakened in AFTER, and judge
whether it should come back. A point is important if, without it, a reader would make a
different decision or miss a recommendation, or if a sentence that remains becomes
misleading, wrong or overstated. Interesting but non-essential detail is not important.

For each point, give:
- **Point:** what was lost or weakened, quoting BEFORE.
- **Verdict:** RESTORE or LEAVE OUT.
- **Why:** one or two sentences.
- **Minimal wording:** for RESTORE, the fewest words that would carry the point in AFTER,
  and where they go.

List RESTORE items first. Also flag any new error the cuts introduced. Be strict: the
author will restore only points you call RESTORE."""


def review(model, kind, draft, style=None, background=None, tools=True, doc="outline",
           focus=None):
    if doc == "lost":
        prompt = LOST_PROMPT
        user = f"BEFORE:\n\n{background}\n\n---\n\nAFTER:\n\n{draft}"
    elif doc == "compare":
        prompt = COMPARE_PROMPT
        user = f"Published BankThink op-eds:\n\n{background}\n\n---\n\nThe submission:\n\n{draft}"
    elif doc == "verify":
        prompt = VERIFY_PROMPT
        user = f"The op-ed:\n\n{draft}\n\n---\n\nLines the author marks as judgment:\n\n{background}"
    elif background is not None:
        base = OPED_PROMPT if doc == "oped" else OUTLINE_PROMPT
        prompt = base.replace("{novelty}", NOVELTY_TOOLS if tools else
                              "You have no tools; judge from the text.")
        user = f"The {'draft' if doc == 'oped' else 'outline'}:\n\n{draft}\n\n---\n\nBackground, the paper:\n\n{background}"
    else:
        prompt = REVIEW_PROMPT if kind == "review" else FACTCHECK_PROMPT
        user = f"The draft:\n\n{draft}"
    if focus and kind == "review" and doc not in ("verify", "lost"):
        prompt += "\n\n" + FOCUS_NOTE.format(focus=focus)
    if style and kind == "review" and doc not in ("verify", "compare", "lost"):
        prompt += "\n\n" + STYLE_NOTE + style
    messages = [{"role": "system", "content": prompt},
                {"role": "user", "content": user}]
    tools = tools and kind == "review"
    log, usage, citations = [], {"prompt_tokens": 0, "completion_tokens": 0, "cost": 0.0}, []
    for _ in range(MAX_TOOL_TURNS + 1):
        resp = chat(model, messages, TOOLS if tools else None)
        for k in usage:
            usage[k] += (resp.get("usage") or {}).get(k) or 0
        msg = resp["choices"][0]["message"]
        citations += resp.get("citations") or []
        citations += [a["url_citation"]["url"] for a in msg.get("annotations") or []
                      if a.get("type") == "url_citation"]
        calls = msg.get("tool_calls") or []
        if not calls:
            return msg.get("content") or "", log, usage, citations
        messages.append({"role": "assistant", "content": msg.get("content") or "",
                         "tool_calls": calls})
        for c in calls:
            args = json.loads(c["function"]["arguments"] or "{}")
            log.append(f"{c['function']['name']}: {json.dumps(args)}")
            print(f"  {log[-1]}", file=sys.stderr)
            messages.append({"role": "tool", "tool_call_id": c["id"],
                             "content": run_tool(c["function"]["name"], args)})
    messages.append({"role": "user", "content": "Tool budget used up. Give your findings now."})
    resp = chat(model, messages)
    for k in usage:
        usage[k] += (resp.get("usage") or {}).get(k) or 0
    return resp["choices"][0]["message"].get("content") or "", log, usage, citations


def main():
    p = argparse.ArgumentParser()
    p.add_argument("draft")
    p.add_argument("--only", help="comma-separated reviewers: " + ",".join(REVIEWERS))
    p.add_argument("--model", action="append", default=[], help="reviewer=openrouter/model-id")
    p.add_argument("--style", help="style guide to give the reviewers, e.g. style.md")
    p.add_argument("--outline", metavar="PAPER", help="review the draft as an op-ed outline, "
                   "with this paper as background; only grok gets search tools")
    p.add_argument("--oped", metavar="PAPER", help="review the draft as an op-ed, with this "
                   "paper as background; only grok gets search tools")
    p.add_argument("--focus", help="a question every reviewer must answer first")
    p.add_argument("--compare", metavar="DIR", help="compare the draft with published op-eds "
                   "in DIR/*.body.txt (kept out of the repo); no tools")
    p.add_argument("--verify", metavar="JUDGMENTS", help="check a linked draft claim by claim "
                   "against its sources; JUDGMENTS lists the lines the author marks as judgment")
    p.add_argument("--lost", metavar="OLD", help="compare a shortened draft with OLD and list "
                   "points lost; no tools")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    draft = open(a.draft).read()
    style = open(a.style).read() if a.style else None
    bg = a.outline or a.oped or a.verify or a.compare or a.lost
    if a.compare:
        import glob
        background = "\n\n=====\n\n".join(open(f).read() for f in sorted(glob.glob(os.path.join(a.compare, "*.body.txt"))))
    else:
        background = open(bg).read() if bg else None
    doc = "lost" if a.lost else "compare" if a.compare else "verify" if a.verify else "oped" if a.oped else "outline"
    suffix = ("-lost" if a.lost else "-outline" if a.outline else "-oped" if a.oped else "-verify" if a.verify
              else "-compare" if a.compare else "")
    names = a.only.split(",") if a.only else list(REVIEWERS)
    models = pick_models(dict(m.split("=", 1) for m in a.model))
    print(f"Draft: {a.draft} ({len(draft.split())} words)")
    for n in names:
        print(f"  {n}: {models[n]} ({REVIEWERS[n][0]})")
    if a.dry_run:
        return

    os.makedirs(os.path.join(ROOT, "reviews"), exist_ok=True)
    for n in names:
        kind = REVIEWERS[n][0]
        print(f"Running {n} ({models[n]})...", file=sys.stderr)
        text, log, usage, cites = review(models[n], kind, draft, style, background,
                                         tools=(not bg or n == "grok" or bool(a.verify)) and not a.compare and not a.lost, doc=doc, focus=a.focus)
        cost = log_cost(n + suffix, models[n], usage, log)
        path, i = os.path.join(ROOT, "reviews", f"{TODAY}-{n}{suffix}.md"), 2
        while os.path.exists(path):
            path, i = os.path.join(ROOT, "reviews", f"{TODAY}-{n}{suffix}-{i}.md"), i + 1
        with open(path, "w") as f:
            f.write(f"# {n} {'lost-points check' if a.lost else 'outline review' if a.outline else 'op-ed review' if a.oped else 'claim check' if a.verify else 'comparison' if a.compare else kind}: {models[n]}\n\n")
            f.write(f"Draft: `{a.draft}`" + (f" · style: `{a.style}`" if style and kind == "review" else "")
                    + f" · {TODAY} · tokens in {usage['prompt_tokens']}, "
                    f"out {usage['completion_tokens']} · cost "
                    f"${cost['usd']:.2f}, "
                    f"{cost['tavily_credits']} Tavily credits\n\n")
            f.write("## Searches\n\n" + ("\n".join(f"- {l}" for l in log) or "- none") + "\n\n")
            f.write("## Review\n\n" + text.strip() + "\n")
            if cites:
                f.write("\n## Citations\n\n" + "\n".join(f"- {u}" for u in dict.fromkeys(cites)) + "\n")
        print(f"  wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
