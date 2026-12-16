#!/usr/bin/env python3
"""Tie-break the findings where Claude disagreed with, or only partly accepted, an outside
reviewer. Claude wrote the draft and judged the reviews, so these are the verdicts most
open to self-bias. A non-Anthropic model rules on each one from the evidence given.

  python3 -I scripts/tiebreak.py ledger.json            # all disputed findings
  python3 -I scripts/tiebreak.py ledger.json --dry-run  # list them, no call

`ledger.json` is the ledger export (paragraphs with refs and reviews). Output:
reviews/<date>-tiebreak.md (readable) and reviews/<date>-tiebreak.json (for the ledger),
plus a cost line in reviews/costs.jsonl. No tools: the judge sees the draft paragraph, the
finding, Claude's verdict and the source passages, and may answer "need more evidence".
"""
import argparse
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("review", os.path.join(HERE, "review.py"))
rv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rv)

MODEL = "openai/gpt-6.1-sol"

PROMPT = f"""You are breaking ties in the review of a draft paper for community banks and
credit unions about customers' AI agents. Claude (Anthropic) wrote the draft and then judged
three outside reviewers' findings. Below are only the findings Claude rejected or accepted in
part, because a writer judging critiques of its own draft may be biased toward its draft.

{rv.CUTOFF_NOTE}

For each item decide, from the evidence given, who is right:
- "reviewer": the finding should be accepted in full;
- "claude": Claude's verdict is right;
- "split": both have a point; say exactly what to change;
- "need more evidence": the evidence given can't settle it; say what would.
Be independent: some findings came from you (GPT) in an earlier review; judge them on the
evidence like any other. Editorial cut suggestions are judgment calls; rule on whether the
cut serves a 2,000-word paper for community-bank executives.

Return only a JSON array, one object per item, in order:
{{"id": "<item id>", "ruling": "reviewer|claude|split|need more evidence",
  "reason": "<one or two sentences>", "fix": "<the change to make, or empty>"}}"""


def disputed(ledger):
    items = []
    for p in ledger["paragraphs"]:
        for i, r in enumerate(p["reviews"]):
            if r["verdict"] in ("partly", "disagree"):
                items.append({
                    "id": f"{p['id']}-{i}", "paragraph": p["id"], "review_index": i,
                    "draft_text": p["md"], "reviewer": r["reviewer"], "finding": r["finding"],
                    "claude_verdict": r["verdict"], "claude_comment": r["comment"],
                    "sources": [{"n": x["n"], "title": x["title"], "support": x["support"],
                                 "note": x["note"], "passage": x["passage"]} for x in p["refs"]],
                })
    return items


def main():
    a = argparse.ArgumentParser()
    a.add_argument("ledger")
    a.add_argument("--dry-run", action="store_true")
    args = a.parse_args()
    items = disputed(json.load(open(args.ledger)))
    print(f"{len(items)} disputed findings; judge {MODEL}")
    for it in items:
        print(f"  {it['id']} {it['reviewer'][:8]} ({it['claude_verdict']}): {it['finding'][:80]}")
    if args.dry_run:
        return
    rv.pick_models({"gpt": MODEL})
    payload = [{k: v for k, v in it.items() if k not in ("paragraph", "review_index")} for it in items]
    messages = [{"role": "system", "content": PROMPT},
                {"role": "user", "content": json.dumps(payload, indent=1)}]
    resp = rv.chat(MODEL, messages)
    text = resp["choices"][0]["message"].get("content") or ""
    usage = resp.get("usage") or {}
    start, end = text.find("["), text.rfind("]")
    rulings = json.loads(text[start:end + 1]) if start >= 0 else []
    by = {r["id"]: r for r in rulings}
    out = [{**{k: it[k] for k in ("id", "paragraph", "review_index", "reviewer", "finding",
                                  "claude_verdict", "claude_comment")}, **by.get(it["id"], {})}
           for it in items]
    base = os.path.join(rv.ROOT, "reviews", f"{rv.TODAY}-tiebreak")
    json.dump(out, open(base + ".json", "w"), indent=1)
    with open(base + ".md", "w") as f:
        f.write(f"# Tie-break: {MODEL}\n\n{rv.TODAY} · {len(items)} disputed findings · "
                f"tokens in {usage.get('prompt_tokens')}, out {usage.get('completion_tokens')} · "
                f"cost ${usage.get('cost') or 0:.2f}\n\n")
        for o in out:
            f.write(f"## {o['id']}: {o.get('ruling', 'no ruling')}\n\n"
                    f"- **Finding ({o['reviewer']}):** {o['finding']}\n"
                    f"- **Claude ({o['claude_verdict']}):** {o['claude_comment']}\n"
                    f"- **Reason:** {o.get('reason', '')}\n- **Fix:** {o.get('fix', '')}\n\n")
    with open(os.path.join(rv.ROOT, "reviews", "costs.jsonl"), "a") as f:
        f.write(json.dumps({"date": rv.TODAY, "reviewer": "tiebreak", "model": MODEL,
                            "usd": round(usage.get("cost") or 0, 4), "tavily_credits": 0,
                            "tokens_in": usage.get("prompt_tokens"),
                            "tokens_out": usage.get("completion_tokens")}) + "\n")
    print(f"wrote {base}.md and .json; cost ${usage.get('cost') or 0:.4f}")


if __name__ == "__main__":
    main()
