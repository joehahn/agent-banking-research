# Sanctioned agent access: payment rails and agent identity (sweep 2026-10-28)

**(verified)** = primary source read. **(claim)** = trade coverage or a blocked page.
Mastercard's site, FIS's site and the Benzinga transcript returned 403. **No source
names a community bank or credit union as live on any network agent program;** small
institutions get access through their processors.

## Card networks and payment protocols
- **Visa Trusted Agent Protocol (TAP):** launched 2025-10-14 with Cloudflare; agents sign
  requests (IETF Web Bot Auth) so merchants can tell a registered agent from a bot and
  see which consumer is behind it.
  https://www.nasdaq.com/press-release/cloudflare-collaborates-leading-payments-companies-secure-and-enable-agentic-commerce **(claim)**
  - Fiserv will deploy TAP across its merchant acquiring business (Dec 2025).
    https://www.businesswire.com/news/home/20251222678227/en **(claim)**
- **Visa Agentic Ready (2026-04-29):** issuer test program (live cards, real merchants,
  checks on enrollment, tokens and authorization); 20+ partners live in UK/EU, none
  named. Visa says Intelligent Commerce is live in the US with live transactions.
  https://investor.visa.com/news/news-details/2026/Visa-Announces-Global-Expansion-of-Agentic-Ready-Program/default.aspx **(verified)**
- **Visa FY Q4 2026 earnings call (late Oct 2026):** CEO cited ~50 AI partners live and
  Ramp's agentic bill pay generally available.
  https://www.benzinga.com/news/26/10/62641564/visa-q4-2026-earnings-call-transcript **(claim)**
- **Mastercard Agent Pay (Apr 2025):** "agentic tokens" tie a credential to a specific
  agent and the consumer's consent; Citi and U.S. Bank reported as the first US issuers.
  https://www.mastercard.com/news/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai/ **(claim)**
- **Mastercard (2026-09-30):** added trust and intelligence services to Agent Pay,
  including a probability score (in US testing) that an AI agent started a transaction,
  for issuers' authorization decisions. Partners Cloudflare and Skyfire (KYA).
  https://www.pymnts.com/mastercard/2026/mastercard-deploys-new-risk-insights-to-support-agentic-payments/ **(verified via PYMNTS)**
- **Google AP2:** launched Sep 2025 with 60+ partners; donated to the FIDO Alliance on
  2026-04-28 with v0.2, which supports autonomous purchases with no real-time user
  confirmation.
  https://www.fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/ **(verified)**
- **OpenAI/Stripe Agentic Commerce Protocol (ACP):** open-sourced Sep 2025; ChatGPT
  Instant Checkout went to all US users Feb 2026, reportedly pulled back around
  2026-03-24. Stripe and Tempo published a Machine Payments Protocol on 2026-03-18.
  https://www.digitalcommerce360.com/2026/02/16/openai-expands-agentic-commerce-push/amp/ **(claim, conflicting reports)**
- **Coinbase x402:** stablecoin pay-per-request protocol. x402 Foundation under the
  Linux Foundation (2026-04-02) with Visa, Mastercard, Amex, Google, Stripe, Cloudflare,
  AWS. 100M+ transactions, mostly bot micropayments under $0.10.
  https://docs.cdp.coinbase.com/x402/support/x402-foundation **(claim for figures)**
- **Amex (2026-04-14):** ACE developer kit (agent registration, intent, credentials) and
  Agent Purchase Protection for purchases by registered agents; select developers, US
  cards.
  https://www.fortune.com/2026/04/14/american-express-ai-payments-developers-purchase-protection/ **(claim)**
- **PayPal:** Agentic Commerce Services announced Oct 2025 (rollout unconfirmed); powers
  Microsoft Copilot Checkout (Jan 2026).
  https://www.digitalcommerce360.com/2025/10/28/paypal-agentic-commerce-ai-driven-shopping-services/ **(claim)**
- **Agentic Payments Alliance (2026-08-18):** an "EMV for AI agents" with 26 founders
  (Visa, Mastercard, Fiserv, Evertec, Shift4, Lithic, Episode Six...). First work:
  research and tests on agent identification and authorization. No banks or credit
  unions are founders.
  https://www.americanbanker.com/payments/news/rain-visa-mastercard-build-agentic-payments-alliance **(verified)**
- **Processors:**
  - FIS (Jan 2026): an agentic-commerce issuer offering with Visa and Mastercard, using
    KYA data, said to reach all FIS issuing clients by end of Q1 2026.
    https://www.fisglobal.com/about-us/media-room/press-release/2026/fis-launches-industry-first-ai-transaction-platform-to-help-banks-lead **(claim; shipping unconfirmed)**
  - Jack Henry, Velera/CO-OP: no issuer-side agent program found.

## Agent identity and authentication
- **IETF Web Bot Auth:** working-group draft
  draft-ietf-webbotauth-httpsig-protocol-00 (2026-09-01, Standards Track, Cloudflare and
  Google authors). Agents sign HTTP requests with a `Signature-Agent` header; keys are
  published at a well-known URL. Not yet an RFC.
  https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/ **(verified)**
- **Cloudflare signed agents:** a verified-bots category for user-directed agents that
  sign with Web Bot Auth; AWS WAF reportedly supports it.
  https://blog.cloudflare.com/signed-agents/ **(claim)**
- **KYA interoperability (2026-09-10):** Visa, Mastercard and Ant International started a
  cross-network Know Your Agent framework through Singapore's MAS (BuildFin.ai / SAFR),
  tracing each agent to a validated operator or cardholder. A proposal with no spec yet.
  https://www.electronicpaymentsinternational.com/news/ant-mastercard-visa-kya-agentic-commerce/ **(claim)**
- **FIDO Alliance (2026-04-28):** an Agentic Authentication working group (chairs from
  CVS Health, Google, OpenAI) on phishing-resistant delegation and telling user actions
  from agent actions, plus a Payments working group (Mastercard, Visa) holding AP2 and
  Verifiable Intent. No banks named. **(verified)**
- **OAuth:** the WSO2 on-behalf-of draft expired; a July 2026 draft says the OAuth
  working group was rechartered in June 2026 to cover agents acting for users.
  https://www.ietf.org/archive/id/draft-sweeney-wimse-credential-delegation-00.html **(claim)**
- **MCP authorization revision 2026-07-28:** deprecates Dynamic Client Registration for
  Client ID Metadata Documents (a stable, verifiable client identity URL); clients
  validate the code issuer (RFC 9207); credentials are bound to the authorization
  server that issued them; clients should identify themselves on every request.
  https://modelcontextprotocol.io/specification/2026-07-28/changelog **(verified)**
- **FDX (2026-04-14):** agentic-AI initiative and Exploration Brief on agent identity,
  consent and delegation, data minimization and downstream accountability. Input closed
  2026-05-29; no standard yet.
  https://financialdataexchange.org/fdx-feed/as-ai-agents-get-involved-in-financial-data-sharing-leading-standards-body-launches-initiative-to-stay-ahead/ **(verified)**

## Aggregators
- **Plaid:**
  - Effects (2026-05-21): developer MCP servers and a CLI; an MCP server for banks to
    manage their Plaid integrations "later in 2026". https://plaid.com/blog/effects-2026-recap/ **(verified)**
  - Bank linking for consumer agents: ChatGPT (05-15), Sierra (08-03), Meta Muse (09-08),
    Decagon (09-28), all via normal Plaid Link and tokens. https://plaid.com/blog/meta-muse/ **(claim)**
- **Akoya (2026-08-12):** a blog post arguing for KYA. The consent dashboard shows
  agent-mediated connections; agent registration is described as an ideal. It says a
  court enjoined the CFPB 1033 rule during reconsideration.
  https://akoya.com/blog/your-customers-ai-agents-are-coming **(verified)**
- **MX, Finicity:** no official agent products found.

## So what (small bank)
Sanctioned paths are forming in two places:
- **Cards:** agentic tokens, TAP signatures, Mastercard's agent-probability score.
- **Data:** token-based API access through aggregators instead of credential sharing.

A community bank or CU inherits these through its card processor and aggregator
connections, and none is publicly live yet.
- Ask processors and cores for their roadmaps on agentic tokens, Web Bot Auth and KYA
  signals.
- Push agents onto revocable token or API access.
- Treat unsigned agents using shared credentials as screen scraping, since the
  standards are still drafts.
