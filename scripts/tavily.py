#!/usr/bin/env python3
"""Tavily search and extract for research sweeps. Reads TAVILY_API_KEY from ../.env.

  python3 -I scripts/tavily.py search "query" [--days N] [--max N] [--depth basic|advanced]
  python3 -I scripts/tavily.py extract URL [URL ...] [--chars N]

Search costs 1 credit (basic) or 2 (advanced); extract costs 1 credit per 5 URLs.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ENV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")


def key():
    k = os.environ.get("TAVILY_API_KEY")
    if not k and os.path.exists(ENV):
        for line in open(ENV):
            if line.startswith("TAVILY_API_KEY="):
                k = line.split("=", 1)[1].strip()
    if not k or "REPLACE-ME" in k:
        sys.exit("TAVILY_API_KEY missing: put it in .env")
    return k


def post(endpoint, body):
    req = urllib.request.Request(
        f"https://api.tavily.com/{endpoint}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key()}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:300]}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--days", type=int, help="news from the last N days")
    s.add_argument("--max", type=int, default=8)
    s.add_argument("--depth", default="basic", choices=["basic", "advanced"])
    e = sub.add_parser("extract")
    e.add_argument("urls", nargs="+")
    e.add_argument("--chars", type=int, default=6000, help="max characters printed per page")
    a = p.parse_args()

    if a.cmd == "search":
        body = {"query": a.query, "max_results": a.max, "search_depth": a.depth}
        if a.days:
            body.update(topic="news", days=a.days)
        for r in post("search", body).get("results", []):
            date = r.get("published_date", "")
            print(f"## {r['title']}\n{r['url']}  {date}\n{r.get('content', '')}\n")
    else:
        out = post("extract", {"urls": a.urls})
        for r in out.get("results", []):
            print(f"## {r['url']}\n{r.get('raw_content', '')[:a.chars]}\n")
        for f in out.get("failed_results", []):
            print(f"## FAILED {f.get('url')}: {f.get('error')}\n")


if __name__ == "__main__":
    main()
