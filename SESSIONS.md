# SESSIONS.md — refueler-legend
*Rolling log — last 3–4 sessions only. Archive older entries to `SESSIONS-ARCHIVE.md`.*
*Session naming: Multi-[n] for planning. Legend-[n] for build. UC-[n] Opus for use-case scoping.*

---
## Session N1-Publish · 22 Dec 2026

**Phase:** Publishing. No Legend code. **Status:** Complete. **N1 is live:**
`https://refueler.io/notes/what-your-block-explorer-knows-about-you/` (refueler.io `508cd5b`, `0bcb1ae`).

- Built from draft 13, wording unchanged except two things: the N2 line is left out, and Rajesh reworded the standfirst
  ("Which Bitcoin addresses you watch and when, doesn't have to be"). The draft file has the new standfirst.
- `notes.css` now has `key-card`, `shimmer`, `note-list`, `stack-table` (stacks on phones), `stack-legend`, `fn-ref` and
  `fn-list`. Ready for N2.
- The index card, `latest.json` and the sitemap follow from a note's front matter. No `honest_metadata.json` exists in
  refueler.io, though the articles lists mention one.
- **Share download card pinned (Rajesh):** `latest.json` shows the one note marked `shareCard: true`, now "Why client files
  don't belong in an inbox", not the newest. To change it, move that line. None or two stops the build.
- Checked live: page, both anchors, styles, index card, sitemap. All six source links open (Fieldfisher in a browser only).

**When N2 publishes: put the N2 line back in N1.** It goes in N1's page after the card, before "Research, going back to
1995". The draft still has it: "The next piece looks at lookups from a firm's side:" plus the link to
`/notes/checking-client-bitcoin-what-your-firm-tells-the-server/`.

**Next:** N2: clear its open publish checks (at its foot), then publish the same way.
**Carry-forward:** bold text inside notes doesn't look bold, because the site loads only the light weight of the article font.

---
## Session N1–N2 rework · 19 Dec 2026

**Phase:** Articles only. No Legend code. **Status:** N1 draft 10 and N2 draft 7 written; neither published.

- **Plan (Rajesh):** N1 and N2 publish by Christmas, one at a time, N1 first. N3 has no date. This replaces the article
  dates in the queue below.
- **N1:** ends on a card: a company could be ordered to record lookups and say nothing. UK and US law read on the
  official and Cornell pages.
- **N2:** now for accountants and estate solicitors whose clients hold their own keys. New: HMRC's letter, wallet apps,
  several wallets per client, what it means for the clients, and what the ICAEW and the Law Society do and don't say.
- **Naming (Rajesh):** Chainalysis and WalletExplorer.com are named in N2's main text, with sources. Six UK firms are
  named as examples from the public IP register.
- `previews/serve.py`: a line starting `>` in a draft shows as a card.

**Next:** clear N1's publish checks (listed at its foot), port the card, shimmer and list spacing to refueler.io's
`notes.css`, publish N1. Then the same for N2.

---
## Session L3 · 18 Dec 2026 (brought forward from Tue 22 Dec)

**Phase:** Build: the private lookup demo, in `refueler.io`. No Legend code. **Status:** Complete, not committed.

- Page: `refueler.io/src/labs/private-lookup/` → `/labs/private-lookup/`. Marked noindex and linked from nowhere
  until L8. Preview: launch config `notes-preview`, then `localhost:4174/labs/private-lookup/`.
- Three stages: an ordinary lookup; hiding in a group, where three lookups give away a made-up wallet; two servers.
  Then what it doesn't hide, and how a real one differs.
- **Draft 2, same day (Rajesh's review), for newcomers:** new title; lists of shortened `bc1…` addresses instead of
  numbered squares; stage 3 is one table with ticks and plain totals, so the answer is a subtraction anyone can check;
  "compare notes" is a line of text, not a button; new "Are the other addresses just decoys?" answer. The group-row
  fix moved from a switch to one line under "How a real one differs".
- Seven tests (`npm test`, new CI step): a hand-worked known answer, every mask and row on a small table, fresh
  randomness per lookup, the data. In the browser: 80 stage 3 lookups right; Carbon, Paper and
  phone width checked. A security header blocks every outside connection from the page's scripts.
- **It can be upgraded.** A server is anything with `ask(request)`; a real one replaces the simulation without
  touching the maths or the page.
- **N3 beats it supports:** the two-server trick, the one assumption, one-server PIR, enclaves, the BitcoinPIR
  credit, Legend as research, what it doesn't hide. Freshness isn't shown: N3 must say it.
- A costed plan for testing past the toy is in the private notes (`Legend-Enclave-test-plan-2026-12.md`). Nothing
  bought, no account opened.

- **Draft 3, same day:** stage 3 shows the balances each server adds, so the totals can be checked by eye, with a
  "How you get the answer" card beside it and a button that copies the bare balance without the address. New: what the
  coin flip is; tampering with the page as a stated limit; what not to do with the address next; our 0.06 s laptop scan.
- **Draft 4, same day:** stage 1 shows four addresses; satoshis explained once; a Research chip; a three-card recap
  ("What the server learned"); a new ending, "Where this has got to", naming what is still to prove.
  Committed in refueler.io on branch `private-lookup-demo`: not merged, not pushed.
- **Draft 5, same day (committed on the same branch):** stage 2 now says what a wallet is and why several lookups
  are needed, names the eight wallets by kind (with a note that the names are ours), and warns that mixing wallets in
  one sitting is itself a hint. Trimmed throughout. Business, shared and virtual wallets go to N2: beat added to
  `legend-articles-list.md`, draft 4 not changed.
- **Hardware keys (Nitrokey), proposals, nothing locked:** not for the coin flips (the browser's random numbers are
  already sound, and a tampered page reads the address anyway). Not as a login: no accounts is locked, and an account
  would tie every lookup to one person. Worth designing: a key that unlocks reports saved and encrypted on the
  client's own device (the Locke pattern in BRIDGE); proof of control by BIP-322 (already v2); signing our releases, so
  a visitor can check the page (BRIDGE, Served code, item 6).
- **Reports instead of copying:** build the report in the browser and save it as a file, so nothing is pasted and no
  server sees it. Already the plan for v2 and v3 outputs; a plain spreadsheet export may be worth bringing forward.
- **Two-server test, same day, passed.** The demo's maths against two separate local programs: 23,000 lookups, none
  wrong. One server's log did no better than blind guessing (4.08% and 4.21% against 4.17%); both logs together gave the
  address every time. Code and results are in the private notes. One Mac, one operator: not a speed or independence result.
- **Regtest, same day, passed** (three clean runs, after a first run that failed the wallet-total mark and led to a
  test fix). Two Bitcoin Core 32.1 nodes on a private network, each feeding its own server, rows as groups of
  addresses: 32,708 balances checked against the node over the four runs, none wrong, through new blocks, spends and
  three undone blocks. First evidence for in-place, per-block freshness, at tiny size only.
- **Design rule from regtest:** every answer names its block, and the client refuses if the two differ. With servers one
  block apart, over a third of balances would have been wrong. Every balance and report says "as of block N", with the
  date: now in `legend-scope.md`, Refined findings 6.
- **Design rules from the two-server test:** answers must be a fixed size, since length shows through encryption; a real one needs a
  check on answers, because a lying server went unnoticed; browser headers help two servers line up their logs.
- **After L4: plan a real-data test** (Rajesh, 18 Dec). The real set of balances kept right as live blocks arrive, and
  whether three address groups can name a wallet. Planning only. The toy tests above check our own working; they prove
  nothing new.
- BitcoinPIR repo rechecked: nothing pushed since 15 Dec, so L2's reading stands.

**Carry-forward:**
- Cost per lookup stays off the page until the server-speed test: the laptop figure says nothing reliable about a server.
- For the real design: whoever serves the page could send a version that reads the address. Publish the code and a way
  to check the page received. Accountants also need the balance on a date and the payments behind it, asked privately.
- N3: borrow the decoys answer. "Adding noise" is the wrong picture: with decoys your address is always on the list.
- Rajesh: read the demo; decide whether test steps 1 to 5 count as research under the B9 build rule.
- L8: remove the demo's noindex, add it to the sitemap list, link it from N3.
- L4 prompt written: `l4-finish-n1-prompt.md`. Progress board refreshed.

---
## Session L2 · 18 Dec 2026 (brought forward from Mon 21 Dec)

**Phase:** PIR or enclaves: the BitcoinPIR decision. Thinking only. Written on Sonnet 5.5, then read and corrected on Opus 5.5
the same day, with a first benchmark (a throwaway timing script, no Legend code).
**Status:** Complete. **A recommendation, not locked.** No locked decision changed.

**Recommendation** (`legend-scope.md` v1.11 → Open evaluation — BitcoinPIR):
- Build toward **two-server DPF-PIR on the address → balance/UTXO path, second server run by an
  independent operator.** Then **one-server PIR (OnionPIR first)** as v2, which removes the second-operator
  dependency. **Enclaves: an optional second layer on each server, not the guarantee.** The role split stays
  only for paths PIR does not cover, with its own claim ("two servers that see your IP can join the halves").
- Sequence with no drop in privacy: two Legend-run DPF servers first, then the partner takes one ("unless the
  two operators collude"). **This only holds if each table row is a bucket of about 800 addresses** (see below).
- Why not an enclave as the guarantee: it moves trust to the chip maker, the cloud (AWS, a US provider:
  conflicts with the locked node rule) and whoever signs upgrades; the one hosted option read is a public
  beta whose terms bar EU and UK personal data. The enclave idea's real win stands: two servers, not 3–5.
- Two-server DPF has one weakness the notes had not stated: both operators retaining request shares plus a
  later joint order reveals past queries (their bucket, with bucket rows). The enclave layer is the control, which is why it stays listed.
- New shared assumptions written down: the client page can be swapped by a compelled host; a compelled Legend
  operator holding 3-of-4 shares could sign a manifest pointing at its own "second server" (the partner's key
  must be pinned and must co-sign its entry).

**Corrected by the Opus read (same day):**
- **Error fixed:** the first draft called step 1 "no weaker than the role split". With one address per row it
  was weaker: both servers read together gave the exact address, where the role split gives a bucket. Bucket
  rows fix it.
- **Error fixed:** it also said upstream publishes no performance figures. It does: OnionPIR takes 26.9 s and
  311 CPU-seconds per 60-address batch, about 50 times DPF. That confirms OnionPIR as v2, not free tier.
- **New finding, role split:** one curious node can often name a whole wallet from three or more buckets seen
  from one IP. Worst for the breach check. This strengthens the case for PIR in v1.
- **New rules:** nothing non-private loads by itself after a private lookup; a failed integrity check must look
  the same on the wire as a good one; two fixed request sizes (1 or 50).
- **First benchmark** (laptop, scan only, 3.6 GB): 0.06 s for one address, 1.2 s for 50. Server hardware untested.

**Topology:** query privacy no longer depends on node count. A–D keep FROST, canary, the Esplora path for
non-PIR queries and Legend's DPF servers; D stays warm standby; **E has no query job**, only FROST
continuity (keep, provision last, review in January). The partner's server is not one of A–E and holds no share.

**Upstream facts checked 18 Dec** (full list in the scope section): one fixed snapshot (block 976,083), no
update built yet for the current format; both its DPF servers appear to be run by one project. Still
`[verify]`: AMD SEV-SNP at our providers, Nitro's root-of-trust page and side-channel position.

**Outputs elsewhere (private, `refueler-share-private/strategy/docs/`, uncommitted):** the ask to the second
operator, drafted, not sent (the "ask-draft" file beside the partner notes); notes updated with the L2 outcome and a
pricing log. **Pricing: log only**; goes to the January session, with one new cost fact: a PIR query scans the
whole table, so free unlimited costs more per query than an indexed read.

**Housekeeping:** L1 entries tidied. The contact is now "Collab Contact" throughout. At Rajesh's
request, two lines in `legend-scope.md` comparing Legend with a named explorer were cut back. Several lines in
`legend-articles-list.md` still say what named explorers log: see carry-forward.

**Carry-forward:**
- Rajesh: edit and send the ask. Decide whether to rewrite history for the L1 lines.
- L3 prompt written: `l3-pir-demo-prompt.md`.
- `legend-threat-model.md` §2.1 and §3.1 need the wallet-matching finding added when the design is locked.
- Before any claim is printed: the six conditions in the scope section (freshness, benchmarks, partner-down
  state, non-PIR path claims, encryption rule, IPA question widened to a partner abroad).
- N3's VPN-pairing `[verify]` is cleared for Obscura/Mullvad as *Obscura's own description* (18 Dec).
- Legend-Claims-1 (L7) should also fix the explorer-log claims in `legend-articles-list.md` and README line 62.
- Progress board refreshed.

---
## Session L5 · 17 Dec 2026 (brought forward from Sun 27 Dec)

**Phase:** Draft N2. Ad hoc, non-coding. **Status:** Complete. No locked decision changed.

- N2 written to draft 4 with Rajesh: `drafts/n2-checking-client-bitcoin-what-your-firm-tells-the-server.md`,
  preview `localhost:4174/preview/n2/`. Written as "I" (Rajesh alone). Ends on five questions for the
  firm's IT team plus one line to support@refueler.io; no sales ending.
- SRA checked: only the Risk Outlook report (2 Feb 2023) covers crypto (AML, client money, advising);
  nothing on how firms look up client holdings, and **no estates mandate**. Article 22 in
  `legend-articles-list.md` and `legend-enterprise-pricing.md` say otherwise: fix before reuse.
- Rajesh's call: the 2021 Italian case (an analytics company's explorer passing searchers' IP leads to
  police) goes in N2 unnamed; its footnote names WalletExplorer and Chainalysis.
- No UK or US case found where a government asked an explorer for lookup records.
- Two Desktop notes stored in `refueler-share-private/strategy/docs/` (not committed there):
  `Legend-ArticleA-research-notes-2026-09.md` (Norwich Pharmacal, Law Commission information order,
  Share × Pass probate idea) and a prospect briefing (written without web access; every figure
  unchecked; name kept out of this public repo). Both carry Legend claims that fail v1 rules: Legend-Claims-1 before reuse.

**Carry-forward:** N2's 14 publish checks at its foot (L7/L8). N1's close still says "forty" (L4).

---
## Session Multi-18 (L1) · 17 Dec 2026

> **Later the same day:** N1 drafted to draft 8 with Rajesh (problem only, plain English, Legend not named;
> opening line revised: a lookup shows what is watched, not owned). Drafts now preview at
> `python3 previews/serve.py` → `localhost:4174/preview/<key>/`, in refueler.io's note template.
> A published retention policy differs from what a partner contact said: details in the private notes.

**Phase:** Take stock + pre-launch publishing plan. Ad hoc, non-coding. Run in the same session as
the Legend progress board (private artifact, "Legend Progress Board").
**Status:** Complete. Publishing rule changed (founder decision). No locked product decision changed.

### Where Legend stands (17 Dec)

- Planning: UC-1–7 locked, UC-8 retired, UC-9 parked. Threat model, design spec, node plan,
  economics, Enterprise pricing and incident protocol written. 16 articles scoped, 0 published;
  only Article 14's Tor section drafted.
- Build: none. The Phase 1 "by December" queue below has slipped with B9: Share's B9-3 is designed
  but not built, and Share's beta is not before Feb 2027. Realistic Legend-6 start: spring 2027.

### Decisions (Rajesh, 17 Dec)

1. **Pre-launch rule:** problem and research articles may publish before Legend is live; Legend
   appears only as research, never in the present tense. Rule text in `legend-articles-list.md`.
2. **PIR demo:** a toy two-server XOR PIR page in `refueler-io`, not Legend code. The B9 build gate
   stands.
3. **Enclaves:** a second layer on each server, not the privacy guarantee. Settled properly at L2.
4. **Pricing:** a paid-tier idea raised by a possible second operator (figure in the private notes); a
   January pricing session weighs it against free unlimited (locked) and £50/month (BRIDGE v8.2).
5. **Second operator:** an established explorer operator running one of two PIR servers is the
   preferred shape (two companies, each seeing half). Partner notes are kept in the private repo
   (`refueler-share-private/strategy/docs/`), not here.

### Article changes (`legend-articles-list.md` v1.5 → v1.6)

- New pre-launch series: **N1** (what a block explorer learns; Article 14's slug and opening
  line), **N2** (Articles A + 21 merged; the professional's leak), **N3** (PIR explained around
  the demo; the explainer half of Article 20).
- Article A's Mempool-named slug retired; no article names one explorer as the problem, and none
  claims what any explorer logs.
- Article 14 split: problem half = N1 now; launch half later. Article 20's "world first" retired
  (BitcoinPIR runs a public demo).

### Queue to 31 Dec (L-sessions)

| # | Date | Session | Kind |
|---|------|---------|------|
| L2 | Mon 21 Dec | PIR or enclaves: the BitcoinPIR decision session brought forward (thinking only). Load `CLAUDE.md`, `SESSIONS.md`, `legend-scope.md` (Open evaluation — BitcoinPIR), `legend-threat-model.md`, and the private partner notes. Output: open evaluation updated; does the 5-node topology keep a job beyond FROST + canary; the written ask to the second operator | Opus |
| L3 | Tue 22 Dec | PIR demo in `refueler-io`: two-server XOR PIR, WebCrypto masks, known-answer tests | Build |
| L4 | Wed 23 Dec | Finish N1: draft 8 written 17 Dec (`drafts/n1-…`); clear its publish checks, port shimmer + list CSS to refueler.io | Writing |
| L5 | Sun 27 Dec | Draft N2 (verify SRA guidance first) | Writing |
| L6 | Mon 28 Dec | Draft N3 around the demo | Writing |
| L7 | Tue 29 Dec | Legend-Claims-1 for N1–N3 + the Labs card line (15 Dec flag) | Opus |
| L8 | Wed 30 Dec | Publish N1–N3 + demo on `refueler.io/notes/`; refresh the board | Build |

### Carry-forward

- January: pricing session; CryptoRoadmap block (L2 may move PIR's part forward); Article B.
- Articles-Merge-1 done here (A + 21 → N2; 14 split). Still to check later: 18 with the BlackIce
  send-side story.
- Every L-session refreshes the Legend progress board at its end.

---
## Session Multi-17 · 6 Oct 2026

**Phase:** Discussion — BitcoinPIR evaluation (seen on Cashu dev call)
**Status:** Logged for a post-B9 thinking session. No locked decision changed.

### Key points

- **BitcoinPIR** (bitcoinpir.org · Apache-2.0/MIT) — private UTXO lookups via DPF-PIR (2-server),
  HarmonyPIR, OnionPIR (1-server) and SEV-SNP ORAM. Browser WASM client, no gateway.
- **Correction:** it does not give "cryptographic proof of no address logs". DPF makes logs
  useless (neither server learns the address) assuming the two servers don't collude.
  Its SEV-SNP attestation proves which binary runs and where the database came from, not
  that nothing is logged. Upstream currently runs both servers under one operator.
- **Correction:** PIR is not a faster lookup. RAM residency makes the full-database scan per
  query practical; an indexed Esplora read is still faster. Positioning: private at a small
  speed cost.
- **Founder direction:** no drop in privacy level at any step.

### Logged for post-B9 (detail in `legend-scope.md` → Open evaluation — BitcoinPIR)

1. DPF-PIR replaces the role split on the address → balance/UTXO path.
2. Two-operator, two-jurisdiction pairing: Legend runs one DPF server; an independent
   operator in another jurisdiction runs the other.
3. OnionPIR as the v2 single-server PIR candidate (instead of building Spiral); also HarmonyPIR
   for repeat users and ARC credentials for Enterprise rate limiting.

### Files changed

- `legend-scope.md` — v1.10, new "Open evaluation — BitcoinPIR" section (not locked)
- `SESSIONS.md` — this entry

### Carry-forward

- **BitcoinPIR decision session (Multi, after B9):** load `CLAUDE.md` + `SESSIONS.md` +
  `legend-scope.md` + `legend-threat-model.md` + `legend-economics.md`. Inputs: founder research
  on the project; DPF/HarmonyPIR benchmark on AX52-class hardware; upstream snapshot freshness;
  Merkle item-count leak status; operator conversations.
- Ties into: two-operator milestone, FROST independent-operator proposal (26 Sep), Legend-Claims-1.

---
## Cross-repo note · 26 Sep 2026 — lessons from Share-Cred-Opus-1 (no Legend code or spec changed)

**Source:** refueler-share security week (Share-Cred-Opus-1, 25–26 Sep 2026). Read-only review of this repo's `CLAUDE.md`, `legend-threat-model.md` and `legend-design-spec.md`.

### Credential lessons (Legend uses "the same blind-signature infrastructure as Share")

1. **Verify the blind signature for real.** Share's credential check turned out to be structural only (point-on-curve + public key match; `k·hash_to_curve(secret) == C` never checked). Legend must send the standard Cashu proof `{id, secret, C}` and verify it. Use reviewed Cashu code (cashu-ts, or a CDK mint — CDK 0.18.1 implements NUT-07/11/12/20/21/22/25), never hand-rolled BDHKE. Pin against NUT-00 test vectors.
2. **DLEQ (NUT-12) is an anti-tagging defence and matters more for Legend than for Share.** Legend's mint runs on the same nodes that answer queries. A compelled mint could sign each user under a different key and link their queries. DLEQ lets the browser prove its signature used the one published keyset. Mint uses NUT-12's deterministic nonce (reuse leaks the key). Add to CryptoRoadmap-1.
3. **Batch size leaks (Adversarial-1 §3.2).** Fix with fixed-size credential bundles pre-fetched ahead of need, not issuance sized to the batch.

### Operators

- Current topology = one operator across five providers. That gives provider/MLAT independence, not operator independence. Adversarial-1's central finding (IPA Part 3 prospective logging; the 3-of-4 canary does not signal single-operator compulsion) is fixed only by **independent operators**.
- Proposal for the two-operator milestone: independent operators hold **FROST shares**, not just hardware, so a compelled operator's silence becomes visible.
- Incentive model: flat-fee operator contracts funded by Enterprise revenue (~€135/node/month at the €673 estimate + margin). Per-query payments don't fit — the free tier is locked unlimited.
- Candidates: privacy-aligned hosts and wallet makers ("your customers' panic checks don't leak through us"). Test at btc++ Berlin, 1–3 Oct.

### Pitch wording (v1-honest)

> "When the next wallet company's customer list leaks, frightened bitcoiners rush to check their balances — and every public explorer they use logs the address and the IP. Legend splits your lookup across servers in five countries, so no single server learns which address you checked. Use Tor and they can't tell who you are either."

"None of them can tell" waits for v2 (OHTTP + PIR). Don't name a wallet vendor with "hack" unless the incident is documented.

### Carry-forward

- **Legend-Claims-1 (new, before Legend-6):** sync `legend-design-spec.md` + `legend-copy-index.md` against `legend-threat-model.md`. The review (26 Sep) found live-copy claims that predate or ignore Adversarial-1: "No logs. No tracking." without the structural qualifier; "cannot be linked across sessions" (IP links them); "PIR progress" and "node 1 of 4…4 of 4" (v1 is a two-node role split, not PIR); no in-product Tor notice; batch flow has no size/timing mitigation; canary section counts are inconsistent (three vs four blocks, per-node blocks vs one threshold signature) and imply single-operator compulsion would show; "queries remaining (free)" contradicts unlimited; fiat-at-time-of-transaction must be priced from node-side data, not a third-party price API (that would leak which transactions you viewed).
- **Labs card copy — fix in `refueler-io` (flagged 15 Dec 2026):** Legend now sits on `refueler.io/labs/` (RESEARCH badge); the homepage Labs panel says "private Bitcoin lookups" (fine). The Labs card line "A Bitcoin block explorer that doesn't record what you look up." breaks the copy rules (`legend-ux-language.md` §1): a no-logs claim with no structural qualifier, forward-only per `legend-threat-model.md` §2.2, and present tense for an unbuilt service. Replace with: "A Bitcoin block explorer that splits each lookup between servers, so none of them sees which address you checked." The panel "Block explorers are surveillance tools. Legend is the alternative." is fine. Include in Legend-Claims-1.
- **Whispering Gallery pitch story (15 Dec 2026):** `drafts/whispering-gallery-pitch.md`: current text, story-to-Legend mapping, locked decisions, facts checked, artwork ideas, open threads (image, possible sub-plot). Read it before any work on the story.
- **Articles-Merge-1 (Xmas reading, Rajesh):** read the article drafts and scopes in `legend-articles-list.md` + `drafts/`, and look for merges given the last 2–3 months in the space (14 Dec: 16 merged into 14). Candidates to check: A into 14 (both are the explorer-leak argument, A for professionals), 21 into A (family office), 18 with the BlackIce send-side story (FROST multisig paying silent payments, btc++ Seoul, Nov 2026). Keep every claim v1-honest (`legend-threat-model.md`).
- Credential items 1–3 → CryptoRoadmap-1 + Legend mint design.
- Independent-operator FROST proposal → two-operator milestone planning.

---
## Session Multi-16 · 27 Aug 2026

**Phase:** Use case scoping — UC-8 The UTXO Lottery (Opus session) → immediate retirement
**Status:** Complete. UC-8 retired. No files added. Three files patched.

### Key decisions

- **UC-8 retired in session.** The UTXO Lottery use case was scoped and retired on the
  same call. Two grounds: (1) outside Legend's mission scope — a lottery-verification
  surface muddies the "privacy-first block explorer for Bitcoin owners" positioning and
  is inconsistent with the product's identity; (2) the surface could not ship without a
  UK Gambling Act 2005 solicitor gate, which confirms it belongs elsewhere.

- **Cryptographic kernel noted, not lost.** Block-hash entropy as a manipulable-but-bounded
  beacon; value-weighted (per-sat) Sybil-resistant eligibility; forward-from-declared-receipt
  lineage. These may surface in a CryptoRoadmap session or Article 15 as primitive discussions,
  not product features.

- **Article UC-8 retired.** No slug. No draft. No carry-forward.

- **Whirlpool figure remained unconfirmed.** 5,651 BTC / 86,844 UTXOs not verified. Left
  out of all output. Coordinator seized April 2024 — "legacy set" not "capacity" is the
  correct framing if the figure ever surfaces elsewhere.

- **UC-9 parked, not cancelled.** Fully scoped (UC-9 Opus · 23 Aug 2026). Awaiting FROST
  ceremony — which itself awaits provider confirmation and the two-operator milestone. No
  timeline pressure; the spec is complete and will hold.

- **Recipient-View family confirmed at four members.** No fifth member added. Lender View ·
  Watch Recipient View · Civic Treasury View · Federation Settlement View.

### Files changed

- `legend-use-cases-2.md` — UC-8 scenario block replaced with retirement notice
- `legend-articles-list.md` — UC-8 article entry replaced with retirement notice; publishing-sequence row struck; closing note updated
- `SESSIONS.md` — this entry

### Carry-forward

- **UC-9 parked pending FROST ceremony.** Load `CLAUDE.md` + `SESSIONS.md` + `legend-use-cases-2.md`
  when FROST ceremony is complete and the two-operator milestone is approaching.
- **All prior carry-forwards remain open:** Legend-6 build; Opus-C solicitor (IPA 2016 + insolvency
  — gambling-law question now moot); FROST ceremony (after provider quotes + provider selection
  finalised); two-operator milestone; stale figures in `legend-economics.md`,
  `legend-enterprise-pricing.md`, `legend-node-plan.md` header; Share × Legend v2 planning session;
  ⚠ fifth-consumer flag on optional signed civic attestation (parked v2 decision, UC-5).
- **Recipient-View family — four consumers.** Substrate changes check against all four.
- **Fee Context Layer = conditional display layer class.** Future network-state features
  check against this class before speccing as a mode.
- **Denomination rule: five contextual rules.** Any new denomination default checks against
  all five before a sixth is added.
- **Provenance-agnosticism rule now has a temporal dimension** — UC-7 extension. Covers
  fee history, settlement cadence, and any future historical-pattern display.
- **Pending file fixes still open** — see userMemories for full list.

---

## Session Multi-15 · 26 Aug 2026

**Phase:** Use case scoping — UC-7 The Block War (Opus session)
**Status:** Complete. Fee Context Layer locked. Affordability register locked. Fifth contextual denomination rule (USD-first for network costs) locked. Article UC-7 outline locked. Eight questions answered. Five files patched.

### Key decisions

- **No new mode** — confirmed. The Fee Context Layer is a conditional display layer, not a mode. Architectural sibling to the N-1/N-2 degraded-mode banner (network-state-triggered), not to the Recipient-View family. Future network-state features check against this class.

- **Fee Context Layer locked** — two fidelities:
  - *Network-context* (no address queried): percentile sentence + comparable-spike history. Text only. No chart.
  - *Personalised* (address queried): human-cost calculator + per-UTXO economic-dust flags, computed in-browser against the already-returned UTXO set. No additional server query; no address leaves the browser.
  Trigger: current fee rate > 90th percentile of trailing-12-month daily-median fee rate. Collapsible; not non-dismissible (distinct from the privacy banner). Active register governs composition.

- **Fee-rate history index locked as v1 build prerequisite** — percentile claim and comparable-spike history require a 12-month per-block fee-rate record precomputed at ingestion. Directly analogous to the SP tweak index. Without it, Fee Context Layer cannot ship.

- **Affordability register locked** — sibling to the bereavement register under the Distress context. *Distress Mode is not inherently bereavement.* Two registers now sit under Distress Mode: bereavement (UC-1, Bradford) and affordability (UC-7, Lagos). Both are distress; neither is the other.

- **Fifth contextual denomination rule locked** — network-cost figures are USD-first, regardless of the active holding denomination. A fee is a cost, not a holding. USD is the global network-cost reference. GBP is a UK-parochial default that fails a Lagos user and anyone outside the UK. The unifying principle (denomination follows the reader's relationship to the holding or cost) now has five applications.

- **Non-forecast discipline locked** — temporal extension of the UC-6 provenance-agnosticism rule. Legend states comparable-spike history as fact; it never forecasts when the current spike will clear. Cause-attribution ("nation-state attack", "miner coordination") is permanently out of scope at v1/v2; descriptive anomaly heuristics at v3 only, stated explicitly as such.

- **Wallet-line boundary logged** — Legend prices a hypothetical consolidation from the user's own returned UTXO set; never constructs, signs, or broadcasts. Pricing a hypothetical is not wallet behaviour.

- **Economic-dust flag locked** — new sibling to the UTXO consolidation advisor. Per-UTXO, tertiary, below the UTXO table. Same no-recommendation, factual treatment.

- **Lightning note (v1)** — factual on-chain note only: address has appeared in Lightning channel transactions. No capability inference. V2 extends to "you may have off-chain options" framing with honest scope.

- **Article UC-7 ("Who Gets Priced Out") outline locked** — opening line and closing line locked. Full beats logged.

### Files changed

- `legend-ux-language.md` v1.4 → v1.5 — Affordability register added (§1); temporal extension of provenance-agnosticism rule added (§1); §4 extended with fifth contextual denomination rule (USD-first for network costs) and updated unifying principle; bereavement register note clarifying Distress Mode ≠ bereavement
- `legend-copy-index.md` v1.0 → v1.1 — §6 new honest-scope statement (non-forecast / no-diagnosis, locked UC-7); §8 denomination rule note extended (fifth rule); 10 new locked strings appended (UC-7)
- `legend-scope.md` v1.8 → v1.9 — Fee-rate history index added as v1 build prerequisite; Fee Context Layer added to professional use cases (v1); mempool-anomaly cause detection added (v3, descriptive only); v1 query scope note amended (basic fee display → Fee Context Layer); Distress Mode note updated (two registers); version summary table: new Fee Context Layer row, fee-rate history index row, denomination toggle row updated; permanent out-of-scope table: fee-spike cause attribution added; v2: UTXO consolidation cost projection and Lightning framing added
- `legend-articles-list.md` v1.4 → v1.5 — UC-7 provisional stub replaced with full outline; publishing sequence table UC-7 dependency updated to Fee Context Layer (v1)
- `SESSIONS.md` — this entry

### Carry-forward

- **UC-8 next** — The UTXO Lottery (single scenario + cryptographic design session). Load: `CLAUDE.md` + `SESSIONS.md` + `legend-use-cases-2.md` + `legend-scope.md`.
- **Recipient-View family — four consumers.** Changes to the substrate must be checked against all four: Lender View · Watch Recipient View · Civic Treasury View · Federation Settlement View.
- **Fee Context Layer = new layer class.** Future network-state conditional display features check against this class before speccing as a mode.
- **Provenance-agnosticism rule now has a temporal dimension** — check future features that involve historical pattern display (fee history, settlement cadence) against the no-forecast extension.
- **⚠ Fee-rate history index = v1 data prerequisite** — must be built before Fee Context Layer ships. Flag at Legend-6+ build planning alongside SP tweak index.
- **Denomination rule update** — §4 and §8 now have five contextual rules. Any future context that introduces a new denomination default must be checked against all five before adding a sixth.
- **All prior carry-forwards remain open** — Legend-6 build; Opus-C solicitor (IPA + insolvency); FROST ceremony; provider quote replies; two-operator milestone; stale figures in `legend-economics.md`, `legend-enterprise-pricing.md`, `legend-node-plan.md` header; Share × Legend v2 planning session; ⚠ fifth-consumer flag on optional signed civic attestation (parked v2 decision).

---

## Session Multi-14 · 26 Aug 2026

**Phase:** Use case scoping — UC-5 The Florentine District + UC-6 The Hanseatic Federation (paired Opus session)
**Status:** Complete. Civic Treasury View and Federation Settlement View locked. Three architectural decisions resolved. Two article outlines locked. Fourth contextual denomination rule locked. Provenance-agnosticism rule locked. Five files patched.

### Completed

- **Three forks resolved before speccing:**
  1. Civic Treasury View is a new member of the Recipient-View family (sibling to Lender,
     Watch Recipient, and Federation Settlement Views) — not a Watch Recipient View variant.
     Load-bearing element differs: UC-4 = movement status (stillness); UC-5 = outflow pattern
     over time (consistency). Different questions; distinct surfaces on the same substrate.
  2. BTC-first denomination for declared institutional reserves — fourth contextual rule,
     extends rather than contradicts the unifying principle. Locked UC-5 Opus.
  3. Provenance-agnosticism rule locked — Legend describes cadence, never asserts provenance.
     Generalises the "Activity detected" / "Compromised" decision. Forbidden: asserting a UTXO
     represents a Fedimint settlement unless the address is *declared* by the federation.

- **Civic Treasury View locked** — read surface, v1. Recipient-View family member. Sibling to
  Lender View, Watch Recipient View, Federation Settlement View. Load-bearing element: activity
  summary (outflow/inflow count + monthly aggregate panel). One genuinely new v1 build component:
  the monthly aggregate panel (Month · Inflows · Outflows · Net). All other components reuse
  existing substrate. Publisher context (identity caveat) is the first element after the header —
  non-omittable. Declared-not-exhaustive footer is the load-bearing copy discipline. BTC-first.
  Full spec in `legend-ui-modes.md`.

- **Civic Treasury Mode locked** — v2, Legend's third explicitly-invoked mode. Specifies the
  parked "public-body transparency module" from `legend-scope.md`. Entry CTA: `Publish a treasury
  view →`. Same URL-fragment mechanism as UC-3/UC-4. Actions: `Copy treasury-view link` +
  `Download monthly summary`. ⚠ Optional signed civic attestation parked as v2 decision item
  (would be fifth artefact consumer — field-format check across all four required first).

- **Recipient-View family finalised (four members):**
  Lender View (UC-3) · Watch Recipient View (UC-4) · Civic Treasury View (UC-5) · Federation
  Settlement View (UC-6). One substrate; four load-bearing elements. Changes to substrate check
  against all four.

- **Civic transparency register locked** — sibling to bereavement, stewardship, verification/
  disclosure, and institutional registers. Guards two failure modes: (a) observer reads a
  voluntary, partial, self-declared disclosure as a complete institutional audit; (b) observer
  reads Legend's rendering as an identity endorsement. Never: "audit", "certified", "official",
  "verified organisation". Never: "outflows are invisible" (only recipients are unlinkable).

- **Provenance-agnosticism rule locked** — generalises the batch-result decision to all heuristic
  display enhancements. Assertive provenance (e.g. "this is a Fedimint settlement") permitted only
  when the address is *declared* by the party described. Undeclared address: descriptive + conditional
  only. Keeps settlement-pattern detection on the holder's side of the third-party-analytics line.

- **Federation Settlement View locked** — variant of Civic Treasury View. Load-bearing element:
  settlement cadence (most recent first). Two modes: (a) declared — assertive; header, publisher
  context, cadence, declared absence note, full substrate; (b) undeclared — settlement-pattern
  display enhancement on standard result + conditional absence note only; no provenance assertion.
  Full spec in `legend-ui-modes.md`.

- **Fourth contextual denomination rule locked** — Civic Treasury View / Federation Settlement View:
  BTC-first. Declared institutional reserve states itself in BTC. Sats secondary; fiat-at-time
  via toggle. Updated in `legend-ux-language.md` §1 and §4, `legend-copy-index.md` §8, `legend-scope.md`.

- **Two article outlines locked** — "The Florentine Protocol" and "The Hanseatic Protocol."
  Both opening lines promoted from provisional to locked. Custom House (Lower Thames Street, London)
  added as historical anchor in "The Hanseatic Protocol" — the port ledger that was public but
  surveilled, versus Legend's port ledger that is readable by anyone and logged by no one.

- **Public-body transparency module cross-reference updated** — `legend-scope.md` v2 section now
  points to Civic Treasury Mode as its specification. Parked status lifted.

- **Share × Legend planning note logged** — at v2, Share may provide encrypted transport where
  Legend provides the civic treasury view. One place the two products touch without Share becoming
  a Legend dependency. Requires a dedicated planning session before v2 build on either side.
  Not baked into any current spec.

### Files changed

- `legend-ui-modes.md` — Civic Treasury View, Civic Treasury Mode, Federation Settlement View (new sections)
- `legend-ux-language.md` — civic transparency register + provenance-agnosticism rule (§1 new sections); fourth denomination rule + updated unifying principle (§4)
- `legend-copy-index.md` — denomination rule note extended (§8); civic treasury + provenance-agnosticism honest-scope statements (§6); UC-5 and UC-6 strings appended (§8)
- `legend-scope.md` — UI modes list updated; public-body module cross-reference updated; UC-5 and UC-6 version rows added (version summary table); denomination toggle row updated
- `legend-articles-list.md` — UC-5 and UC-6 full outlines replacing provisional stubs; publishing sequence table updated; closing note updated
- `SESSIONS.md` (this entry)

### Carry-forward

- **UC-7 (The Block War) next** — single scenario; human cost calculator, fee context layer,
  Lightning correlation panel. Load: `CLAUDE.md` + `SESSIONS.md` + `legend-use-cases-2.md`. ✅ Complete · 26 Aug 2026
- **Recipient-View family — four consumers.** Changes to the substrate (chrome-less, three-reads
  stillness, canary summary, verification anchor, per-address table, declared-not-exhaustive footer)
  must be checked against all four: Lender View · Watch Recipient View · Civic Treasury View ·
  Federation Settlement View.
- **⚠ Fifth-consumer flag (parked v2 decision).** Optional signed civic attestation on Civic
  Treasury Mode would be the fifth consumer of the canonical FROST-signed artefact (current four:
  UC-2/3/4/9). Field-format check across all four required before implementation. Do not implement
  without that check.
- **Share × Legend v2 integration — dedicated planning session required** before any v2 build
  begins on either side. Share provides transport; Legend provides the civic treasury view.
  Not a Legend dependency at v1 or v2 without that session.
- **Provenance-agnosticism rule** — check any future heuristic display feature (settlement pattern,
  CoinJoin detection, Fedimint recognition, etc.) against this rule before speccing.
- **All prior carry-forwards remain open** — Legend-6 build; Opus-C solicitor (IPA + insolvency);
  FROST ceremony; provider quote replies; two-operator milestone; stale figures in
  `legend-economics.md`, `legend-enterprise-pricing.md`, `legend-node-plan.md` header.

---

## Session Multi-13 · 25 Aug 2026

**Phase:** File restructure — context management before UC-5
**Status:** Complete. All five core documents split and produced. MASTER.md retired.

### Completed

- **File split plan approved and executed.** Five core documents split into nine.
  All files under 450 lines (exception: `legend-use-cases-2.md` at ~500 lines).

- **New files created:**
  - `legend-ui-modes.md` — all UI mode specs extracted from `legend-design-spec.md`
  - `legend-design-appendix.md` — post-B9 scope additions + session roadmap extracted from `legend-design-spec.md`
  - `legend-use-cases-2.md` — UC-5 through UC-9 + Opus session structure + B9 gate note + scope essay extracted from `legend-use-cases.md`
  - `legend-copy-index.md` — Sections 6–8 (honest-scope statements, degraded mode notices, locked copy index) extracted from `legend-ux-language.md`
  - `SESSIONS-ARCHIVE.md` — all session entries prior to UC-3 archived here

- **Files updated:**
  - `legend-design-spec.md` — header updated, modes and appendix extracted, cross-references updated
  - `legend-ux-language.md` — trimmed to Sections 1–5; §6–8 now in `legend-copy-index.md`; infrastructure cost updated to €673/month
  - `legend-scope.md` — carry-forward section deleted (history belongs in SESSIONS.md); stale figures removed; node table updated to reflect confirmed providers (B, D, E no longer TBD)
  - `legend-use-cases.md` — trimmed to UC-1–4 full specs; UC-5+ extracted to `legend-use-cases-2.md`; Opus session load instructions updated
  - `SESSIONS.md` — this restructure entry; pre-UC-3 sessions archived

- **MASTER.md retired.** Stale figures (three-node/2-of-3/€360) removed from circulation. Content distributed across split files. MASTER.md is no longer used as a session loader.

- **CLAUDE.md load instruction block** updated by Rajesh before session open (manual paste of new file load instructions from Multi-[n] plan). No further change required.

### Files changed

- All nine files above (new + updated)
- `SESSIONS-ARCHIVE.md` (new)

### Carry-forward

- **All prior carry-forwards remain open:** Legend-6 build; Opus-C solicitor (IPA + insolvency); FROST ceremony; provider quote replies; two-operator milestone; stale figures in `legend-economics.md`, `legend-enterprise-pricing.md`, `legend-node-plan.md` header.
- **`legend-ux-language.md` §2 infrastructure cost** — "roughly €360 a month" → "roughly €673 a month" patched in this restructure. Verify the below-the-fold body copy on the live holding page does not also carry the old figure.
- **UC-5 + UC-6 Opus next** — paired session, Florentine District + Hanseatic Federation. Load: `CLAUDE.md` + `SESSIONS.md` + `legend-use-cases-2.md` + `legend-copy-index.md`. ✅ Complete · 26 Aug 2026

---

## Session queue

### Next: UC-8 (Opus) — The UTXO Lottery

Single scenario + cryptographic design session. Merkle lineage proof, block hash
entropy, deterministic winner function. Stress-test miner manipulation economics.
Article outline: "The UTXO Lottery."
Load: `CLAUDE.md` + `SESSIONS.md` + `legend-use-cases-2.md` + `legend-scope.md`

### Phase 1 build — Legend-6 through Legend-~15 (target: December 2026)

Eleventy shell → SPA query flow → result states → batch query / breach scenario →
Silent Payments display → Article 14 → `refueler.io/legend` live.
Each session: `CLAUDE.md` + `SESSIONS.md` + `legend-design-spec.md` + one detail file.
UC Opus sessions run in parallel with build sessions — Opus thinks, Sonnet builds.

### CryptoRoadmap block — target: January 2027

*Runs after Phase 1 working explorer is live. Before any v2 build session
touches the PIR or ZK layers. Three Opus sessions + three Sonnet sessions.*

**CryptoRoadmap-1 (Opus) — Primitives audit**
Load: `CLAUDE.md`, `SESSIONS.md`, `legend-scope.md`
Cover: Ristretto255 vs secp256k1 for Legend and Share (ecosystem compatibility cost,
WebCrypto acceleration, Safari memory profile, honest performance figures — no
speculative multipliers); FROST + blind signatures against Crites-Komlo-Maller 2023
formalisation; threshold blind signatures as a combined primitive; Checklist PIR
(Henzinger et al. 2023) vs Spiral PIR 2022 for Legend's UTXO query pattern —
including the client hint payload size question which is the real adoption risk.
Output: `legend-crypto-primitives.md`

**CryptoRoadmap-2 (Opus) — Transport and scanning layer**
Load: `CLAUDE.md`, `SESSIONS.md`, `legend-node-plan.md`
Cover: Signal Sealed Sender as a query-sender-hiding model; ML-KEM-768 hybrid
against NIST FIPS 203 final spec and `ml-kem` Rust crate maturity; Double Ratchet
session initialisation latency on the Enterprise API; Fuzzy Message Detection
(Beck et al. 2021) for Silent Payments block subscription without scan key
revelation — false-positive rate at production block volume; post-quantum blind
signatures honest timeline.
Output: `legend-crypto-transport.md`

**CryptoRoadmap-3 (Opus) — ZK architecture and estate/lending use case**
Load: `CLAUDE.md`, `SESSIONS.md`, `legend-scope.md`, `legend-enterprise-pricing.md`
Cover: Bulletproofs+ (Eagen et al. 2022) vs Groth16 vs PLONK for ZK balance proofs
— proof size (solicitor emails a file), verification time (lender runs this), prover
time (client-side generation); `bellman` vs `arkworks` Rust ecosystem maturity 2026;
Camenisch-Lysyanskaya credentials for v3 Enterprise attributes; `/legend/verify`
endpoint architecture for a non-cryptographer solicitor; academic contribution
pathway and citation credibility requirements.
Output: `legend-crypto-zk.md`

**CryptoRoadmap-4 (Sonnet) — Primitives decisions**
Translates `legend-crypto-primitives.md` into version assignments and build
complexity estimates. Feeds back into `legend-scope.md` version tables.
Output: version table amendments, queued edits to `legend-scope.md`.

**CryptoRoadmap-5 (Sonnet) — Transport decisions**
Translates `legend-crypto-transport.md` into version assignments.
Output: queued edits to `legend-node-plan.md` transport section.

**CryptoRoadmap-6 (Sonnet) — ZK decisions**
Translates `legend-crypto-zk.md` into version assignments and the `/legend/verify`
build spec stub.
Output: `/legend/verify` spec stub, queued edits to `legend-scope.md`.

### Preliminary research filed (Legend-5)

The following claims from initial research are noted for CryptoRoadmap-1 calibration.
Do not treat as confirmed until the Opus session produces honest figures:

- Ristretto255 batch verification latency reduction: mechanism confirmed, multiplier
  (3–5×) is speculative — calibrate in CryptoRoadmap-1.
- Checklist PIR "controls 4 of 5 nodes" framing: overstates the guarantee for our
  three-node topology. The two-server security model needs precise mapping to three
  nodes before this claim appears anywhere.
- "secp256k1 not a natural fit for ZK": overstated. Correct version: Ristretto255
  eliminates cofactor edge cases, making ZK implementation harder to get wrong —
  not that secp256k1 cannot do ZK.
- Share/Safari performance claims (WebWorker throttling, memory footprint, hardware
  acceleration): directionally correct, require browser benchmarks before being
  stated as product claims.

### Phase 2 and beyond — post CryptoRoadmap block

v2 PIR architecture, Spiral or Checklist PIR (decided in CryptoRoadmap-4),
ZK balance proofs, post-quantum transport hardening, `legend-incident-protocol.md`,
Enterprise onboarding.

### refueler-ecash-lab

Internal research and test environment (NUT-12, NUT-14, NUT-18, NUT-20).
Red folder — not a GitHub repo yet. Make it a repo when B9 is stable and
Legend's mint design is locked enough to define what the lab needs to test.
Do not conflate with production mint architecture. Findings feed `mintInterface.ts`.

---

*"Nothing stops this train."*
