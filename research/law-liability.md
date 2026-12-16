# Law, regulation and liability: customer-brought AI agents (US, sweep 2026-10-28)

**(verified)** = primary source read. **(claim)** = secondhand. Check claims before citing.

**Bottom line:** no US regulator has issued a rule or guidance specifically on
customer-brought agents. Who bears a loss rests on decades-old Reg E and Reg Z text, bank
contracts, and one CFAA appeal ruling.

## Reg E, Reg Z, UCC 4A
- 12 CFR 1005.2(m)(1): a transfer is not "unauthorized" if it was made by "a person who
  was furnished the access device ... by the consumer," unless the consumer has told the
  bank that person's transfers are no longer authorized.
  https://www.law.cornell.edu/cfr/text/12/1005.2 **(verified)**
- Comment 2(m)-2: a consumer who furnishes a device to someone who "exceeds the authority
  given" is "fully liable" until they notify the bank. Comment 2(m)-3: a device obtained
  "through fraud or robbery" still yields unauthorized transfers.
  https://www.consumerfinance.gov/rules-policy/regulations/1005/interp-2/ **(verified)**
- CFPB FAQs (June 2021): a consumer tricked into sharing credentials has not "furnished"
  an access device. This is the closest analogy for a hijacked or prompt-injected agent,
  but no one has applied it to agents.
  https://www.dwt.com/blogs/financial-services-law-advisor/2021/06/cfpb-unauthorized-transfer-consumer-liability **(claim)**
- **Unsettled:** whether an online-banking login is an "access device" in this sense. The
  FAQs imply the CFPB treats it as one. No CFPB statement or court ruling applies 2(m) to
  AI agents.
- CBA white paper (Jan 2026):
  - It is "at best, unclear" whether authorizing an agent counts as "furnishing" under
    Reg E.
  - Also unclear: whether it gives "actual, implied, or apparent authority" under Reg Z
    1026.12(b), and what happens when an agent is compromised.
  - Section 1033 "does not address liability."
  - https://consumerbankers.com/wp-content/uploads/2026/01/CBA-Agentic-Symposium-White-Paper-2026-01v2.pdf **(verified)**
- Reg Z: the $50 cap does not apply to use by someone with actual, implied or apparent
  authority. Network zero-liability policies go beyond the law but don't settle disputes
  over how far an agent's authority went. **(verified via CBA paper)**
- UCC 4A-202: the first question is whether a wire was authorized. If not, the loss
  shifts to the customer only where a commercially reasonable security procedure was
  agreed and followed in good faith (Patco/Ocean Bank). A wire an agent sends with the
  customer's own credentials may be treated as authorized. Nothing addresses agents.
  https://www.spencerfane.com/insight/fraudulent-wire-transfers-who-bears-the-loss/ **(claim, commentary)**

## CFPB Section 1033
- 2025-10-29: *Forcht Bank v. CFPB*, No. 5:24-cv-304 (E.D. Ky.) stayed the 2024 rule's
  compliance dates. The CFPB's ANPR (2025-08-22) reopens fees and who counts as an
  "authorized representative".
  https://www.consumerfinance.gov/compliance/compliance-resources/other-applicable-requirements/personal-financial-data-rights/ **(verified)**
- ~2026-08-04/06: the CFPB sent a "Personal Financial Data Rights Reconsideration" NPRM to
  OIRA for review. Not seen in the Federal Register as of late Oct; reports expect it to
  allow fees.
  https://www.consumerfinancemonitor.com/2026/08/06/cfpb-sends-new-section-1033-open-banking-proposal-to-oira-for-review/ **(claim)**
- The 2024 rule defined screen scraping and aimed to move data access to APIs. No 2026
  text addresses AI agents, and 1033 covers data access, not moving money.

## Regulators
- 2026-10-13, Reuters (six sources): the Fed, OCC and FDIC are asking banks of all sizes,
  in writing, how they audit, limit and shut down AI agents. These are banks' own agents,
  but it shows examiner interest.
  https://www.beri.net/article/fed-occ-fdic-bank-ai-agent-supervisory-questions-shutdown-audit-trail-chinese-models-sr-26-2-gap **(claim)**
- SR 26-2 (April 2026), the revised model-risk guidance, excludes generative and agentic
  AI; the agencies promised an RFI.
  https://www.sullcrom.com/insights/memo/2026/April/OCC-Fed-FDIC-Issue-Revised-Guidance-Model-Risk-Management **(claim)**
- NYDFS: the 2024-10-16 AI cybersecurity letter and a 2026-05-21 frontier-AI advisory are
  non-binding; neither addresses customer agents. **(claim)**
- NCUA, FFIEC, FinCEN, CFPB, FTC: **no statement** on customer AI agents, and **no
  regulator consumer alert** on sharing passwords with agents. The warnings come from
  banks.
- ~late June/early July 2026: Sen. Warner's letter to Treasury Sec. Bessent asks how
  current law splits liability when an agent errs or is defrauded; no response found.
  https://www.accountsrecovery.net/2026/07/03/warner-floats-federal-framework-for-ai-agents-presses-treasury-on-financial-services-risks/ **(claim)**

## Bank terms and notices
- **Wells Fargo Online Access Agreement, effective 2026-11-24** (Sections 15, 17(c),
  20(c)):
  - Third-party AI tools are not operated by Wells Fargo.
  - Requests through them "may be treated as if you made them directly".
  - The customer is responsible for managing the tool's access; the bank may restrict or
    block such tools.
  - https://www.wellsfargo.com/mobile-online-banking/updates/ **(verified, summary page)**
- **Bank of America, ~2026-10-27:** a customer email, "Protecting your finances in the AI
  World", says don't share credentials with AI tools; customers are responsible for what
  follows.
  https://techcrunch.com/2026/10/27/bank-of-america-kindly-asks-that-you-dont-share-your-banking-password-with-your-ai-assistant/ **(claim)**
- **JPMorgan, 2026-10-13 earnings call:** Dimon on a "liability transfer" to customers.
  JPM, Citi and MS reportedly bar agents that log in with credentials; Citi allows
  read-only through approved open-banking providers.
  https://cybernews.com/security/jpmorgan-chase-blocks-outside-ai-agents/ **(claim)**
- **Caveat:** contract terms can't waive Reg E rights (EFTA 1693l). "You're liable for
  your agent" only holds where Reg E's own exclusion already applies.

## Legislation and CFAA
- ***Amazon v. Perplexity*, 9th Cir. No. 26-1444:**
  - 2026-08-04: the panel vacated the preliminary injunction; Amazon is unlikely to win on
    the CFAA because the user, not Perplexity, accesses Amazon's systems. The court says
    it does not "establish a new legal regime governing agentic AI"; contract claims
    remain. **(claim, via news)**
  - 2026-09-10: rehearing en banc denied.
    https://www.courthousenews.com/wp-content/uploads/2026/09/amazon-perplexity-no-rehearing.pdf **(verified)**
  - **Implication:** banks can't count on the CFAA against customer-directed agents;
    contract and ToS are the remaining tools.
- **S. 5051, AI AGENT Act of 2026 (Warner), introduced 2026-07-21, referred to Senate Commerce.**
  Verified from the bill text on 2026-11-03.
  - Applies to platforms with >50M US customers; "online provider" includes personal finance.
  - Users get a right to delegate to FTC-registered agents "on the same terms as a user".
  - Requests must be verifiable, with easy revocation. Platforms may refuse agents that are
    unregistered or fraud-facilitating, or whose consent was revoked.
  - FTC rules in coordination with CFPB, FDIC, OCC; NIST standards for scope-limited,
    revocable delegation.
  - Silent on Reg E and loss allocation.
  - (The June discussion draft preceded it. The 2026-10-29 note calling S. 5051 a different
    bill was wrong: that note read only the long title.)
  - https://www.govinfo.gov/content/pkg/BILLS-119s5051is/html/BILLS-119s5051is.htm
- **AI Agent Accountability Act (Hawley/Murphy), announced 2026-10-01:** would extend
  CFAA liability to companies that build or operate agents; bill text not public.
  https://www.nextgov.com/artificial-intelligence/2026/10/ai-firms-should-be-held-liable-their-models-actions-lawmakers-say/416374/ **(claim)**
- **State:** CT PA 26-15 and CA AB 316 are mentioned in commentary but unconfirmed. No
  state law specific to financial accounts found.

## Securities
- FINRA 2026 Oversight Report (2025-12-09): first AI-agent subsection; flags autonomy and
  "scope creep"; expects human oversight, logging and a way to stop agents. Aimed at
  member firms' own agents.
  https://www.debevoisedatablog.com/2025/12/11/finras-2026-regulatory-oversight-report-continued-focus-on-generative-ai-and-emerging-agent-based-risks/ **(claim)**
- SEC: no statement on retail customers' own agents trading.

## EU contrast
- PSD3/PSR: political agreement Nov 2025; compromise texts Apr 2026; publication in the
  Official Journal expected H2 2026. Keeps strong customer authentication (SCA) and
  licensed API-based third-party access, leaving less room for agents to scrape logins.
  No agent-specific provisions confirmed.
  https://www.mofo.com/resources/insights/260430-psd3-and-the-payment-services-regulation-key-developments **(claim)**

## So what (small bank / CU)
How Reg E applies to an agent-initiated transfer is unsettled. A customer who knowingly
gave credentials to an agent probably falls under the "furnished" exclusion. A hijacked
or prompt-injected agent may look like fraud-induced sharing, which leaves the bank
liable, and contract terms can't change that.
- Update online-banking agreements on AI tools, with Wells Fargo as the template.
- Tell members how to revoke an agent and notify the institution, since notice ends the
  exclusion.
- Decide block / read-only / allow, and document the commercial reasonableness of wire
  authentication.
- Watch for the 1033 NPRM, the CFPB's first real chance to address agents.
