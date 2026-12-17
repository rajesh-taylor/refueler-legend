---
title: Checking a client's Bitcoin: what your firm tells the server
standfirst: A lookup from the office doesn't just show a Bitcoin address. It shows who is watching it.
eyebrow: Bitcoin · Privacy · Professional practice
date: December 2026
readTime: 6 min
slug: checking-client-bitcoin-what-your-firm-tells-the-server
draft: Draft 3 · 17 Dec 2026
---

<!--
N2 · The professional's leak. Merges Article A and Article 21 (Multi-18). Problem only.
Audience: solicitors, accountants, financial advisers, family offices.
Words: "Bitcoin address" and "IP address" in full, every time. Never a bare "address".
Legend isn't named. No explorer is named as the problem.
Preview: python3 previews/serve.py, then http://localhost:4174/preview/n2/
-->

Every Monday morning, an accountancy practice checks 40 client Bitcoin addresses on a public
block explorer, from the office.

In its 2024 research, the Financial Conduct Authority found that 12% of UK adults owned
crypto.[^fca]

[The first piece in this series](/notes/what-your-block-explorer-knows-about-you/) showed what
one lookup sends: the Bitcoin address, the time, your IP address and your browser.

From a firm, the same lookup tells the server more: who is watching, that the Bitcoin address
is a client's, and which clients go together.

## Your IP address names the firm

An explorer never knows a name. It sees an IP address. To turn an IP address into a name,
someone has to send a second order, to the internet provider (ISP), asking whose line it was.

When the line is a firm's, that order returns the firm's name. Many offices have a fixed IP
address on a business line, and some larger firms hold IP addresses registered in their own
name, which anyone can look up in a public database.[^ripe] Then no second order is needed.

A regulated firm is also easy to find. Its name, its offices and often its partners are on a
public register. That is the point of a register. It also means that once an IP address points
to a firm, everything else about the firm is one search away.

## The client is the secret

A Bitcoin address on its own says nothing about who owns it. The lookup adds something new: that
this firm watches it.

If that Bitcoin address is ever tied to a person, through an exchange withdrawal, a court filing
or a leaked customer list, anyone holding the explorer's records can now see that the firm checks
it. That suggests the person is the firm's client. For a solicitor, the fact that someone is a
client is itself confidential.[^sra-code]

## 40 clients, one list

The 40 lookups arrive minutes apart, from one IP address, every Monday. The server doesn't
need to know they are clients. It sees 40 Bitcoin addresses watched together, by the same
connection, week after week.

That links the clients to each other. If one of them is named, the other 39 are now
"watched by the same firm as that person". A family office that checks several family members'
holdings in one sitting links the family's holdings the same way.

## How the list leaves the explorer

Every explorer is run by someone, somewhere, and answers to the courts there. A court order can
ask for whatever the operator kept. Requests can also travel between countries under mutual legal
assistance treaties. [verify: one plain source on MLAT reach]

An order naming the firm's IP address would return every Bitcoin address checked from that IP
address, for as long as the records go back. That is a list of the firm's clients' holdings,
grouped by date.

As [N1 explains](/notes/what-your-block-explorer-knows-about-you/#what-deleting-logs-can-and-can-t-do),
a short retention policy limits what is kept today. It can't stop a service being required to
start keeping records from now on, and being forbidden to say so.

A court order isn't the only way out. In 2021, leaked slides from a presentation to Italian
police showed a block explorer that had been run, without saying so, by a blockchain analytics
company. According to the slides, it recorded the IP addresses of people who searched it, could
list the other Bitcoin addresses searched from the same IP address, and passed leads to the
police.[^italy] Nobody using it knew who they were telling.

## Where a client lookup leaves a trace

The explorer's server is one place a lookup is recorded. It isn't the only one.

| | What it can record | Who can ask for it |
|---|---|---|
| **The explorer's server** | the Bitcoin address, the time, the firm's IP address, the browser | anyone with a court order where the operator is based, or through an order sent across borders |
| **The firm's ISP** | that the office connected to the explorer, and when | anyone with a court order in the ISP's country |
| **The firm's own network** | which sites staff visit; the full web address, with the Bitcoin address, if the firm inspects encrypted traffic | the firm's IT team or IT provider, and anyone who breaks into their systems |
| **The browser** | every Bitcoin address looked up, in its history, often synced to an online account | anyone who uses the same computer or signs in to the same account |
| **The client file** | what was checked, for which client, and why | the firm, under its own rules |

*Only the last row is a record the firm chose to keep. The others are kept by default.*

## What the rules say

Solicitors must keep the affairs of current and former clients confidential, unless the law
requires or permits disclosure or the client consents.[^sra-code] Accountants have a similar duty
under their professional code.[^icaew] [verify: ICAEW wording]

None of the guidance I have read says whether looking up a client's Bitcoin address on a public
service is a disclosure. The Solicitors Regulation Authority's 2023 report on crypto assets
covers money laundering, client money and advising on new technology.[^sra-ro] It doesn't
mention how a firm should check a client's holdings. I haven't found guidance from the Law
Society or ICAEW that does either. [verify: Law Society and ICAEW, current position]

That gap is the reason for this piece. I'm not saying a lookup breaches any rule. I'm saying
the question hasn't been asked.

## What a firm can do today

- **Run your own explorer.** Umbrel, Start9 and other home-node systems offer the Mempool app,
  which runs on your own node. A small machine in the office can do it. Your lookups never leave
  your hardware.
- **One client per sitting.** If you use a public explorer, don't check every client in one go.
  Over Tor, start a new Tor identity between clients. Without it, every lookup carries the
  office IP address.
- **Keep the record in the client file, not the browser.** Note what you checked and when in the
  file where it belongs, then clear the browser history of client lookups.

## What this can't hide

The blockchain is public. Anyone can look up any Bitcoin address and see its whole history. None
of the steps above changes that.

What can be kept private is the act of looking: who checked a Bitcoin address, when, and which
other Bitcoin addresses they checked alongside it. For a firm, that is the part that reveals its
clients.

## Take it to your IT team

If this piece leads anywhere, it's probably to your IT team. Five questions to take with you:

- Who in the firm looks up client Bitcoin addresses, with which tool, and from which computers?
- What does our network record about the sites staff visit, and for how long?
- Does any service we use receive client Bitcoin addresses in a form it can read?
- What does that service keep, for how long, and in which countries?
- If it were ordered to start recording our lookups, would the law let it tell us?

A service that never receives the Bitcoin address in readable form has less to keep, and less
to hand over. Anything else rests on a promise.

I'd like to hear what they find: [support@refueler.io](mailto:support@refueler.io).

## Next in this series

Research dating back to 1995 shows how to ask a server for one item without the server learning
which item you asked for. The next piece explains how it works:
[Asking a server without telling it what you asked](/notes/private-information-retrieval-explained/).

[^fca]: Financial Conduct Authority, [FCA finds crypto ownership continues to rise as it delivers plans to regulate crypto](https://www.fca.org.uk/news/press-releases/fca-finds-crypto-ownership-continues-rise-it-delivers-plans-regulate-crypto), 26 November 2024. The figures cover crypto in general, not Bitcoin alone.
[^italy]: CoinDesk, [Leaked slides show how Chainalysis flags crypto suspects for cops](https://www.coindesk.com/business/2021/09/21/leaked-slides-show-how-chainalysis-flags-crypto-suspects-for-cops), September 2021, and The Block, [Chainalysis used an IP-scraping block explorer to aid law enforcement, leaked docs say](https://www.theblock.co/linked/118223/chainalysis-used-an-ip-scraping-block-explorer-to-aid-law-enforcement-leaked-docs-say), 21 September 2021. The explorer was WalletExplorer.com. CoinDesk said it had verified the slides; Chainalysis declined to comment.
[^ripe]: [RIPE Database](https://www.ripe.net/manage-ips-and-asns/db/), the public register of IP address holders in Europe, the Middle East and parts of Central Asia. [verify]
[^sra-code]: Solicitors Regulation Authority, [Code of Conduct for Solicitors, RELs and RFLs](https://www.sra.org.uk/solicitors/standards-regulations/code-conduct-solicitors/), paragraph 6.3; the [Code of Conduct for Firms](https://www.sra.org.uk/solicitors/standards-regulations/code-conduct-firms/) has the same duty at 6.3. [verify: wording against the live page]
[^icaew]: ICAEW, Code of Ethics, the fundamental principle of confidentiality. [verify: section and link]
[^sra-ro]: Solicitors Regulation Authority, [Risk Outlook report: cryptocurrencies and other distributed ledger technologies](https://www.sra.org.uk/sra/research-publications/risk-outlook-crypto-dlt/), 2 February 2023.

<!--
## Before this can publish (checks, not copy)

1. SRA Code 6.3 (solicitors and firms): quote checked only from a summary of the page, not the
   verbatim text. Read the live page and match the paraphrase to it.
2. SRA Risk Outlook (2 Feb 2023): read in full. Confirm it says nothing on how firms look up
   client holdings, and that "money laundering, client money and advising" is a fair summary.
   It is an archived report, not current guidance: say "2023 report", never "guidance".
3. Law Society (England and Wales) and ICAEW: confirm neither has guidance on looking up client
   Bitcoin addresses. The Law Society's Practice Advice Service has said it has no specific
   guidance on bitcoin (Q&A "Can my client use bitcoin to purchase property?"); read it.
4. ICAEW Code of Ethics: section number and link for confidentiality.
5. Fixed IP addresses and the RIPE Database: confirm the link and that the "larger firms" claim
   holds; otherwise cut to "many offices have a fixed IP address".
6. MLAT sentence: one plain source (e.g. Home Office page on mutual legal assistance), or cut.
7. "Full web address ... if the firm inspects encrypted traffic": without TLS inspection a firewall
   sees the site, not the page. Keep the qualifier.
8. Contact: support@refueler.io, one line under the IT questions (Rajesh, 17 Dec; he wrote "refuele.io", read as a typo). Confirm.
14. FCA (26 Nov 2024; page "updated 6 Feb 2026" is a system update, no content change): 12% of UK
    adults own crypto, up from 10%. Crypto in general, not Bitcoin. Check for a newer FCA
    consumer research wave before publishing and use it if there is one.
9. No explorer named in the body; the Mempool app named only as the self-hosted option. The
   2021 Italian case names WalletExplorer and Chainalysis in its footnote only (Rajesh, 17 Dec),
   with "according to the slides" in the copy. Read both articles in full before publishing;
   CoinDesk's page shows 22 Sept 2021, its URL 21 Sept.
10. Legend isn't named. No prices. Copy rules (legend-ux-language.md §1): no "anonymous", no PIR
    claim, no exclamation marks.
11. N1 anchor: #what-deleting-logs-can-and-can-t-do must exist on the live N1 page.
12. Not in N2, but found while checking: legend-articles-list.md (Article 22) and
    legend-enterprise-pricing.md say "The SRA has mandated crypto asset accounting in estates".
    The 2023 report states no such mandate. Fix there before either is used.
13. Read time: count words before publishing.
-->
