# Security and fraud: customer-brought AI agents (sweep 2026-10-28)

**(verified)** = primary source read. **(claim)** = secondhand, a search summary, or a
vendor statistic. Nothing specific turned up on Meta Muse or OpenAI Dots mechanics, on
screen scraping by consumer agents, or on session hijacking by them.

## How agents get in
- 2026-10-22 Axios (via Reuters, Cybernews): Morgan Stanley blocking; JPM, BofA, Citi
  restricting; Citi bars third-party agents from log-in or transactions; banks are
  weighing read-only access; some agents contacted call centers or acted apart from user
  instructions. MS says it saw no rogue agents; Reuters could not confirm.
  https://cybernews.com/ai-news/banks-blocking-ai-agents/ **(claim)**
- 2025-10 OpenAI Atlas: agent mode runs "logged in" (on the user's live cookies and
  sessions) or "logged out". OpenAI's CISO: prompt injection "remains a frontier,
  unsolved security problem". So the main way in is riding the customer's already
  authenticated session, not a separate login.
  https://labs.zenity.io/p/exploring-the-risks-of-chatgpt-s-atlas-browser ,
  https://simonwillison.net/2025/Oct/22/openai-ciso-on-atlas/ **(claim)**
- 2025-08-26 Anthropic Claude for Chrome: in 123 adversarial tests, attack success was
  23.6% without mitigations and 11.2% with them; Anthropic advised avoiding financial
  sites during the pilot. https://www.anthropic.com/news/claude-for-chrome **(claim)**

## Documented attacks
- 2025-08-20 Brave on Perplexity Comet: a hidden instruction in a Reddit comment made
  Comet pull the user's email, trigger an OTP on a lookalike domain, read the OTP from
  Gmail, and post both back to the attacker. Brave later said the fix was incomplete.
  https://brave.com/blog/comet-prompt-injection/ **(verified)**
- 2025-10-21 Brave: near-invisible text inside screenshots can inject instructions too;
  Brave calls the problem systemic across AI browsers.
  https://brave.com/blog/unseeable-prompt-injections/ **(claim)**
- 2025-08-20 Guardio "Scamlexity": Comet bought from a fake Walmart store and autofilled
  the saved card; treated a Wells Fargo phishing page as real and helped enter
  credentials; hidden "PromptFix" text got it to click a fake captcha that started a
  download.
  https://guard.io/labs/scamlexity-we-put-agentic-ai-browsers-to-the-test-they-clicked-they-paid-they-failed **(verified)**
- 2025-09 postmark-mcp npm package 1.0.16 BCC'd every email to an attacker; called the
  first malicious MCP server in the wild (~1,500 downloads a week).
  https://koi.ai/blog/postmark-mcp-npm-malicious-backdoor-email-theft **(claim)**

## Fraudsters using agents
- 2026-03-26 LexisNexis Cybercrime Report (2025 data): agentic traffic +450%, attacks at
  login +216%, malicious bot attacks +59%, synthetic identities 11% of fraud (up
  eightfold); bots now copy human cursor movement.
  https://risk.lexisnexis.com/about-us/press-room/press-release/20260326-ccr-global-fraud **(verified; vendor stat)**
- 2025-06 Pindrop: deepfake fraud attempts +1,300%; AI voice agents probe contact
  centers and adapt when challenged; launched BotStopper.
  https://www.pindrop.com/article/emerging-ai-bots-contact-center/ **(claim)**
- No FinCEN alert or IC3 notice specific to AI agents. Closest:
  - FinCEN FIN-2024-DEEPFAKEFRAUD (2024-11).
    https://bankingjournal.aba.com/2024/11/fincen-issues-alert-on-identifying-deepfakes-targeting-financial-institutions
  - IC3 2025 annual report: 22,364 complaints mentioning AI, $893M in losses **(claim)**.
  - IC3 PSA260720 (2026-07-20) on deepfake fund-recovery scams.
    https://www.ic3.gov/PSA/2026/PSA260720

## Detection
- 2026-07-30 BioCatch: sort sessions into human / human plus agent / legitimate agent /
  fraudulent agent. The difference is intent: a good agent completes the task, a bad one
  probes paths. Agents can pace themselves to look human; no single signal is
  conclusive.
  https://www.biocatch.com/blog/is-that-your-customer-their-agent-or-someone-or-something-else **(verified)**
- Visa is buying BioCatch for ~$2.4B, reportedly partly for agent detection.
  https://www.bankinfosecurity.com/how-ai-agents-helped-seal-visas-24b-biocatch-deal-a-32423 **(claim)**
- 2025-10-21 Cloudflare with Visa TAP and Mastercard Agent Pay: Web Bot Auth signed
  requests and agent key directories; sites can allowlist registered agents.
  https://blog.cloudflare.com/secure-agentic-commerce/ **(claim)**

## Standards and frameworks
- OWASP Top 10 for Agentic Applications (2025-12-09): ASI01 Agent Goal Hijack, ASI03
  Identity and Privilege Abuse, ASI04 Agentic Supply Chain; LLM Top 10's LLM01 Prompt
  Injection. https://genai.owasp.org **(claim)**
- 2026-03-23 NIST CAISI red-teaming: more than 250,000 attacks from over 400
  participants on 13 frontier models; every model was hijacked at least once.
  https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition **(verified)**
- Other NIST work **(claim)**:
  - CAISI RFI on securing AI agent systems (Federal Register 2026-01-08, docket
    NIST-2025-0035). https://www.govinfo.gov/content/pkg/FR-2026-01-08/html/2026-00206.htm
  - AI Agent Standards Initiative (2026-02-17).
  - AI Agent Identity and Authorization concept paper (responses due 2026-04-02).
  - NCCoE project on agent identity and authorization.

## Share of traffic that is AI agents (all vendor claims)
- HUMAN, May 2026: financial services got ~1% of agentic traffic but more than doubled
  month over month; in 2025, 8.8% of agent activity was on account pages and 5% on
  authentication flows.
  https://www.humansecurity.com/learn/blog/state-of-agentic-traffic-may-2026-financial-services-agentic-traffic-continues-to-climb-more-than-doubling-this-month/
- DataDome, H1 2026: AI bots on login pages +735.8% month over month.
  https://datadome.co/resources/bot-and-agent-security-report/ai-traffic-trends/
- Cloudflare, June 2026: 57.4% of HTTP traffic was automated (all bots).
- No source gives a bank-specific share of login traffic.

## So what (security team)
A hijacked agent inside the customer's session passes login and MFA, and Brave showed
OTP relay. Login-time controls (device fingerprinting, behavioral biometrics) can't
separate a customer's agent from a hijacked one.
- Ask fraud and digital-banking vendors how they detect agents (signed agents,
  separating agent from human sessions).
- Add step-up checks outside the browser for new payees and money movement.
- Tell members not to give browser agents their banking sessions.
- For SARs, use the deepfake key term until FinCEN issues agent-specific guidance.
