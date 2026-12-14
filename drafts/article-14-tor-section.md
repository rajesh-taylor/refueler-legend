# Article 14 — Tor section (draft 1)

> **Article:** 14 — The metadata leak nobody talks about (`what-your-block-explorer-knows-about-you`)
> **Section:** "But I use Tor" + "What Legend changes, and what it doesn't"
> **Status:** Draft 1 · 14 Dec 2026. Not for publication until Legend is live (see `legend-articles-list.md`).
> **Byline:** Rajesh Taylor. Notes register.
> **Article 16 is merged in** (14 Dec 2026). This section carries the whole Tor argument; there is no
> separate technical companion. The privacy explainer modal links here.

---

## But I use Tor

Good. Tor does one job well: it hides where you are. The explorer sees a Tor exit,
not your office, your home or your phone.

Tor doesn't hide what you ask. The address still arrives at the explorer, along with
the time you asked. So do the other addresses you looked up around the same time.

That list is the problem. Tor Browser sends your lookups to the same site over the same
route for minutes at a time, so a session arrives as a group. The explorer doesn't need
to know who you are. It knows that one person is watching these addresses together.

Picture a practice that checks forty client addresses every Monday morning. Over Tor,
the explorer can't name the practice. It can still see forty addresses, watched as one
set, on a schedule. If one of those addresses is ever tied to a name — through an
exchange withdrawal, a court filing or a probate record — the other thirty-nine come
with it.

The worst moment is the one Tor users trust it most. When a wallet company is breached,
people check their balances at once, many of them over Tor. The explorer learns which
addresses someone is worried about, at the moment those addresses are most at risk.

Tor answers one question: who is asking. It doesn't touch the other one: what is being
asked. They are two problems, and you need an answer to both.

## What Legend changes, and what it doesn't

Legend splits each lookup between two of its nodes, run in different countries. Your
browser talks to each node directly. The first node sees only a prefix that many
addresses share. The second returns every candidate for that prefix, and your browser
picks out yours. No single node sees which address you checked.

That covers what you asked. It doesn't cover who asked. Over an ordinary connection,
both nodes see your IP address, and anyone holding both halves could match them by IP
and timing. Use Tor and that link goes too.

Someone watching your network, such as your internet provider, can see that you
contacted Legend and roughly how much data came back. They can't see which address.

So Legend doesn't replace Tor. It does the half of the job Tor was never built for.
Tor hides who you are. Legend splits what you asked, so no single server holds the
question.

---

## Before this section can publish

These are checks, not copy. Each claim above must be true of the live service.

1. **Oblivious fetch is verified.** "The second returns every candidate for that prefix,
   and your browser picks out yours" is only true if stage 2 fetches the whole candidate
   set, not the target row (`legend-threat-model.md` §3.1). If it fetches the row, the
   split is cosmetic and this section must not run.
2. **Two nodes, different countries.** Confirm per query that the two selected nodes are
   always in different jurisdictions (`legend-scope.md` § Node topology).
3. **Tor Browser circuit behaviour.** "The same route for minutes at a time" rests on Tor
   Browser's per-site circuit isolation. Cite the Tor Project's current documentation and
   keep the wording no stronger than it supports.
4. **Copy rules pass** (`legend-ux-language.md` §1): no "anonymous", no PIR claim, no
   exclamation marks, IP privacy and query privacy kept apart, no "no logs" claim here.
   The section deliberately makes no log claim. If one is added, it needs the structural
   qualifier and the forward-only caveat from `legend-threat-model.md` §2.2.
5. **Anchor for the modal link.** The heading "But I use Tor" must keep a stable anchor
   (`#but-i-use-tor`); the privacy explainer modal links to it.
