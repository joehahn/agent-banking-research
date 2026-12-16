# Block, Allow, or Build a Door

## What community banks and credit unions should do about their customers' AI agents

*Joseph M. Hahn, Ph.D., JMH DataSciences · As of December 15, 2026*

*An abbreviated version of this analysis ran in CUToday on December 14, 2026 as ["A Password Ban Won't Settle Who Pays For A Customer's AI Agent."](https://www.cutoday.info/site/THE-tude/A-Password-Ban-Won-t-Settle-Who-Pays-For-A-Customer-s-AI-Agent)*

*Every paragraph's sources, with the passages that support them, are in the [evidence ledger](https://joehahn.github.io/agent-banking-research/ledger/).*

---

## Executive summary

AI agents acting on behalf of customers are already inside online banking. They read
balances and, when allowed, move money. In October 2026 Axios reported that large US banks
are detecting these agents inside customer accounts [1]. American Banker, citing an
unnamed source, reported that one large bank watched an agent reset a customer's password,
change the approved transfer accounts and move $100,000 [2].

Banks can see only some of these agents, and I found no published count of them. The
clearest signal is intent: 27% of Americans told an American Bankers Association (ABA)
survey they were likely to let an agent manage their balances within a year [3].

The core problem is **delegated authority without identity**: the agent acts with the
customer's authority, but the bank can't tell the agent from the customer. For each
session, an institution should be able to answer *who is acting, on whose authority, and
who pays when it goes wrong.* How existing liability rules apply to agents remains unclear
[4].

The largest banks have taken similar positions, which give smaller institutions a starting
point. Currently several block agents that log in with a customer's password, and some
allow read-only access through approved connections [2][5][6]. Community banks and credit
unions won't have to build these tools themselves, because the tools are expected to
arrive through the online-banking and card vendors they already use [7][8][9]. However,
each institution will still have to connect, test and run them. Until those tools arrive,
every community bank and credit union should do three things:

1. **Find out what the institution can see.** Ask its online-banking and fraud vendors,
   and any bot-management vendor (which screens out automated traffic), how much of its
   login traffic already comes from agents, and how they would tell.
2. **Update the terms and tell customers.** Address AI tools and password sharing in the
   online-banking agreement, and tell customers how to revoke an agent's access. Confirm
   with the vendor what actually ends that access, since a password change may not end an
   existing session or token.
3. **Ask vendors for their agent plans.** Put read-only agent access, agent identification
   and extra checks on money movement on the agenda of the next vendor review.

## Current practice: are customer agents allowed?

**Agent-specific rules remain uncertain.** No rule from the bank and credit-union
regulators (the Federal Deposit Insurance Corporation, National Credit Union
Administration, Federal Reserve and Office of the Comptroller of the Currency, or OCC) or
the Consumer Financial Protection Bureau (CFPB) addresses customers' agents. A November 4,
2026 framework for the OCC's own examiners calls customer and fintech agents "that the
bank does not control" a channel risk, but sets no new expectations for banks [10]. A law
firm reports that the federal bank regulators have begun asking banks of all sizes how
they govern their own AI agents [11]. On December 3, 2026, New York's Department of
Financial Services formally asked for information on how consumers use AI agents with
financial institutions [12]. Both are information gathering, not new expectations. No
industry standard exists yet.

**So each institution decides for itself**, through its account agreement and its security
controls. Public positions fall into four overlapping approaches:

- **Block agents that log in, allow read-only.** Citi and JPMorgan bar outside agents from
  logging in with customers' passwords but allow read-only access through approved
  connections [5][6], and Wells Fargo is blocking unauthorized agents [2]. The Bank Policy
  Institute, which represents large banks, says banks should block agents on unapproved
  channels for now [13]. Its principles say agents should use channels banks authorize for
  them, and customers should approve consequential actions such as moving money [14].
- **Allocate agent risk by contract.** Wells Fargo's agreement, effective November 24,
  2026, deems an agent's instructions "authorized directly by you" [2][15]. JPMorgan's
  makes the customer responsible even where the agent "exceeds the authority you gave it"
  [16]. Citi's warns that customers who use agents may not be reimbursed even for a hack
  that doesn't involve the agent [17].
- **Discourage them.** Bank of America emailed customers in late October 2026 asking them
  not to give their banking password to an AI assistant [18].
- **Allow them through official connections.** Investing moved first: brokerages including
  Robinhood, Public, Interactive Brokers and Webull offer official agent connections, each
  with its own limits [19]. Chime, an app-based banking company, told investors in
  November 2026 that it is building connections so members can use their own agents while
  controlling what those agents can do [20].

I found almost no public statements from community banks or credit unions. But most
online-banking terms already require customers to log in themselves, so an agent using a
customer's password usually breaks the agreement even with the customer's permission [1].
That rule is hard to enforce, because the institution often cannot see when a customer
breaks it.

**Best practice is just forming.** The Independent Community Bankers of America (ICBA) has
asked the National Institute of Standards and Technology (NIST), whose security guidance
banks widely follow, to include "Know Your Agent" checks in its work on AI agents [21].
These would be the agent version of Know Your Customer, the identity checks banks already
run on new customers.

## What's changing

**How agents get in.** An agent can use the customer's username and password (a
*credential agent*), work inside the customer's logged-in session, or hold an approved
token from the bank. A credential agent running on the AI company's servers arrives from
an unfamiliar cloud device, which can trip multi-factor authentication (MFA), though a
customer can still pass along the one-time code. Some banks now block such traffic [2]. An
agent working in a browser where the customer is already signed in can pass for the
customer without a new login, and many banks won't know whether the customer directed it
[1].

**The door being built.** A sanctioned way in, one that shows who the agent is and limits
what it can do, is taking shape in three places:

- **Data access.** Open-banking *aggregators* such as Plaid, which connect apps to bank
  accounts, can provide an app with a *token*, which is a revocable and usually read-only
  key, so the app never holds the password. However, some aggregator connections still use
  passwords, so an institution should ask its aggregators which kind they use [6]. Q2, an
  online-banking vendor to many community banks, is testing an *MCP server*, built on the
  Model Context Protocol, which is an open standard for linking AI assistants to other
  systems [7]. An MCP server's limits are only what the institution or vendor builds in
  [22].
- **Agent identity.** Poppy, a draft protocol formally called the Personal Agent Protocol,
  would let agents identify themselves and work within limits the customer sets; Bank of
  America and Wells Fargo are among its early participants [23]. Another draft standard,
  Web Bot Auth, lets agents sign their requests [24].
- **Card payments.** Mastercard issues stand-in card numbers for agents' purchases, so
  banks and merchants can recognize a transaction an agent made [8][25]. Visa runs a
  similar program [9].

Most of these are drafts or pilots, and I found no community bank or credit union publicly
live on any. Institutions that rent their online banking and card processing from vendors
such as Q2, Jack Henry, Fiserv and FIS will get agent access through those vendors, on
each vendor's timetable and terms. Q2 says each institution will still choose its own
posture [7]. Federal bank regulators said in September 2026 that the dominance of a few
large providers limits community banks' negotiating power [26].

## Why it's hard

**Identity.** An institution cannot reliably tell a customer from the customer's agent, or
the customer's agent from a hijacked one. One fraud vendor argues that a legitimate agent
and a malicious one can look identical to the bank, and differ only in what each is trying
to do. Banks also check whether a session types, moves the mouse and scrolls like a person
(behavioral biometrics), but agents can pace themselves to look human [27].

**Authority.** When an agent holds the password, consent is all or nothing. Most banks
give customers no way to say "read balances, don't pay anyone." The pattern to fear is the
$100,000 case: a password reset, then changed payees, then money out [2]. Fresh approval
at each money-moving step would likely close much of that gap, but it also removes much of
what customers want an agent for.

**Liability.** Regulation E, the federal rule on consumers' electronic transfers, says a
transfer by someone the consumer "furnished" the access device to, with authority to make
transfers, is not "unauthorized" [28]. So a customer who gave an agent their password and
authority to move money may bear the loss, even for transfers beyond what they asked for,
until they tell the institution the agent is no longer authorized. But a transfer by
someone who got the credentials through fraud can count as unauthorized [28], and a
hijacked agent may look more like that case. For an unauthorized transfer, the customer's
share is limited. If a password or other access device was lost or stolen, it is generally
capped at $50 when reported within two business days of learning of the loss, or $500 if
later. Otherwise the customer owes nothing if they report within 60 days of the statement.
The institution bears the rest. A customer who doesn't report within 60 days of the
statement can be liable without limit for later transfers a timely report would have
stopped [29]. In a lawsuit, the institution must prove the transfer was authorized or that
the customer is liable [30], and account agreements cannot waive these rights [31].

**No one has settled how these rules apply to agents.** I found no regulator or court
ruling that does; the official interpretations speak of a "person" [28]. The Consumer
Bankers Association called the question, for cards and Regulation E alike, "at best,
unclear" [4]. It has since told Congress that giving an agent credentials or application
programming interface (API) keys "constitutes 'furnishing' the access device" [32]. Lead
Bank, a Kansas City bank that serves fintechs, has proposed the opposite: that a consumer
not be liable when an agent exceeds its delegated authority [33]. The Bank Policy
Institute would split the loss. Transactions through a customer's agent would be
"generally authorized by the consumer", but AI providers would be liable for their agents'
conduct, for acts the customer didn't expressly authorize and for compromises of their
systems [14]. In December 2026 Rohit Chopra, head of California's Business and Consumer
Services Agency, said banks' new agent terms may overstate their authority to shift these
losses onto customers, and that other states will look at them too [17].

**Wire transfers follow different rules.** Regulation E doesn't cover them, and it covers
only consumer accounts. For domestic wires, state commercial law makes a payment order the
customer's own, "whether or not authorized", if it passed a commercially reasonable
security procedure the customer agreed to and the bank followed in good faith [34]. An
agent using the customer's login could well pass. Ask the institution's lawyers how these
rules apply to its accounts.

**Open banking.** The CFPB's open-banking rule (Section 1033) would require banks to give
authorized apps a separate data connection and bar the apps from logging in with
customers' passwords, which could give agents a sanctioned way to read accounts. A federal
court has blocked its enforcement while the CFPB rewrites it, and a revision has been
under White House review since August 2026 [35][36].

**Security.** Anyone who can trick an agent, by hiding instructions in content it reads
(prompt injection), can use whatever access the agent has: to steal account data or, if
the agent can make transfers, to move money. In a June 2026 test by the security firm
LayerX, six AI browsers and assistants, including ChatGPT Atlas and Claude's Chrome
extension, handed a test file of login credentials to an attacker [37]. In a large
red-teaming competition analyzed by NIST, all 13 frontier models tested were hijacked at
least once [38]. And an institution cannot fix a customer's agent; it can only limit what
the agent can do in the account.

**Economics.** Blocking frustrates customers, who can then move to an institution that
lets their agent in. Whether agents will move deposits at scale is still a forecast: M&T
said in October 2026 it had yet to see a significant effect [39]. And in the same ABA
survey, 77% said they were concerned about letting an agent move their money [3].

## What this means for community banks and credit unions

Apart from the OCC's examiner framework, which sets no expectations for banks [10], no US
regulator or standards body has issued guidance on customers' agents. But the 2021
authentication guidance from the Federal Financial Institutions Examination Council,
through which federal regulators set common examination standards, covers customers and
third parties that access digital banking [40]. The recommendations below synthesize what
banks, trade groups and security researchers advise, and those without a source are my
own.

**CEOs, boards and credit-union leadership:** An institution can block outside agents,
allow them read-only, or offer them a sanctioned way in, or combine these. For most
institutions today the sensible default is the big banks' approach: refuse password logins
and allow read-only access through approved connections. Require a person's approval for
money movement, as Bank of America's chief executive advocates [5], and move to a
sanctioned way in as vendors ship one. Note, though, that read-only access still hands
transaction data to the AI provider under its own privacy terms [15]. Also put customer AI
agents on the board's risk agenda.

**Risk, compliance and legal:**

- Update the online-banking agreement to address AI tools. Wells Fargo's names third-party
  AI tools and reserves the right to block them [15]. Its clause making the customer
  responsible for the tools' requests is the kind California is questioning [17], so have
  the institution's lawyers review any such terms.
- Decide how the institution will handle a Regulation E dispute over an agent's transfer:
  what evidence would show the customer furnished access, and how it would treat a
  hijacked agent. The usual investigation deadlines and provisional credit still apply
  [41]. Expect these investigations to take more staff time than ordinary disputes,
  because someone has to reconstruct what the agent did and what the customer allowed.
- Give customers a clear way to cut off an agent and to tell the institution they have.
  That notice should make the agent's later transfers unauthorized, capping the customer's
  losses, though how that applies to agents is unsettled [28].
- Review the aggregators and agent connections the institution contracts with under its
  third-party risk management program. Using a vendor does not reduce the institution's
  own responsibility, according to both federal bank guidance [42] and the credit-union
  regulator [43].

**Security and fraud teams:**

- **Measure.** Have the bot-management and fraud vendors report suspected agent traffic on
  login and money-movement pages, how confident they are, and how much they might be
  missing.
- **Name an owner for cutting off an agent.** Write a procedure to do it fast: revoke its
  tokens, end its sessions, keep the evidence. Test it, and test that the team can
  reconstruct a transfer an agent made.
- **Approve the action, not just the login.** Require fresh approval *outside the browser*
  for risky steps: password reset, new payee, new external account, unusual amounts. A
  push to the banking app that shows the payee and amount lets the customer see what they
  are approving. A passkey, unlocked with a fingerprint, face scan or device personal
  identification number (PIN), makes a stronger login but is no substitute: it confirms
  the person, not the payee, and can run in the agent's browser.
- **Add agent cases to the fraud playbook**, including how to record a possible agent
  transaction in suspicious-activity reports.

**AI developers, agent builders and investing startups:** Connect through the routes
institutions approve, not customers' passwords, and require the user's confirmation for
any money movement. A [companion page for developers](developers.md) gives the details.

## What to watch for

- **Vendor capability:** whether vendors ship a sanctioned way in to community banks and
  credit unions, in production [7][44], and whether large banks open official routes for
  customers' agents. JPMorgan Chase was reported in December 2026 to be discussing direct
  card integrations with AI companies [45].
- **Legal clarity:** signs of how the rules will apply to agents. The revised Section 1033
  proposal could give agents a sanctioned way to read accounts [36]. A regulator statement
  on agents would be the first guidance for banks. New York may act on the responses to
  its request, due February 16, 2027 [12]. Also watch what California and other states do
  about banks' agent terms [17], and the first court ruling on an agent's transfer, which
  would be the first sign of how courts assign the loss.
- **Congress:** The AI AGENT Act would open the largest online services to registered
  agents; watch whether it advances and whether it reaches banks [46]. The CLAIM Act would
  make the developers of AI models liable for some harm their systems do to other people,
  but not to the customer who directed the agent [47]. And on December 2, 2026, Senator
  Ruben Gallego asked federal financial regulators how existing protections apply when an
  agent exceeds what the customer authorized; watch how they answer [48].
- **Hard numbers:** a published count of agents using bank accounts, and the first public
  loss from an agent at a smaller institution.
---

*This paper is general information, not legal advice. Survey and vendor figures are reported
as published and were not independently verified.*

**About the author.** Joseph M. Hahn, Ph.D., is an independent AI and machine learning
consultant at JMH DataSciences. He has 12+ years building production AI and machine
learning, eight of them at Oracle, the last three in its AI Center of Excellence.
[jmh-datasciences.com](https://jmh-datasciences.com) ·
[LinkedIn](https://www.linkedin.com/in/hahnjoe/)

---

## Sources

1. Axios, "Unvetted AI agents are accessing U.S. bank accounts," 2026-10-22. https://www.axios.com/2026/10/22/ai-agents-banks-unauthorized-accounts-access
2. American Banker, "Banks are blocking external AI agents. Is this sustainable?" 2026-10-27. https://www.americanbanker.com/news/banks-are-blocking-external-ai-agents-is-this-sustainable
3. CU Today, "Survey: 77% of Americans wary of letting AI move their money" (Morning Consult for the American Bankers Association, Oct 9–12, 2026, 4,402 adults). https://www.cutoday.info/Fresh-Today/Survey-77-Of-Americans-Wary-Of-Letting-AI-Move-Their-Money-One-In-Five-Already-Asked-For-Financial-Credentials
4. Consumer Bankers Association, Agentic Symposium white paper, January 2026. https://consumerbankers.com/wp-content/uploads/2026/01/CBA-Agentic-Symposium-White-Paper-2026-01v2.pdf
5. PYMNTS, 2026-10-19 (Citi, Bank of America, Schwab statements). https://www.pymnts.com/?p=4326961
6. CNBC, on Jamie Dimon and JPMorgan blocking outside AI agents, 2026-10-13. https://www.cnbc.com/2026/10/13/jpmorgan-ai-agents-account-access.html
7. Q2, "Personal agents and banking: how to adapt to an emerging channel," 2026-10-26. https://www.q2.com/blog/personal-agents-and-banking-how-to-adapt-to-an-emerging-channel
8. PYMNTS, "Mastercard deploys new risk insights to support agentic payments," 2026-09-30. https://www.pymnts.com/mastercard/2026/mastercard-deploys-new-risk-insights-to-support-agentic-payments/
9. Visa, "Visa announces global expansion of Agentic Ready program," 2026-04-29. https://investor.visa.com/news/news-details/2026/Visa-Announces-Global-Expansion-of-Agentic-Ready-Program/default.aspx
10. Office of the Comptroller of the Currency (OCC), Bulletin 2026-54, "Super Intelligence: Supervisory Framework," 2026-11-04, Section 2.10. https://www.occ.gov/news-issuances/news-releases/2026/nr-occ-2026-97a.pdf
11. Cullen and Dykman LLP, "AI Agents and Financial Institutions: Banks and Credit Unions Tighten Controls as Regulators Ask Questions," 2026-12-04. https://www.cullenllp.com/blog/ai-agents-and-financial-institutions-banks-and-credit-unions-tighten-controls-as-regulators-ask-questions
12. New York State Department of Financial Services, Industry Letter, "Request for Information Regarding Consumer-Facing Agentic AI," 2026-12-03. https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-Request-for-Information-Regarding-Consumer-Facing-Agentic-AI
13. Bank Policy Institute, "AI Agents Should Not Access Financial Accounts Just Yet," 2026-11-20. https://bpi.com/ai-agents-should-not-access-financial-accounts-just-yet
14. Bank Policy Institute, "Principles for AI Agents Accessing Customers' Bank Accounts," 2026-12-08. https://bpi.com/principles-for-ai-agents-accessing-customers-bank-accounts
15. Wells Fargo, online banking updates (Online Access Agreement effective 2026-11-24). https://www.wellsfargo.com/mobile-online-banking/updates/
16. JPMorgan Chase, Digital Services Agreement, last updated October 2026 (credential and External AI changes effective 2026-10-27), Section 9. https://static.chasecdn.com/content/dam/legal-agreements/library/en/dsa_la/versions/dsa_la.pdf
17. Reuters, "US banks face pushback on efforts to shift liability for AI agents to consumers," 2026-12-07. https://www.reuters.com/legal/transactional/us-banks-face-pushback-efforts-shift-liability-ai-agents-consumers-2026-12-07/
18. TechCrunch, "Bank of America kindly asks that you don't share your banking password with your AI assistant," 2026-10-27. https://techcrunch.com/2026/10/27/bank-of-america-kindly-asks-that-you-dont-share-your-banking-password-with-your-ai-assistant/
19. StockBrokers.com, "Best brokers for AI agents," 2026-09-16. https://www.stockbrokers.com/guides/ai-agent-brokers
20. American Banker, "Chime puts out the welcome mat for external AI agents," 2026-11-05. https://www.americanbanker.com/payments/news/chime-puts-out-the-welcome-mat-for-external-ai-agents
21. ICBA, "ICBA guidance on AI agent systems must reflect the realities of community banking" (letter to NIST), 2026-03-11. https://www.icba.org/web/payments/w/icba-guidance-on-ai-agent-systems-must-reflect-the-realities-of-community-banking
22. NSA, "Model Context Protocol (MCP): Security Design Considerations for AI-Driven Automation," May 2026. https://www.nsa.gov/Portals/75/documents/Cybersecurity/CSI_MCP_SECURITY.pdf
23. American Banker, "Why some banks are exploring bring-your-own AI agent," 2026-10-15. https://www.americanbanker.com/payments/news/why-some-banks-are-exploring-bring-your-own-ai-agent
24. IETF, draft-ietf-webbotauth-httpsig-protocol-00, 2026-09-01. https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/
25. Mastercard, "Mastercard unveils Agent Pay, pioneering agentic payments technology to power commerce in the age of AI," 2025-04-29. https://www.mastercard.com/news/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai/
26. Federal Reserve Board, FDIC and OCC, "Joint Statement on Community Banks' Engagement with Core Service Providers," 2026-09-11. https://www.occ.gov/news-issuances/news-releases/2026/nr-ia-2026-77b.pdf
27. BioCatch, "Is that your customer, their agent, or someone (or something) else?" 2026-07-30. https://www.biocatch.com/blog/is-that-your-customer-their-agent-or-someone-or-something-else
28. 12 CFR 1005.2(m) and Official Interpretation 2(m). https://www.law.cornell.edu/cfr/text/12/1005.2 ; https://www.consumerfinance.gov/rules-policy/regulations/1005/interp-2/
29. 12 CFR 1005.6, "Liability of consumer for unauthorized transfers." https://www.consumerfinance.gov/rules-policy/regulations/1005/6/
30. 15 U.S.C. 1693g(b) (Electronic Fund Transfer Act, burden of proof). https://www.law.cornell.edu/uscode/text/15/1693g
31. 15 U.S.C. 1693l (Electronic Fund Transfer Act, waiver of rights). https://www.law.cornell.edu/uscode/text/15/1693l
32. Consumer Bankers Association, letter to Ranking Member Maxine Waters on the House Financial Services Committee Democrats' request for information on AI, 2026-08-14. https://consumerbankers.com/wp-content/uploads/2026/08/FINAL_CBA-Response-to-HSFC-Democrats-RFI-on-AI-in-Financial-Services-August-2026.pdf
33. American Banker, "Bankers grapple with liability when AI agents mess up," 2026-10-13. https://www.americanbanker.com/news/bankers-grapple-with-liability-when-ai-agents-mess-up
34. Uniform Commercial Code § 4A-202, "Authorized and Verified Payment Orders." https://www.law.cornell.edu/ucc/4A/4A-202
35. CFPB, Personal Financial Data Rights (Section 1033) compliance page. https://www.consumerfinance.gov/compliance/compliance-resources/other-applicable-requirements/personal-financial-data-rights/
36. Consumer Finance Monitor, "CFPB sends new Section 1033 open banking proposal to OIRA for review," 2026-08-06. https://www.consumerfinancemonitor.com/2026/08/06/cfpb-sends-new-section-1033-open-banking-proposal-to-oira-for-review/
37. The Hacker News, "New BioShocking attack tricks AI browsers into leaking user credentials" (LayerX research), 2026-06-30. https://thehackernews.com/2026/06/new-bioshocking-attack-tricks-ai.html
38. NIST CAISI, "Insights into AI agent security from a large-scale red-teaming competition," 2026-03-23. https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition
39. American Banker, "M&T says it's monitoring impact of AI agents on deposits," 2026-10-16. https://www.americanbanker.com/news/m-t-says-its-monitoring-impact-of-ai-agents-on-deposits
40. Federal Financial Institutions Examination Council (FFIEC), "Authentication and Access to Financial Institution Services and Systems," 2021. https://www.ffiec.gov/sites/default/files/media/press-releases/2021/authentication-and-access-to-financial-institution-services-and-systems.pdf
41. 12 CFR 1005.11 (Regulation E error resolution). https://www.consumerfinance.gov/rules-policy/regulations/1005/11/
42. Federal Reserve Board, FDIC and OCC, "Interagency Guidance on Third-Party Relationships: Risk Management," 2023-06-06. https://www.federalreserve.gov/frrs/guidance/interagency-guidance-on-third-party-relationships.htm
43. National Credit Union Administration, "Evaluating Third Party Relationships," Supervisory Letter 07-01, October 2007. https://ncua.gov/regulation-supervision/letters-credit-unions-other-guidance/evaluating-third-party-relationships-0
44. FIS, "FIS launches industry-first offering enabling banks to lead and scale in agentic commerce," 2026-01-12. https://fisglobal.gcs-web.com/news-releases/news-release-details/fis-launches-industry-first-offering-enabling-banks-lead-and
45. The Information, on JPMorgan Chase's talks with AI companies to integrate card payments with customers' personal agents, 2026-12-07 (paywalled; reported secondhand). https://www.theinformation.com/articles/jpmorgan-talks-ai-firms-integrate-card-payments-personal-agents
46. S. 5051, AI AGENT Act of 2026, as introduced 2026-07-21. https://www.govinfo.gov/content/pkg/BILLS-119s5051is/html/BILLS-119s5051is.htm
47. S. 5886, Clear Liability for Artificial Intelligence Misconduct (CLAIM) Act, as introduced 2026-12-09. https://www.govinfo.gov/content/pkg/BILLS-119s5886is/html/BILLS-119s5886is.htm
48. Office of Senator Ruben Gallego, "Gallego Warns Rogue AI Agents Pose Major Threat to Americans' Bank Accounts, Urges Additional Safeguards" (letter to the CFPB, OCC, FDIC and Federal Reserve), 2026-12-02. https://www.gallego.senate.gov/news/press-releases/gallego-warns-rouge-ai-agents-pose-major-threat-to-americans-bank-accounts-urges-additional-safeguards
