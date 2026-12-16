# Style guide: agent-banking paper and derived pieces

One guide for every piece: the paper, its companion page for developers, the op-ed,
LinkedIn posts, the cover email and the site page. The shared rules, edit checks, voice and
AI-tell sections apply to all of them; the sections after those say only what differs by
piece. Give this file to outside reviewers so they flag violations instead of rewriting in
their own style.

## Shared rules

- **Readers:** community-bank and credit-union executives first. "You" means the
  institution; say "your institution" or "your online-banking agreement" when it could be
  read otherwise.
- **Explain every term of art on first use**, inline and in plain words: "multi-factor
  authentication (MFA)", "a *token*, a key that allows only certain actions". Spell out
  every acronym, regulators included. Expand once; after that, the short form.
- **Dates carry a year** ("November 24, 2026"). Avoid phrasing that goes stale, such as
  "this week"; see the op-ed section for its one exception.
- **Every factual claim has a source** (numbered in the paper, linked in the op-ed). Say
  who said it: "an article on ICBA's website", not "ICBA says". A forecast is called a
  forecast; a guess is called a guess.
- **Don't overstate.** Prefer the exact claim ("block the ones they can detect") to the
  sweeping one ("refuse agents"). If something is unmeasured, say so. Quote a rule's
  conditions, not just its outcome.
- **No em dashes** in narrative text. Use a period, colon, semicolon or comma.
- **Never claim security as Joe's specialty.** He writes as an AI and machine-learning
  practitioner. No vendor relationships, no named clients.
- **Author facts** come from jmh.datasciences/POSITIONING.md only.

## Joe's edit checks

Distilled from Joe's line edits on the op-ed, 2026-11-05 and 06. Run these on every draft
before Joe reads it, and after every edit re-read the whole piece for knock-on effects.

1. **Every pronoun and pointer has an obvious referent.** "It", "there", "those answers",
   "these options", "that clause", "you": the reader should never have to look back to
   work out what they mean. If in doubt, name the thing.
2. **Name things plainly the first time, then keep the name.** Say what an organization is
   ("Q2, which provides online banking to many community banks"), spell out titles, and
   don't switch between "clause", "restriction" and "ban" for one thing.
3. **Every paragraph says why it's there,** in its first or last sentence. A paragraph of
   facts without its point leaves the reader asking "so what?".
4. **Every fact says what it means for the reader.** After "the institution must prove
   it", say why that's hard; after "covers consumer accounts only", say what happens to
   business accounts.
5. **One idea per sentence.** Split sentences that chain clauses with "which", "and" or
   "so", or that wrap a hedge around a claim around a source.
6. **Plain words over formal or stock ones.** "Can be read", not "can be interpreted";
   "reach", not "interact"; no signposts like "Start with X" or "Then comes Y".
7. **Don't skip the step that explains.** If a sentence relies on something the reader
   may not know (that community banks rent their online banking from vendors, say), state
   it.

## Joe's voice

Drawn from Joe's own pre-AI writing (samples below). Keep the reasoning and the plain
candor; shorten the sentences for executives.

- **Start with a plain definition, then the mechanism.** "A debris disk is a dusty
  circumstellar disk that is often found in orbit about a young star." Then walk the
  reader through cause and effect, one step at a time.
- **Build the case in visible steps.** Evidence, then inference, with the logic words
  showing: "This thinking is motivated by...", "Evidently...", "And because..., it is
  conceivable that..."
- **Raise the objection yourself.** "But keep in mind that if..., then it is possible
  that..." The paper's version: state the big banks' approach, then what it costs.
- **Pose the question outright** and say why its answer matters: "An interesting question
  is whether... The answer to that question will then provide some guidance as to
  whether..."
- **Hedge in calibrated steps:** suspected, plausible, conceivable, likely, unlikely.
  Rule things out by their consequences: "it is unlikely that..., since that would require
  ... a rate that is implausible."
- **Attach the caveat to the result:** "Note though that...", "Alternatively...", "if it
  is assumed that..."
- **Cross-check against independent evidence:** "Note that this mass is comparable to
  that previously inferred from..."
- **Be concrete:** real numbers and a small worked case (1,000 wells, a 6x6 grid; here,
  the $100,000 sequence).
- **Be kind to the reader:** say what each part is for, and tell skimmers what they can
  skip.
- **Modest, first person where it fits, dry humor allowed:** "Outlace's original code is
  somewhat a mess, while the version provided below is (I think) significantly less a
  mess." Credit others generously. No sales language ("addresses this challenge
  directly", "the right solution").
- **Adjust for this audience:** Joe's natural sentences run long, chained with "which",
  "then" and "and". For executives, break them up: one step per sentence, about 20 words
  on average, few sentences over 30. Avoid formal journal habits: passive voice and "the
  following develops".

## Avoid AI tells

Readers, especially on LinkedIn, now discount prose that sounds machine-written, and this
work goes out under Joe's name. Avoid the patterns readers recognize:

- **The "not X, it's Y" reveal:** "The problem is not AI as such. It is..." Say what it is.
- **Dramatic framing words:** "the deeper problem", "the real issue", "here's the thing",
  "that tension is what...", "precisely because".
- **Short punchy verdicts used as transitions:** "Blocking is a stopgap." "Demand is real
  but cautious." Fold the point into a sentence that carries information.
- **Stock vocabulary:** delve, landscape, navigate, robust, leverage, seamless, crucial,
  pivotal, unlock, game-changer, rapidly evolving, in today's world, ultimately.
- **Reflexive threes:** lists of three adjectives or three parallel clauses where two
  would do, or where the third is filler.
- **Too much tidy structure:** every paragraph a bold label plus bullets, every bullet the
  same shape. Use prose where the argument runs in a line, bullets only for real lists.
- **Summary echoes:** closing a section by restating it ("In short...", "The risk runs
  both ways").
- **Empty hedges and empty intensifiers:** "it's important to note", "very", "truly".
  Joe's hedges are calibrated and say how sure he is; keep those.

This is a check on drafts, not a ban list to game. A sentence that would read naturally in
one of Joe's own READMEs or papers is fine.

## The paper

- Numbered citations with a source list at the end, numbered in order of first citation.
- Headings, bold lead-ins and lists are fine where the content is a real list (the action
  checklists); the argument itself stays in prose.
- It can explain more than the op-ed: about 2,000 to 2,500 words.

## The op-ed

- **One argument,** with the main point stated early and set apart, and every paragraph
  serving it. Facts the argument doesn't need stay in the paper.
- **BankThink's format:** plain text, under 1,000 words (aim for about 800), no lists,
  footnotes or headings, sources as links on the phrase they support.
- **First person only where it marks Joe's own search or judgment** ("I found almost
  no...", "In my judgment"), so readers can tell judgment from sourced fact. The lines
  that are judgment are listed in `drafts/oped-judgments.md`.
- **No promotion,** no product category Joe sells, and no link to his site in the body;
  the bio carries the site.
- **"Recently" is allowed** for events within a few weeks of submission; the exact dates
  go in the checking notes.

## READMEs

From Joe's 2026 repos (prospect-scanner, geo-herd-rider, chicago_crime_forecast). The
reader is Joe, a developer or a prospect, so sentences can run longer than in the paper.

- **Open with a bold first-person paragraph** saying what this is and why it exists, in
  plain words: "I built an AI system that finds consulting prospects..."
- **Then the author line:** name, Ph.D., "independent AI and machine learning
  consultant", site, LinkedIn, email; "Built with Claude Code"; started date
  (2026-Oct-22 style) and branch.
- **A disclaimer in a blockquote** when readers might misuse the work ("Not investment
  advice").
- **"How it works, at a glance":** a short paragraph and a mermaid flowchart that
  separates AI steps (blue, `ai`) from deterministic code (gray, `code`) and Joe's own
  steps (gold, `you`).
- **Say why for each design choice,** briefly: why two search tools, why outside
  reviewers.
- **A Status section that reports honestly,** including what isn't done or didn't work.
- **Then about the author and license** (public repos only). Granular details, such as
  the file map, setup and run commands, go on a child page (`docs/repo-guide.md`) with
  a one-line link from the README.
- The same voice rules and AI-tell checks apply. Some older READMEs contain em dashes;
  don't copy them.

## Samples

Joe's own writing, pre-AI:
- Sole-author papers (arguing a point): "Diagnosing Circumstellar Debris Disks", 2010,
  https://arxiv.org/abs/1006.4311 ; "The Secular Evolution of the Primordial Kuiper Belt",
  2003, https://arxiv.org/abs/astro-ph/0305602 ; spiral density waves at a gap edge, 2008,
  https://arxiv.org/abs/0803.0576 ; spiral bending waves, 2007,
  https://arxiv.org/abs/0705.3797
- GitHub READMEs, 2017-2019 (explaining a system; unchanged since, apart from a 2026-10-06
  contact-email edit): github.com/joehahn/predictive-maintenance-sim, hivemind,
  grid_walker, spark-one-off, cat-chase-grasshopper, tf-text-classification-demo
- Short post: jmh.datasciences/linkedin_feedback_post.md

AI-drafted, heavily edited by Joe (useful for structure for a business reader, weaker as
voice): github.com/joehahn/chicago_crime_forecast, blog/select_ai/select_ai_agent_blog.md
