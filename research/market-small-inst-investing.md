# Market, small institutions, investing, demand (sweep 2026-10-28)

**(verified)** = primary article read. **(claim)** = secondhand. Axios, CNBC, Quartz,
CU Today and The Financial Brand returned 403, so items from them are claims.

## Follow-up news (Oct 13–28)
- **2026-10-27 American Banker:**
  - Wells Fargo confirms it is blocking unauthorized agents.
  - JPM's account agreement says customers who share credentials "assume the entire
    risk".
  - **An unnamed bank saw an agent reset a password, change approved transfer accounts
    and move $100K.**
  - Some banks block by IP (e.g., Anthropic, Meta).
  - Lead Bank and FDATA have proposed liability frameworks.
  - No agent maker is quoted.
  - https://www.americanbanker.com/news/banks-are-blocking-external-ai-agents-is-this-sustainable **(verified)**
- **2026-10-19 PYMNTS:**
  - Citi allows read-only access only, through authorized open-banking providers.
  - BofA's Moynihan: a human should approve money leaving an account; he doesn't expect
    agents to pull deposits.
  - Schwab blocks agent attempts "in the tens and 20s" a week and names Meta's Muse. It
    plans MCP servers so a client's own AI can check balances and do research, but not
    move money.
  - https://www.pymnts.com/?p=4326961 **(verified)**
- **2026-10-15 American Banker: "Poppy" (Personal Agent Protocol):**
  - An open standard from Meta and Sierra for agents to identify themselves and work
    within limits set by the customer and the business.
  - Joined: BofA, Wells, Synchrony, BBVA. Design partners: OpenAI, Visa, Mastercard,
    PayPal, Chime.
  - BofA Global Research: Muse had 2.5M US downloads by 09-19, eleven days after its 09-08
    launch.
  - https://www.americanbanker.com/payments/news/why-some-banks-are-exploring-bring-your-own-ai-agent **(verified)**
- **2026-10-13–16:** JPM allows agents read-only balances through Plaid or similar
  connectors, but no transactions.
  https://www.cnbc.com/2026/10/13/jpmorgan-ai-agents-account-access.html **(claim)**. RBC
  in Canada has blocked personal agents.
  https://theglobeandmail.com/business/article-banks-ai-agents-client-data-osfi **(claim)**
- **Agent makers:** no on-record response to the blocks from Meta, OpenAI, Google,
  Perplexity or Anthropic; their only visible move is Poppy.

## Small institutions
- **Q2 (2026-10-26):**
  - COO: personal agents are "the next channel".
  - Digital Banking MCP is in early access: the account holder consents at the
    institution's own login, and the institution sets permissions action by action.
  - Planned tools would block or allow declared AI browsers and detect undeclared ones.
  - Money movement is not committed.
  - https://www.q2.com/blog/personal-agents-and-banking-how-to-adapt-to-an-emerging-channel **(verified)**
- **ICBA (2026-10-01):** some customers already hand credentials to agents; banks should
  assume "dozens of AI agents are moving through its systems at any moment"; recommends
  guardrails once a session is identified as an agent, and passkeys.
  https://www.icba.org/web/payments/w/community-bank-cybersecurity-from-a-to-z-threats-solutions-bank-fraud-prevention **(verified)**
- **ICBA letter to NIST (2026-03-11):** treat agent systems as higher-risk, adopt Know
  Your Agent, constrain deployments by default, hold vendors accountable.
  https://www.icba.org/web/payments/w/icba-guidance-on-ai-agent-systems-must-reflect-the-realities-of-community-banking **(verified)**
- **Cores:**
  - Fiserv agentOS, Jack Henry on Google Cloud and FIS with Anthropic are mostly the
    institution's own agents.
    https://www.ccgcatalyst.com/thought-leadership/research-snapshot/sector-spotlight-ai-agents-and-connectors-for-banks-and-credit-unions/ **(verified)**
  - Nymbus shipped an MCP server (Apr 2026).
  - Jack Henry, Alkami, Corelation and Symitar: nothing public on customer agents.
- **America's Credit Unions, Filene, state leagues, Cornerstone:** no statements on
  customer agents found.

## Deposit flight
- 2026-09-27 Apollo's Torsten Slok: agents could move cash from checking paying ~0.1% to
  fintech accounts paying 3.3–5%.
  https://dailyhodl.com/2026/09/27/apollo-warns-ai-could-trigger-mass-deposit-flight-from-us-banks-heres-why/ **(claim)**
- 2026-10-01 American Banker:
  - Simon-Kucher: about two-thirds of US deposits earn almost nothing; the ~25% earning
    3–5% is most likely to move.
  - Jeff McMillan (former Morgan Stanley AI head): "repricing, not a run".
  - Erin Hennessy (PSECU): an agent-driven run "is absolutely coming".
  - https://www.americanbanker.com/news/ai-agent-bank-runs-possible-but-unlikely-experts-say **(verified; S-K figures claim)**
- 2026-10-08 FT via PYMNTS: JPM, BofA and Wells hold ~$1.6T in non-interest deposits.
  https://www.pymnts.com/news/artificial-intelligence/2026/ai-agents-wake-up-1-6-trillion-in-sleepy-bank-deposits/ **(claim)**
- An "Abacus" analyst note (KuCoin repost): community bank deposits are stickier but "not
  immune". **(claim, weak source)**

## Investing through agents
- **Catalyst (2026-10-08):** $30M seed led by Sequoia; plain English to strategy, with the
  user confirming each trade; pilot reportedly did "hundreds of millions" in volume
  (company figure); broker access method not disclosed.
  https://fortune.com/2026/10/08/sequoia-backed-catalyst-raises-30-million-build-ai-trading-agents-everyday-investors/ **(verified; volume claim)**
- **Asymptote Labs (~2026-10-20):** $5.5M seed (Tower Research Ventures); open-source Beacon
  monitors agents and blocks risky actions.
  https://securityweek.com/asymptote-labs-lands-5-5-million-seed-for-ai-agent-runtime-security **(claim)**
- **Robinhood (2026-05-27):** official MCP servers; agents trade in a separate agent
  account; crypto added 07-20; customer responsible, Robinhood does not supervise agents.
  https://decrypt.co/369153/robinhood-opens-platform-ai-agents-stock-trading-credit-card-spending **(claim)**
- **StockBrokers.com (2026-09-16):**
  - Official MCP servers: Robinhood, Public, Webull, tastytrade, IBKR, Moomoo,
    TradeStation (first, Jan 2026).
  - Schwab: community-built servers only, over its OAuth Trader API. Fidelity: no retail
    API.
  - https://www.stockbrokers.com/guides/ai-agent-brokers **(verified)**
- **Public:** "Agentic Brokerage" (2026-03-31); Kalshi agents (09-24); agents can move cash
  between bank and brokerage accounts, a direct path for deposits to leave.
  https://fortune.com/2026/09/24/public-ai-trading-agents-prediction-markets-kalshi-tie-up/ **(claim)**
- **Coinbase:** Agentic Wallets (02-11); Coinbase for Agents (06-11); Claude and ChatGPT
  trade in sandboxed sub-accounts with withdrawal limits.
  https://www.theblock.co/post/404458/coinbase-agents-dedicated-accounts-ai-bots-trade-pay-users **(claim)**

## Consumer demand (all claims)
- ABA (n>4,000, ~Oct 27):
  - 77% are concerned about letting agents move money.
  - 1 in 5 have already been asked for their financial credentials (per CU Today).
  - Morning Consult/ABA: 27% are likely to use an agent for balances or yield moves
    within 12 months; 61% unlikely.
  - https://www.cutoday.info/Fresh-Today/Survey-77-Of-Americans-Wary-Of-Letting-AI-Move-Their-Money-One-In-Five-Already-Asked-For-Financial-Credentials
- Prosper Insights (June 2026, n=7,675):
  - 7.7% use agentic AI: Millennials 13.3%, Gen Z 8.5%.
  - 82.6% prefer a person for banking.
  - https://www.financialcontent.com/article/bizwire-2026-10-8-ai-is-the-first-channel-to-act-on-consumers-behalf-40-of-americans-would-let-it-but-only-18-think-its-a-good-idea
- Betterment (n=1,000): 48% of Gen Z investors say AI has influenced a financial decision
  (Boomers 5%).
  https://fortune.com/2026/09/18/gen-z-ai-investing-advisors-financial-planning-sports-betting/
- EY global: 68% of Gen Z and 65% of Millennials use AI for some money management.
  https://www.ey.com/en_gl/newsroom/2026/04/nearly-half-of-global-consumers-now-use-ai-to-guide-savings-and-investment-decisions

## So what
- **Banks and CUs:** big banks have set the default: read-only access through approved
  aggregators or MCP, and a human approves money out. Small institutions will get this
  through their digital-banking vendor; only Q2 is public so far. The near-term risk is
  invisible credential sharing. The realistic deposit threat is gradual repricing of
  rate-sensitive balances, not a run.
- **Investing startups:** the brokers that matter offer sanctioned, sandboxed agent APIs
  with limits, so credential-based access is unnecessary and is now a liability.
  Consumers want AI advice more than autonomy, so products where the user confirms each
  trade fit current demand.
