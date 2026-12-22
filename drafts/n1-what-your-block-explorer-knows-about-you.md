---
title: What a block explorer learns when you look up a Bitcoin address
standfirst: The chain is public. Which Bitcoin addresses you watch and when, doesn't have to be.
eyebrow: Bitcoin · Privacy · Legal
date: December 2026
readTime: 5 min
slug: what-your-block-explorer-knows-about-you
draft: Draft 13 · published 22 Dec 2026
---

<!--
N1 · Problem only. Replaces drafts/article-14-tor-section.md (its "What Legend changes" half waits
for the launch article).
Words: "Bitcoin address" and "IP address" in full, every time. Never a bare "address".
Preview: python3 previews/serve.py, then http://localhost:4174/preview/n1/
-->

Every time you look up a Bitcoin address on a public block explorer, you tell that server which
Bitcoin addresses you're watching. It doesn't prove you own them. It doesn't need to.

## What one lookup sends

When you paste a Bitcoin address into a block explorer, it usually becomes part of the page's web
address: `explorer.example/address/bc1q…`. Your browser sends that request to the explorer's
server. With it go your IP address, the time and the browser you use.

Every web server receives this. Most write it down by default, one line per request, in a file
called an access log. Whether that file is kept for an hour, ten days or for good is the
operator's choice. From outside, you can't check which.

## Why a list is worse than one Bitcoin address

You rarely look up just one. You check your own wallet, your savings, perhaps a relative's or a
client's. The lookups arrive one after another, from the same IP address, minutes apart. The
server doesn't need your name or proof of who owns what to see that these Bitcoin addresses are
watched together, from one connection.

Picture an accountancy practice checking forty client Bitcoin addresses every Monday morning. If
one of them is ever tied to a name, through an exchange withdrawal or a court filing, the other
thirty-nine come with it.

## When it matters most

When a wallet maker gets its random number generation wrong, its customers rush to check their
balances haven't been swept. Each one looks up their Bitcoin addresses at the moment those coins are most at risk.

It happened this year. From March 2021, a firmware fault in Coldcard hardware wallets meant that new
keys came from a weak software random number generator, not the device's own hardware one. The Mk2
and Mk3 were hit hardest. By the maker's estimate, their keys had about 40 bits of randomness where
128 were intended: roughly a trillion possibilities, few enough for a computer to try.

The thefts began on 29 July 2026. By mid-August, one count had reached about 1,779 BTC, from more
than 8,600 Bitcoin addresses. The maker says there is no confirmed total.[^coldcard]

## But I use Tor

Tor does one job well: it hides who is asking.

It wraps your request in three layers of encryption and passes it through three relays. Each
relay removes one layer and knows only the step before it and the step after it.

- Your internet provider (ISP) sees that you use Tor, and when. It doesn't see which site you visit.
- The explorer sees a request from a Tor relay, not from your home, your office or your phone.
- If the explorer has a .onion address, the request never leaves the Tor network at all.

What Tor can't do is change the question. The Bitcoin address still arrives at the explorer,
along with the time. Tor also reuses the same route for about ten minutes,[^tor] so the Bitcoin
addresses you check in one sitting can still arrive as a group.

Tor hides who is asking. It was never built to hide what is asked.

## And a VPN that changes country every time?

A VPN hides your IP address from the explorer too, but one company carries all your traffic and
sees your IP address and every site you visit; multi-hop keeps that from outsiders, not from the
company. Changing country for each lookup stops the explorer grouping your lookups by IP address,
but not by timing or by your browser, and the Bitcoin address still arrives every time. Paying for
the VPN without ID keeps your name off its records, not your IP address off its servers, so the
trust simply moves from the explorer's logs to the VPN's.

Some VPNs have shown that promise holding. In April 2023, Swedish police arrived at Mullvad's
office with a search warrant to take customer data, and left with nothing, because none are
kept.[^mullvad]

## Who sees what

| | Public explorer | VPN | Tor | Your own explorer |
|---|---|---|---|---|
| **ISP** | the explorer, the times | the VPN, the times | Tor, the times | new blocks |
| **VPN provider** | – | your IP address, the explorer, the times | – | – |
| **Block explorer** | Bitcoin addresses, the times, your IP address | Bitcoin addresses, the times, the VPN's IP address | Bitcoin addresses, the times | only you |
| **To name you** | orders to the explorer and your ISP | orders to the explorer, the VPN and your ISP, if the VPN kept logs | more than a court order | nothing to ask for |

*The explorer never knows your name. A court order to it returns what it kept; a second order to your ISP turns an IP address into a name.*

## What deleting logs can and can't do

Some explorers publish how long they keep their logs, and some keep them for days, not years.
That is better practice.

It is still a promise about what the operator chooses to do. You can't check it from outside. And
it only covers the past. The law can require a service to start keeping records from now on, ==and
forbid it to say so.==

- In the UK, the Investigatory Powers Act 2016 lets the Secretary of State, with a judicial
  commissioner's approval, require a "telecommunications operator", a term the Act defines broadly,
  to keep communications data for up to twelve months. The operator must not disclose that the
  notice exists without the Secretary of State's permission.[^ipa]
- In the US, a court order under 18 U.S.C. § 3123 can require a provider to record connection
  details from now on, for up to sixty days at a time, renewable. The order is sealed, and the
  provider must not disclose it unless the court allows it.[^penreg]

A deletion policy has no answer to that, because the Bitcoin addresses keep arriving every day.

So the question isn't how long an explorer keeps your lookups. It's whether your Bitcoin
addresses need to reach anyone else's server at all.

## What you can do today

- **Run your own explorer.** Umbrel, Start9 and other home-node systems offer the Mempool app,
  which runs on your own node. To look up Bitcoin addresses it also needs an indexer, such as electrs or
  Fulcrum. With both on your own hardware, your lookups stay there.
- **Don't check everything in one sitting.** Between unrelated sets of Bitcoin addresses, start a
  new Tor identity, or come back later.

Tor hides who is asking. Nothing on a public explorer hides what was asked.

> In theory, a company could be ordered to start recording your lookups, and ordered not to tell
> you. I found no case of it happening to a block explorer. But then, there's no way of knowing.

The next piece looks at lookups from a firm's side:
[Checking a client's Bitcoin: what your firm tells the server](/notes/checking-client-bitcoin-what-your-firm-tells-the-server/).

Research, going back to 1995, shows how to ask a server for one item without the server learning
which item you asked for. It's being studied.

[^coldcard]: Coinkite, the maker of Coldcard, [Seed-Generation Incident Postmortem](https://blog.coinkite.com/reports/coldcard-seed-generation-incident-postmortem-2026-11-23.pdf), 23 November 2026. The count is Galaxy Research's, 14 August 2026, as quoted there. See also Fieldfisher, [Coldcard hack: what happened and what victims can do to recover](https://www.fieldfisher.com/en/insights/coinkite-coldcard-hack-what-victims-need-to-know), 13 August 2026, which gives the earlier figures.
[^ipa]: [Investigatory Powers Act 2016](https://www.legislation.gov.uk/ukpga/2016/25/contents), sections 87 (retention notices), 95 (no disclosure) and 261 (definitions), as amended in 2024.
[^penreg]: [18 U.S.C. § 3123](https://www.law.cornell.edu/uscode/text/18/3123), subsections (c) (sixty days) and (d) (sealing and non-disclosure).
[^tor]: Tor Project, [Tor path selection](https://support.torproject.org/about-tor/how-tor-works/path-selection/): ten minutes for new connections, while the route works. A connection that stays open keeps its route.
[^mullvad]: Mullvad, [Mullvad VPN was subject to a search warrant. Customer data not compromised](https://mullvad.net/en/blog/mullvad-vpn-was-subject-to-a-search-warrant-customer-data-not-compromised), 20 April 2023.

<!--
## Before this can publish (checks, not copy)

**Published 22 Dec 2026; all checks done.** The live page leaves out the N2 line until N2 publishes.

1. Done 19 Dec: Coldcard read in Coinkite's postmortem (23 Nov) and Fieldfisher (13 Aug). Corrected: start date 29
   July, not 30; newer loss count; all models Mk2 to Q were affected, so "some devices" is gone. Keys made
   with 50 or more private dice rolls weren't weakened. Mk2/Mk3 about 40 bits, Mk4/Mk5/Q about 72 (the maker's
   estimates; 72 not independently established). No source found gives losses by model, so don't say most thefts were
   Mk3. The code was public under MIT plus the Commons Clause: not open source, but readable. Don't say it couldn't
   be checked.
2. Done 21 Dec: Tor's own support page says ten minutes (now a footnote). Tor Browser may keep a route longer while a
   site is in use; not confirmed at source, so not claimed.
3. IPA: whether a website is a "telecommunications operator" is unsettled; the copy says "defined
   broadly" and claims no more. § 3123 covers connection details, not the Bitcoin address in the
   page's web address; the copy says "connection details" on purpose.
4. No explorer named as the problem. The Mempool app is named only as the self-hosted option.
5. Copy rules (legend-ux-language.md §1): no "anonymous", no PIR claim, no exclamation marks.
6. Anchor: "But I use Tor" keeps #but-i-use-tor.
7. Legend isn't named in this piece at all.
8. Done 19 Dec: IPA s.87 (Secretary of State, Judicial Commissioner, 12 months), s.95 (no disclosure
   without permission) and 18 U.S.C. § 3123(c) and (d) read on the official and Cornell pages; copy
   corrected to match.
9. Done 19 Dec: Mempool is on Umbrel (apps.umbrel.com/app/mempool, 3.3.2, 26 Oct 2026) and on Start9
   (github.com/Start9Labs/mempool-startos, which runs against your own node). Read time: 5 min. Indexer, 21 Dec: Umbrel's
   app requires electrs; Start9's lets you pick electrs or Fulcrum, or an external server, hence "on your own hardware".
10. Done 22 Dec: Live page in refueler.io: notes page, shimmer + list CSS into notes.css, table stacks on phones.
11. Closing (Rajesh, 19 Dec): "I found no case" rests on the L5 search of 17 Dec (UK and US only). Rajesh searched again
    21 Dec: still none. WalletExplorer.com already logged and shared; it wasn't ordered to start. That story is N2's. "Ordered to start recording your lookups" is general: check 3 still applies.
12. Done 22 Dec: The closing lines sit in a card (`>` in the draft, `.key-card` in previews/serve.py). Port the card to notes.css
    with the shimmer and list spacing.
-->
