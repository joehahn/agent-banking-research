# For AI developers, agent builders and investing startups

## A companion to ["Block, Allow, or Build a Door"](paper.md)

*Joseph M. Hahn, Ph.D., JMH DataSciences · As of December 15, 2026*

[The paper](paper.md) explains what community banks and credit unions should do about their
customers' AI agents. This page is for the people building those agents: what the
institutions on the other end are doing, and how to build an agent they can let in.

- Don't build your agent to ask users for their bank passwords. Connect through the routes
  institutions approve instead: an aggregator's token, an MCP server the institution runs,
  or a brokerage's official agent connection. Banks are closing the password route [1][2].
- Make your agent identifiable: sign its requests with Web Bot Auth [3], and with MCP use
  the July 2026 revision's Client ID Metadata Documents for OAuth client registration [4].
  Neither is verified identity: a signature shows which agent is calling, not that the
  customer approved the action.
- Watch the identity and payment routes banks are joining: Poppy, a draft protocol
  formally called the Personal Agent Protocol that would let agents identify themselves
  and work within limits the customer sets, with Bank of America and Wells Fargo among its
  early participants [10]; and Mastercard's agentic tokens, stand-in card numbers issued
  for agents' purchases [11].
- Ask for the least access the task needs, and require the user's confirmation for any
  money movement.
- Treat every web page, email and tool result as untrusted input [5][6].
- Keep records of what the user authorized and what the agent did. In December 2026 the
  Bank Policy Institute, which represents large banks, set out principles that put duties
  on AI providers: don't collect bank passwords or screen-scrape, give the agent only the
  access the task needs, and keep records that let customers and banks reconstruct what
  happened [8].
- Expect liability to reach you. The same principles say AI providers should be liable for
  harm from their agents' conduct, for acts the customer didn't expressly authorize and
  for compromises of their systems [8]. A bill introduced in Congress on December 9, 2026,
  the CLAIM Act (S. 5886), would make the developers of AI models liable for some harm
  their systems cause to people other than the system's user [9].
- If your agent gives advice or places trades, the Financial Industry Regulatory Authority
  (FINRA), which oversees US broker-dealers, has flagged the risk of agents acting beyond
  their users' intended authority [7].

---

*This page is general information, not legal advice.*

## Sources

1. PYMNTS, 2026-10-19 (Citi, Bank of America, Schwab statements). https://www.pymnts.com/?p=4326961
2. CNBC, on Jamie Dimon and JPMorgan blocking outside AI agents, 2026-10-13. https://www.cnbc.com/2026/10/13/jpmorgan-ai-agents-account-access.html
3. IETF, draft-ietf-webbotauth-httpsig-protocol-00, 2026-09-01. https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/
4. Model Context Protocol specification, 2026-07-28 revision, changelog. https://modelcontextprotocol.io/specification/2026-07-28/changelog
5. Brave, "Agentic browser security: indirect prompt injection in Perplexity Comet," 2025-08-20. https://brave.com/blog/comet-prompt-injection/
6. NIST CAISI, "Insights into AI agent security from a large-scale red-teaming competition," 2026-03-23. https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition
7. FINRA, 2026 Annual Regulatory Oversight Report, GenAI section ("Emerging Trends in GenAI: Agents"). https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai
8. Bank Policy Institute, "Principles for AI Agents Accessing Customers' Bank Accounts," 2026-12-08. https://bpi.com/principles-for-ai-agents-accessing-customers-bank-accounts
9. S. 5886, Clear Liability for Artificial Intelligence Misconduct (CLAIM) Act, as introduced 2026-12-09. https://www.govinfo.gov/content/pkg/BILLS-119s5886is/html/BILLS-119s5886is.htm
10. American Banker, "Why some banks are exploring bring-your-own AI agent," 2026-10-15. https://www.americanbanker.com/payments/news/why-some-banks-are-exploring-bring-your-own-ai-agent
11. Mastercard, "Mastercard unveils Agent Pay, pioneering agentic payments technology to power commerce in the age of AI," 2025-04-29. https://www.mastercard.com/news/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai/
