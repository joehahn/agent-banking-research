# agent-banking-research

**This repo shows how I use AI to read the internet on a fast-moving topic, work out what
the evidence actually supports, and write it up as a short, sourced paper.** Claude Code
runs the research agents, two search tools find and read the sources, models from other AI
companies review and fact-check the drafts, and I steer, edit and decide. The topic here is
the AI agents that customers bring to their bank and credit-union accounts, and the paper
says what community banks and credit unions should do about them. The method isn't
specific to banking.

**Author:** Joseph M. Hahn, Ph.D., independent AI and machine learning consultant  
[jmh-datasciences.com](https://jmh-datasciences.com) · [LinkedIn](https://www.linkedin.com/in/hahnjoe/)  
**License:** [CC BY 4.0](LICENSE), writing and code  
**Built with Claude Code.**

> **Not legal or security advice.** The paper is general information for readers at
> banks, credit unions and fintechs. The research notes in this repo mix verified facts
> with secondhand claims, and each item is labeled as one or the other.

## Read the paper

- **[Block, Allow, or Build a Door](paper.md):** what community banks and credit unions
  should do about their customers' AI agents. About 2,900 words, 48 sources, dated
  December 2026. An abbreviated version ran as an op-ed in
  [CUToday](https://www.cutoday.info/site/THE-tude/A-Password-Ban-Won-t-Settle-Who-Pays-For-A-Customer-s-AI-Agent)
  on December 14, 2026.
- **[For AI developers, agent builders and investing startups](developers.md):** the
  companion page for the people building those agents.
- **[Evidence ledger](https://joehahn.github.io/agent-banking-research/ledger/):** the paper
  one paragraph at a time, with why each is there and the passage in each source that
  supports it.

The paper is a snapshot. Agents, bank terms and the rules are all moving, so check its
"as of" date and the sources' own dates before relying on any of it.

---

## The challenge of researching a moving topic

The subject broke open in October 2026, when the largest US banks said publicly that they
are blocking customers' AI agents. Most of what matters happened in the weeks before and
after: earnings calls, survey releases, a bill in Congress, trade-press reporting, vendor
blog posts. Much of it postdates every AI model's training data, much of it sits behind
paywalls, and much of it is secondhand. So the research has to come from live search, the
claims have to be traced back to an original, and the gaps in what any one model or
search tool knows have to be covered by another.

## How it works, at a glance

The project runs in six stages. Blue stages are mostly AI; I approve the outline, edit
every draft and decide every fix.

```mermaid
flowchart LR
  A["<b>Read</b><br>• 4 research agents<br>• 2 search tools<br>• label verified/claim"]:::ai
  B["<b>Think</b><br>• thesis and outline<br>• I approve"]:::ai
  C["<b>Write</b><br>• Claude drafts<br>• in my voice<br>• I edit, Claude<br>fixes knock-ons"]:::ai
  D["<b>Check</b><br>• Grok, GPT critique<br>• Sonar fact-checks<br>• Claude verifies sources<br>• GPT breaks ties"]:::ai
  L["<b>Ledger</b><br>• paragraph dashboard<br>• I note and decide"]:::you
  F["<b>Fit</b><br>• op-ed from the paper<br>• claim check<br>• compare with the<br>publisher's own pieces"]:::ai
  E["<b>Publish</b><br>• op-ed<br>• paper and ledger<br>• LinkedIn"]:::you
  A --> B --> C --> D --> F --> E
  D -. revise .-> C
  F -. revise .-> C
  D <-.-> L
  classDef ai fill:#dfe8fb,stroke:#3b5ba9,color:#111
  classDef you fill:#fff3d6,stroke:#b8860b,color:#111
```

### 1. Reading the internet

Claude Code splits the topic into four areas (fraud and security, identity and payment
rails, law and liability, and the market) and runs one research agent on each in
parallel. Each agent searches, reads what it finds, and writes its findings to
`research/` with a source URL on every item.

Two search tools do the reading. Anthropic's web search and Tavily often return different
results for the same query, and the two complement each other. Tavily can also read many
pages that Anthropic's fetch can't, paywalled news included. `scripts/tavily.py` is a
small command-line wrapper around it.

Then a verification pass goes back over the findings and tries to read each original. An
item is labeled **verified** only when the primary source was read; anything else, such
as a vendor statistic, a reporter's summary or a repost, stays a **claim**. That label
travels with the item into the paper.

### 2. Thinking

From the labeled findings, Claude proposes a thesis and an outline: what is happening,
why it is hard, and what each kind of reader should do. Here the useful thinking is
mostly judgment calls. What does the evidence actually support? Where is a number a
guess rather than a measurement? Which recommendations rest on a source, and which are
the author's own call? I approve the outline before any prose is written, and the paper
says plainly where its advice is judgment rather than established guidance.

### 3. Writing and checking

Claude Code drafts the paper against `style.md`, which holds the writing rules and my
own voice, drawn from my pre-AI papers and READMEs, so that the draft sounds like me
rather than like a model. I then edit it line by line.

My line edits kept catching the same few things: a pronoun with no clear referent, a
thing called by two names, a paragraph that never says why it's there, a fact that never
says what it means for the reader, a sentence carrying three ideas, a formal word where a
plain one would do, and a missing step in the explanation. Those became seven checks in
`style.md` that Claude runs on every draft before I read it. And because one edit often
breaks another sentence (cut a sentence and a later "those answers" points at nothing),
Claude re-reads the whole piece after every edit and fixes the knock-on effects in the same
pass, listing each one with its reason so I can veto it.

Next, models from other companies review it, since a model checking its own work is
likely to share its blind spots. `scripts/review.py` sends the draft through OpenRouter:
- **Grok** (xAI) and **GPT** (OpenAI) review the whole paper: what's wrong, what's
  missing, what to cut, and what a skeptical community-bank CEO would push back on. They
  search through the same Tavily tools, up to 12 rounds of searching each, so every search
  they make is logged.
- **Sonar Pro** (Perplexity) checks facts only, using its own search, and returns a
  table that marks each claim confirmed, contradicted, partly right or not found.

All three are told that events after their training cutoff are "can't verify", not
errors. Their raw reviews are kept in `reviews/`, unedited. Claude puts their findings in
one table with its own verdict on each, and I decide what gets fixed.

Claude wrote the draft, so its verdicts on critiques of that draft could be self-serving.
Where it agrees with a reviewer, the risk is small. Where it rejects a finding or accepts
it only in part, `scripts/tiebreak.py` sends just those disputes to GPT, with the draft
sentence, the finding, Claude's verdict and the source passage, and GPT rules on each:
reviewer right, Claude right, split, or more evidence needed. The rulings sit beside
Claude's on the ledger. There is no judge over everything, because most of the decisions
are editorial and belong to me. Then the draft is revised and cut, and the reviewers see
it again.

### 4. Reviewing in the draft ledger

To see the state of the whole paper at a glance, Claude builds a dashboard that shows the
draft one paragraph at a time. Each paragraph carries why Claude wrote it, every source it
cites with the passage that supports it (one click opens the source at that passage), what
the reviewers said with Claude's verdict, and the open issues. I mark each issue's fix Use
or Skip, where alternative fixes for the same problem are grouped so choosing one skips
the others, or take Claude's recommended set in one click. Below each is a box for my
editorial note and a keep, trim or cut choice. Claude pre-marks each card with its own
call, a target length and a one-line reason, so the top bar can show what the paper would
come to, and one click accepts every call I haven't overridden. To build it, Claude read every cited page
again and checked each quotation word for word. That pass caught problems the reviewers
missed, such as a source that didn't mention one of the companies it was cited for.

The dashboard is a Claude artifact: a web page that Claude Code publishes to claude.ai,
private to me by default. It has its own small database that both the page and Claude
Code can read and write, so the notes I type on the page reach Claude, and Claude's
replies and revisions appear back on the page. An "Apply changes" button sends a request
from the page to the Claude Code session watching it, which reads the notes, revises the
draft and answers each one on its card; if no session is open, the button says so. A
side navigator jumps to the top, any section, the costs, a clean "Read the paper" view
with no cards or buttons, or an "About this project" view
that says at a glance what the paper is about, what prompted it, why it's written and what
it finds, with the full project record (research, pieces, reviews, decisions) folded below. The working ledger is private
to me; a [read-only copy for the final paper](https://joehahn.github.io/agent-banking-research/ledger/)
shows each paragraph with why it's there and the source passages behind it, without my
notes or the reviewers' findings on earlier drafts (those are in `reviews/`).

Sources are numbered in order of first citation, so adding one mid-paper shifts every later
number. When that happens, a script renumbers the paper, remaps the numbers on every ledger
card and in the op-ed's checking notes, carries each card's source passages along, and
rebuilds only the cards that changed. Every write to the ledger's database is pinned to
the version Claude last read, so a note I'm typing is never overwritten.

### 5. Fitting it to a publisher

The paper is about 2,500 words; an op-ed is under 1,000 and makes one argument. So the
op-ed is a separate piece built from the paper's sources, not a summary of it, and every
fact in it carries the paper's source number while it's being drafted.
- **Outline first.** Grok and GPT reviewed the op-ed's outline against the publisher's
  rules (American Banker's BankThink: opinion over advice, no promotion, exclusive, under
  1,000 words) before any prose was written.
- **Claim checks.** `review.py --verify` sends the op-ed, with each claim linked to its
  source, to all three reviewers, who open every link and mark each claim supported,
  overstated, not supported or unsourced. The lines that are my own judgment are listed in
  a separate file, and the reviewers judge those as judgment: is it reasonable, can a reader
  tell it's opinion, and what would a bank lawyer object to. Claude then checks each finding
  against the source text before anything changes.
- **Comparison with the publisher's own pieces.** `review.py --compare` gives Grok and GPT
  five op-eds BankThink actually ran, plus ours, and asks how ours compares in register,
  interest and structure. The published texts stay in a scratch folder, out of the repo.
- **Checking a cut.** `review.py --lost OLD` gives Grok and GPT the before and after
  drafts and asks only what important point the shorter one lost, with the fewest words
  that would restore it. A point both say to restore goes back in; a split comes to me.

## What it's shown so far

- **Outside review catches real errors.** Grok's first review found a citation pointing
  at the wrong court document, a survey figure paraphrased too broadly, and a bill that
  Claude had wrongly dismissed as a different bill after reading only its long title.
  Checking the bill's full text confirmed Grok was right.
- **Live search is essential.** Most of the paper's sources are from the last few months,
  after the reviewing models' training cutoffs, which is why every reviewer is told that
  an event it hasn't heard of is "can't verify", not an error.
- **Labels matter more than volume.** The useful output of a research agent isn't how
  much it found but which items it actually read in the original. Several "facts" in the
  first sweep turned out to be secondhand and were reworded or dropped.
- **Each reviewer finds different things.** All three flagged the same weak court
  citation, but GPT alone caught a legal point the others missed (the bill relies on FTC
  enforcement, which ordinarily doesn't reach banks), and Sonar mostly couldn't open the
  pages it needed. Re-reading every source for the ledger caught problems none of them
  did.
- **The writer shouldn't be the only judge.** On the 13 findings Claude had pushed back
  on, GPT's tie-break sided with the reviewer 4 times, with Claude 3 times, and split
  the rest, with one left for more evidence (which a further search then settled). On
  draft v2 it was 31 disputed findings: reviewer 14, Claude 10, split 5, and 2 that Claude
  then checked against the sources.
- **Claim checks catch the writer's own errors.** The first claim check of the op-ed
  found that the draft had the consumer liability tiers backwards ($50 applies to a loss reported
  on time, $500 to a late one), and turned up a newer source, the Consumer Bankers
  Association's August 2026 letter, that changed the op-ed's argument. A later check found
  a bank arguing the opposite. Each check found less than the one before, which is the
  signal to stop.
- **Comparing with real published pieces shows what reviews against a style guide
  don't.** Our op-ed's sentences were the right length, but its paragraphs averaged 100
  words against about 41 in the pieces BankThink ran, and it opened with a definition
  where they open with news. Both reviewers ranked it fourth of six for whether a busy
  executive reads to the end. The rewrite led with the news and split the long paragraphs.
- **It costs little.** Two rounds of three outside reviews plus their tie-breaks cost
  $2.13; with the op-ed's outline review, draft reviews, three claim checks and the
  comparison, $4.57; with a search for outlets, $4.61 so far. The Tavily searches fit within its free monthly plan. Each
  review logs its exact cost to `reviews/costs.jsonl`, and the ledger keeps a running
  total. The expensive part is my reading time.

## About this copy

This is the public copy of a private working repo. It has the finished paper, the
developer page, the research notes, the paper's outside reviews and the scripts. The
drafts, my editing notes and the op-ed's submission history stay private. Reviews in
`reviews/` were run on earlier drafts, so the text they quote may differ from the paper.

## Files and scripts

- `paper.md`, `developers.md`: the paper and its companion page for developers.
- `research/`: findings from each research sweep, by topic, labeled verified or claim,
  plus a verification log.
- `reviews/`: raw outside reviews of the paper, one file per reviewer per date, the
  tie-break rulings, and `costs.jsonl`, the cost of each review.
- `style.md`: the writing rules and edit checks every draft is held to, and that the
  reviewers are given.
- `scripts/tavily.py`: a command-line wrapper for Tavily search and page reading.
- `scripts/review.py`: sends a draft to Grok, GPT and Sonar Pro through OpenRouter.
- `scripts/tiebreak.py`: sends the findings Claude disputed to GPT for a ruling.
- `ledger/`: the read-only evidence ledger (`index.html`, served by GitHub Pages) and the
  scripts in `ledger/build/` that build its records from a draft.

The scripts use only the Python standard library. They need API keys for
[Tavily](https://tavily.com) and [OpenRouter](https://openrouter.ai) in a `.env` file at
the repo root (`TAVILY_API_KEY=...`, `OPENROUTER_API_KEY=...`), which is git-ignored.

```
python3 -I scripts/tavily.py search "AI agents bank accounts" --days 7
python3 -I scripts/tavily.py extract https://example.com/article
python3 -I scripts/review.py paper.md --dry-run            # models and size only
python3 -I scripts/review.py paper.md --style style.md     # all three reviewers, with the style guide
python3 -I scripts/review.py paper.md --lost OLD.md --only grok,gpt  # what a cut lost
```

## Rules

- **Every factual claim carries a source,** the original where it can be found, not a
  repost.
- **Verified and claimed stay separate.** A vendor statistic, an analyst forecast or a
  secondhand report is a claim, and the paper says so.
- **Date the event, not the article.** The paper carries an "as of" date.
- **Judgment is labeled as judgment.** "I found" marks my own search, "In my judgment"
  marks a recommendation, and a rule is quoted with its conditions, not just its outcome.

## About the author

I am Joseph M. Hahn, Ph.D., an independent AI and machine learning consultant. Through
**JMH DataSciences** I build production AI and machine learning systems for clients who
need a real decision automated, not a demo. I have 12+ years building production AI and
machine learning, eight of them at Oracle, the last three in its AI Center of Excellence.
On the side I am also a research astrophysicist at the Space Science Institute. My Ph.D.
is in physics from the University of Notre Dame, and writing 30+ peer-reviewed papers on
astronomy and planetary dynamics is where I learned to keep track of what the evidence
actually shows. I have no vendor relationships, reseller agreements or referral fees.

This repo shows a pattern I use for any question where the answers are scattered across
the web and changing every week: AI agents do the reading, every claim stays tied to its
source and labeled by how well it is known, models from other companies check the work,
and a person makes the calls. If your team needs that kind of research done, or wants an
AI system that does it routinely, the work I do and what it costs are at
[jmh-datasciences.com](https://jmh-datasciences.com).

**Related work:**

- [**epi_int_3d**](https://github.com/joehahn/epi_int_3d). The same approach applied to
  astrophysics research: Claude Code reviews the literature, derives and checks the
  equations, extends a published N-body code and drafts the journal paper, while I check
  every equation and finding by hand and every citation is checked against the
  literature database.
- [**prospect-scanner**](https://github.com/joehahn/prospect-scanner). The same idea
  applied to finding consulting clients: AI reads public sources for a dated reason to
  write, vets each firm, drafts a note in my voice, and checks every claim against its
  source before I see it.
- [**geo-herd-rider**](https://github.com/joehahn/geo-herd-rider). An AI agent reads a
  feed of business news and makes a routine judgment call, while deterministic code
  handles everything that must be auditable.
- [**diplomacy-A2A**](https://github.com/joehahn/diplomacy-A2A). Seven Claude agents
  negotiate, ally and betray each other playing *Diplomacy*.

## License

Everything here, writing and code, is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and
adapt it, including commercially, as long as you credit Joseph M. Hahn, JMH DataSciences,
and link back to this repo.
