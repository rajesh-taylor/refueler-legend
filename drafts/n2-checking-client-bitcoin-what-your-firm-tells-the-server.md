---
title: Checking a client's Bitcoin: what your firm tells the server
standfirst: A lookup from the office doesn't just show a Bitcoin address. It shows who is watching it.
eyebrow: Bitcoin · Privacy · Professional practice
date: December 2026
readTime: 8 min
slug: checking-client-bitcoin-what-your-firm-tells-the-server
draft: Draft 7 · 19 Dec 2026
---

<!--
N2 · The professional's leak. Merges Article A and Article 21 (Multi-18). Problem only.
Audience: accountants and estate solicitors first; then advisers and smaller offices whose clients
hold their own keys.
Words: "Bitcoin address" and "IP address" in full, every time. Never a bare "address".
Legend isn't named. WalletExplorer and Chainalysis are named in the body (Rajesh, 19 Dec: we surface facts).
Preview: python3 previews/serve.py, then http://localhost:4174/preview/n2/
-->

Every Monday morning, an accountancy practice checks 40 client Bitcoin addresses on a public
block explorer from their office.

They have a reason to. In November 2025 HMRC wrote to agents who had filed inheritance tax returns,
reminding them that cryptoassets count as property and asking them to check with their clients
whether they hold any.[^hmrc] The letter doesn't say how to confirm what a client holds.

If a custodian looks after a client's Bitcoin, the firm can ask it for a statement. Most family
offices that hold crypto use one.[^ubs] This piece is about the other clients: the ones who hold
their own keys, and whose firm looks up their Bitcoin addresses itself.

[The first piece in this series](/notes/what-your-block-explorer-knows-about-you/) showed what
one lookup sends: the Bitcoin address, the time, your IP address and your browser. From a firm,
it tells the server more: who is watching, that the Bitcoin address is a client's, and which
clients go together.

## Your IP address names the firm

An explorer never knows a name. It sees an IP address. To turn an IP address into a name,
someone has to send a second order, to the internet provider (ISP), asking whose line it was.

When the line is a firm's, that order returns the firm's name. Many offices have a fixed IP
address, and some larger firms run networks registered in their own name, which anyone can look up
in a public register.[^ripe] The law firms Clifford Chance, Freshfields and Withers are in it. So
are KPMG, Deloitte and Barclays. There's nothing wrong with that: it's how the internet keeps track of who
runs what. But a lookup from one of those networks needs no second order.

A regulated firm is also easy to find: its name, offices and often its partners are on a public
register. Once an IP address points to a firm, the rest is one search away.

## The client is the secret

A Bitcoin address on its own says nothing about who owns it. The lookup adds something new: that
this firm watches it.

If that Bitcoin address is ever tied to a person, through an exchange withdrawal, a court filing
or a leaked customer list, anyone holding the explorer's records can see that the firm checks it.
That suggests the person is the firm's client. For a solicitor, the fact that someone is a client
is itself confidential.[^sra-code]

## 40 clients, one list

The 40 lookups arrive minutes apart, from one IP address, every Monday. The server doesn't need
to know they are clients. It sees 40 Bitcoin addresses watched together, week after week.

That links the clients to each other. If one is named, the other 39 are "watched by the same
firm as that person". A family office checking several family members in one sitting links
their holdings the same way.

## One client, several wallets

A client may have a personal wallet, a joint one, one for the business and one shared with family.
Check them together and the server sees them together.

The blockchain can't say whose share is whose, or which payments were takings, tax or wages. The
client supplies those labels. They belong in the firm's own file, not on someone else's server.

## The wallet app does it too

You don't have to open a block explorer to send a lookup. A wallet app that shows a balance has to
get it from somewhere.

I checked two wallet apps. Both ask their maker's own servers by default, and both let you switch
to your own.[^wallets] Whoever runs the server a wallet uses can see what that wallet asks for. If
a client's wallet is loaded on an office phone to watch its balance, that now includes your firm.

## How the list leaves the explorer

Every explorer is run by someone, somewhere, and answers to the courts there. An order naming
the firm's IP address could return every Bitcoin address checked from it, for as long as the
records go back: a list of the firm's clients' holdings, grouped by date.

It needn't be the police. In England, a victim of fraud can ask a court to make a third party hand
over information. In 2021 the High Court made that order against two Bitcoin exchanges. The third
party must have been mixed up in the wrongdoing, so the bar for a bystander is high, and I found
no such order against a block explorer.[^np]

A court order isn't the only way out. In 2021, leaked slides from a presentation to Italian police
showed that Chainalysis, a blockchain analytics company, owned a public block explorer,
WalletExplorer.com. **The site's homepage said its author worked at Chainalysis. It didn't say the
company owned the site.**

According to the slides, the site collected visitors' IP addresses, could take one IP address and
find other Bitcoin addresses linked to it, and gave police leads. It could even pick up a Bitcoin
address that had never been used, if its owner looked it up. Chainalysis declined to comment at the
time.[^italy]

The slides covered wallets too. Chainalysis ran servers that some lightweight wallets connect to.
When one did, the company received the user's IP address and every Bitcoin address in the wallet.

WalletExplorer.com is still running. Its privacy notice, updated weeks after the leak, now calls it
"a Chainalysis website". It says the site logs each visitor's IP address and the page they asked
for, which may contain a Bitcoin address, and shares that with the company's other business
lines.[^italy-now]

## What this means for your clients

[The first piece](/notes/what-your-block-explorer-knows-about-you/#what-deleting-logs-can-and-can-t-do)
ended on a harder case. In theory, a company could be ordered to start recording your lookups, and
ordered not to tell you.

For a firm, follow that one step further. You couldn't warn your clients, because nobody could
warn you. You've promised to keep their affairs confidential. Part of that promise now rests on a
company you have no contract with, and it may not be free to tell you if something changes.

## Where a client lookup leaves a trace

The explorer's server isn't the only place a lookup is recorded.

| | What it can record | Who can ask for it |
|---|---|---|
| **The explorer's server** | the Bitcoin address, the time, the firm's IP address, the browser | anyone with a court order where the operator is based |
| **The firm's ISP** | that the office connected to the explorer, and when | anyone with a court order in the ISP's country |
| **The firm's own network** | which sites staff visit; the full web address, with the Bitcoin address, if the firm inspects encrypted traffic | the firm's IT team or IT provider, and anyone who breaks into their systems |
| **The browser** | every Bitcoin address looked up, in its history, often synced to an online account | anyone who uses the same computer or signs in to the same account |
| **The client file** | what was checked, for which client, and why | the firm, under its own rules |

*Only the last row is a record the firm chose to keep. The others are kept by default.*

## What the rules say

Solicitors must keep the affairs of current and former clients confidential, unless the law
requires or permits disclosure or the client consents.[^sra-code]

Accountants have a similar duty. In July 2026 the ICAEW reminded its members that it continues even
where the information later becomes public. It also said confidential client information shouldn't
be entered into digital tools without due diligence, contractual protections and internal
approval.[^icaew]

On block explorers, the ICAEW goes further than anyone else I found. Its 2024 paper on auditing
cryptocurrencies, which it says is not an authoritative guide, suggests **comparing a transaction
across several explorers to check that they agree.**[^icaew-audit] It also means several servers receive the lookup instead of one. The same paper lists data privacy as a benefit of a firm running its own node, warning that outside providers may have access to sensitive client data.

The Solicitors Regulation Authority's 2023 report on crypto assets covers money laundering, client
money and advising on new technology, not how a firm should check a client's
holdings.[^sra-ro]

The Law Society's answer to a solicitor whose client made their money in bitcoin, dated August 2026,
says it has no specific guidance. It sets out money laundering checks, and suggests that a firm
without the skills could bring in an expert, such as an accountant.[^lawsoc] Where the risk is high,
the regulations require extra checks, which may include finding independent sources to verify what
the firm has been told.[^reg33] For Bitcoin, a block explorer is an obvious place to look.

Its February 2026 guide to digital assets covers property, estates, money laundering and data
protection, but not how to check what a client holds.[^lawsoc-guide] The longer blockchain guidance
it helped publish in 2023 runs to 292 pages and never mentions a block explorer.[^lawsoc-blockchain]

So the rules can push a firm towards a lookup. None of these pages mentions what the lookup gives
away.

I'm not saying a lookup breaches any rule. But is looking up a client's Bitcoin address on a public service a disclosure?

## What a firm can do today

- **Run your own explorer.** Umbrel, Start9 and other home-node systems offer the Mempool app,
  which runs on your own node. A small machine in the office can do it. Your lookups never leave
  your hardware. If you audit the client, read the ICAEW's point about independence
  first.[^icaew-audit]
- **Ask which server your wallet app uses.** If it is the maker's, point the app at your own node.
- **One client per sitting.** If you use a public explorer, don't check every client in one go.
  Over Tor, start a new Tor identity between clients. Without it, every lookup carries the
  office IP address.
- **Keep the record in the client file, not the browser.** Note what you checked and when in the
  client file, then clear the browser history of client lookups.

## What this can't hide

The blockchain is public: anyone can look up any Bitcoin address and see its whole history. What
can be kept private is the act of looking: who checked a Bitcoin address, when, and which others
they checked alongside it. For a firm, that is the part that reveals its clients.

## Take it to your IT team

Five questions:

- Who in the firm looks up client Bitcoin addresses, on which website or app and on which devices?
- What does our network record about the sites staff visit and for how long?
- Does any service we use receive client Bitcoin addresses in a form it can read?
- What does that service keep, for how long and in which countries?
- If it were ordered to record our lookups and say nothing, could we ever tell?

A service that never receives the Bitcoin address in readable form has less to keep, and less
to hand over. Anything else rests on a promise.

I'd like to hear what they find: [support@refueler.io](mailto:support@refueler.io).

## Next in this series

Research, going back to 1995, shows how to ask a server for one item without the server learning
which item you asked for. It's being studied.

[^hmrc]: ICAEW, [Agents may be overlooking IHT on cryptoassets](https://www.icaew.com/insights/tax-news/2025/dec-2025/agents-may-be-overlooking-iht-on-cryptoassets), 19 December 2025, which links to [HMRC's letter](https://www.icaew.com/-/media/corporate/files/insights/tax-news/2025/december/hmrc-one-to-many-campaign-iht-cryptoassets.ashx), dated November 2025.
[^ubs]: UBS, [Global Family Office Report 2026](https://advisor.wellington-altus.ca/wp-content/uploads/2026/07/global-family-office-report-en-2026.pdf), which says custody is predominantly handled through banks, prime brokers and specialist providers.
[^wallets]: Cake Wallet's [published list of Bitcoin servers](https://github.com/cake-tech/cake_wallet/blob/main/assets/bitcoin_electrum_server_list.yml) marks one of its own as the default, and its [guide to using your own node](https://docs.cakewallet.com/features/advanced/custom-node) explains what a server's operator can see. Trezor says [Trezor Suite](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) uses Trezor's servers by default and that they don't log activity. Both read 19 December 2026.
[^ripe]: [RIPE Database](https://www.ripe.net/manage-ips-and-asns/db/), the public register for Europe, the Middle East and parts of Central Asia, searched 19 December 2026 for Clifford Chance LLP, Freshfields Bruckhaus Deringer LLP, Withers LLP, KPMG LLP, Deloitte LLP and Barclays Bank PLC. For how an IP address becomes a company name, and where that goes wrong, see [Scout's worked example](https://scoutmetrics.co.uk/blog/how-an-ip-address-becomes-a-company-name).
[^sra-code]: Solicitors Regulation Authority, [Code of Conduct for Solicitors, RELs and RFLs](https://www.sra.org.uk/solicitors/standards-regulations/code-conduct-solicitors/), paragraph 6.3; the [Code of Conduct for Firms](https://www.sra.org.uk/solicitors/standards-regulations/code-conduct-firms/) has the same duty at 6.3.
[^np]: A Norwich Pharmacal order. Addleshaw Goddard, [Norwich Pharmacal order granted against two bitcoin exchanges](https://www.addleshawgoddard.com/en/insights/insights-briefings/2022/dispute-resolution/norwich-pharmacal-order-granted-against-two-bitcoin-exchanges/), 24 March 2022, on *Mr Dollar Bill Ltd v Persons Unknown* [2021] EWHC 2718 (Ch). For the test, see [Macfarlanes](https://www.macfarlanes.com/insights/102l6vc/english-court-adds-norwich-pharmacal-relief-to-the-weaponry-available-to-victims).
[^italy]: CoinDesk, [Leaked slides show how Chainalysis flags crypto suspects for cops](https://www.coindesk.com/business/2021/09/21/leaked-slides-show-how-chainalysis-flags-crypto-suspects-for-cops), September 2021, and The Block, [Chainalysis used an IP-scraping block explorer to aid law enforcement, leaked docs say](https://www.theblock.co/linked/118223/chainalysis-used-an-ip-scraping-block-explorer-to-aid-law-enforcement-leaked-docs-say), 21 September 2021. The slides are undated and in Italian. CoinDesk said it had verified them.
[^italy-now]: WalletExplorer.com, [Privacy Notice](https://www.walletexplorer.com/privacy), last updated 14 October 2021, read 19 December 2026.
[^icaew]: ICAEW, [Protecting client confidentiality](https://www.icaew.com/regulation/regulatory-news/regulatory-news-2026-07/protecting-client-confidentiality), 28 July 2026. The duty is in subsection 114 of its Code of Ethics.
[^icaew-audit]: ICAEW, [Considerations for auditing cryptocurrencies](https://icaew.com/-/media/corporate/files/technical/technology/know-how/considerations-for-auditing-cryptocurrencies.ashx), 19 September 2024.
[^lawsoc]: The Law Society, [Can my client use bitcoin to purchase property?](https://www.lawsociety.org.uk/Contact-or-visit-us/Helplines/Practice-advice-service/Q-and-As/Can-my-client-use-bitcoin-to-purchase-property), 7 August 2026.
[^lawsoc-guide]: The Law Society, [Introduction to digital assets](https://www.lawsociety.org.uk/topics/ai-and-lawtech/introduction-to-digital-assets), 4 February 2026.
[^lawsoc-blockchain]: The Law Society, Tech London Advocates and the Society for Computers and Law, [Blockchain: legal and regulatory guidance](https://blockchain.scl.org/download/17b7f1bebaab46df987f768067f86f0a), third edition, June 2023. I searched the text for "explorer".
[^reg33]: Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, [regulation 33](https://www.legislation.gov.uk/uksi/2017/692/regulation/33), paragraphs (1) and (5)(a).
[^sra-ro]: Solicitors Regulation Authority, [Risk Outlook report: cryptocurrencies and other distributed ledger technologies](https://www.sra.org.uk/sra/research-publications/risk-outlook-crypto-dlt/), 2 February 2023.

<!--
## Before this can publish (checks, not copy)

Read on the source pages, 19 Dec: SRA Code 6.3 (solicitors and firms); ICAEW July 2026 article and the
explorer, node and privacy parts of its 2024 audit paper; HMRC's letter (ICAEW's copy); Cake Wallet's server
list and Trezor's page; UBS custody line; RIPE's description; the Norwich Pharmacal test and 2021 case (law-firm notes,
not the judgment).

Still open:
1. Done 19 Dec: Law Society Q&A (7 Aug 2026) and regulation 33 read. The sector's anti-money laundering
   guidance (LSAG part one, 9 Dec 2026) was searched, not read: "explorer" and "blockchain" don't appear. The blockchain
   guidance (third edition, 292 pages) was searched the same way: no "explorer".
2. SRA Risk Outlook (2 Feb 2023): archived, so "2023 report". Confirm it is silent on looking up holdings.
3. Done 19 Dec: Italian case checked against CoinDesk's text and three of the slides (from Rajesh), The Block, and the
   explorer's own privacy notice. Named in the body (Rajesh, 19 Dec; was footnote only). The slides are marked
   proprietary and confidential: describe them, don't print them. Re-read the privacy notice on the day.
4. Done 19 Dec: six UK firms confirmed by name in RIPE (Barclays Bank PLC, AS39550 KPMG, AS42536 Deloitte, AS202787 Withers,
   AS56614 Freshfields; 193.111.24.0/23 Clifford Chance). Search again on the day.
5. "I found no such order against a block explorer": searches only, no case-law database. Search again before publishing.
6. UBS is linked through a third party's copy. Use UBS's own link if it opens.
7. Wallet defaults can change: re-check both pages on the day. Wallet names stay in the footnote.
8. "Full web address ... if the firm inspects encrypted traffic": keep the qualifier.
9. Contact: support@refueler.io. Confirm.
10. N1 anchor #what-deleting-logs-can-and-can-t-do must exist on the live page, and N1 must publish first.
    N2's "ended on a harder case" quotes N1's closing lines: keep the two in step.
11. N1 says "forty", N2 says "40". Pick one.
12. Legend isn't named. No prices. Copy rules: legend-ux-language.md section 1.
13. Not in N2: legend-articles-list.md (Article 22) and legend-enterprise-pricing.md say "The SRA has mandated
    crypto asset accounting in estates". The 2023 report states no such mandate. Fix before either is used.

Cut in draft 5: the FCA ownership figure. The newest wave (2025) is 8% of UK adults, down from 12% in 2024, and
HMRC's letter is the better reason for a firm to care. Also cut: the link to N3, which has no date.
-->
