# legend-scope.md — refueler-legend
> **Version:** 1.12 | **Created:** Multi-5 · 3 Aug 2026 | **Updated:** L2 and regtest · 18 Dec 2026
> Locked product scope document for Legend. Defines what is in scope, out of scope,
> and deferred by version (v1, v2, v3) across chains, protocols, query types,
> privacy primitives, and professional use cases.
> Load in every build session. Nothing builds without a version reference here.
> Companion documents: `legend-design-spec.md`, `CLAUDE.md`, `SESSIONS.md`.
> Note: carry-forward log removed in Multi-[n] restructure — session history lives in `SESSIONS.md`.

---

## Scope lock principles

**One question governs every decision in this document:**
Does this feature serve a real user at the distress moment, or a professional user
doing their job privately — without telling us what they're looking at?

If yes and it can ship without undermining the privacy architecture: consider.
If it requires compromising ephemeral sessions, storing query data, or trusting a
third party with query content: defer or drop.

**Sequence logic:**
v1 ships a working, honest, private explorer. It does not ship everything.
v2 adds the cryptographic rigour that makes the privacy claims mathematically exact.
v3 adds the ecosystem contributions and federated infrastructure that make Legend
the category-defining tool.

Nothing in v2 or v3 is permitted to break the v1 architecture. All versions share
the same query interface, design tokens, and privacy guarantees.

---

## What Legend is (and is not)

**Is:** A privacy-first Bitcoin mainchain block explorer with a progressively expanding privacy and professional analysis layer. Every query is private by default. The free tier is unlimited. The Enterprise tier is the institutional wrapper around open source.

**Is not:**
- A general-purpose multi-chain explorer (Ethereum, Solana, etc. — never in scope)
- A surveillance tool or chain analytics service (UTXO provenance scoring is
  for the holder querying their own holdings, not for third-party analytics)
- A custodian or wallet (no private key handling, no transaction signing)
- A Nostr relay or social product (Nostr integration is ecosystem contribution only, not a core Legend feature)
- A clone of Mempool.space with a privacy badge.

---

## Version 1 — Working private explorer (post-B9, target: December 2026)

### Chains and networks

| Protocol | In scope | Notes |
|---|---|---|
| Bitcoin mainchain | **Yes** | Full UTXO set, transaction history, block data |
| Bitcoin testnet | No | Not a priority. Self-hosters can configure if they want. |
| Lightning Network | **Partial** — on-chain only | Channel opens and closes visible on-chain. No off-chain channel state. |
| Liquid | No | Deferred to Phase 4 (v2 adjacent) |
| CoinJoin | **Partial** — detection only | Flag transactions matching CoinJoin heuristics. No de-mixing. |
| Silent Payments (BIP-352) | **Yes** | Full: static address display, per-block scanning, derived output listing |
| Cashu | **Yes** — as infrastructure | Query credentials only. Cashu tokens are not chain-queryable in v1. |

### Silent Payments — v1 build requirement

**Precomputed per-block tweak index is a prerequisite for Silent Payments, not an optimisation.**
A naive per-query full-range ECDH scan over one year of blocks takes 1.5–3 core-hours — not shippable. The tweak index precomputes one public tweak per eligible transaction at block ingestion, shared across all future scans. Without it, Silent Payments scanning does not ship.

With the tweak index:
- Per-scan compute: ~8 minutes parallelised on 8 cores (vs 1.5–3 core-hours naive)
- Storage overhead: ~30–60 GB per node — within the 2 TB spec
- Concurrent full-range scans sustainable per node: 5–10

The tweak index build must be complete before Silent Payments is declared v1-ready. Bounded-range scans (user specifies start block) are the default UX; full-range scan is available but documented as compute-intensive.

### Fee-rate history index — v1 build requirement

**Precomputed 12-month per-block fee-rate history index is a prerequisite for the Fee Context Layer, not an optimisation.**
The percentile sentence ("higher than [P]% of days in the past 12 months") and the comparable-spike history require a complete 12-month per-block fee-rate record indexed at ingestion. Without it, no honest percentile figure can be stated and the Fee Context Layer cannot ship.

Analogous in architecture to the SP tweak index: precomputed at block ingestion, shared across sessions, no per-query computation required once built.

### Query types in scope (v1)

- Bitcoin address → UTXOs, balance, transaction history
- Transaction ID → inputs, outputs, fee, confirmations, block
- Block height or hash → block metadata, transaction list
- Silent Payments static address → derived outputs from block scanning
- Batch address query (up to 50 addresses) — breach scenario support

### Query types out of scope (v1)

- Raw script / scriptPubKey queries — deferred
- xpub / HD wallet scanning — deferred (significant privacy complexity)
- Lightning node pubkey → channel history — deferred to Phase 4
- Liquid confidential transaction queries — deferred to Phase 4

### Privacy architecture in scope (v1)

| Primitive | v1 status | Notes |
|---|---|---|
| Ephemeral sessions | **Yes** — locked | No cookie, no session token, no cross-query linkage |
| Cashu query credentials | **Yes** — infrastructure present | Free tier: unlimited. Enterprise: unlimited. No credential gate at v1 launch. |
| PIR-inspired sharding | **Yes** — v1 approximation | Five dedicated nodes across five jurisdictions; four active query nodes (A, B, C, D); query split at API gateway. Not full Spiral PIR — that is v2. |
| Tor-native API | **Yes** — Enterprise only | Hidden service for Enterprise endpoint. Not exposed to free tier in v1. |
| Proof-of-query receipts | **Partial** — v1 stub | Blind receipt issued. Verification tooling is v2. |
| No server-side query logs | **Yes** — locked | Structural, not policy. Ephemeral sessions make reconstruction impossible. |
| IP privacy | **Partial** | Tor for Enterprise. Free tier: standard HTTPS, IP visible to server. Documented honestly. |

### Node topology (v1, locked Legend-7)

Five nodes. Four full participants (A, B, C, D) plus one cold standby (E).

| Node | Role | Jurisdiction | Provider |
|---|---|---|---|
| A | Full participant | Germany (EU) | Hetzner, Falkenstein |
| B | Full participant | Luxembourg (EU) | Frantech/BuyVM |
| C | Full participant | Iceland (EEA, non-EU) | FlokiNET, Reykjavik |
| D | Full participant + warm standby | Canada | OVHcloud NA |
| E | Chain-only cold standby | Switzerland | Infomaniak |

**Node D** is a full FROST 3-of-4 participant, fully synced chain and Esplora index, manifest-registered, live from day one. When any of Nodes A–C is lost, D promotes immediately with no sync delay.

**Node E** holds a continuously synced Bitcoin Knots chain only — no Esplora index, no FROST share. Its sole purpose is to be ready to build its Esplora index and join the manifest as the new D when D is consumed. Activation trigger: sub-quorum state (fewer than three full-participant nodes operational) or D consumed.

**FROST threshold:** 3-of-4 across Nodes A, B, C, D. Any three of four shares required to sign. Node E holds no share. Sub-quorum (fewer than three share-holders) begins at two simultaneous full-participant failures — the same failure count as the original three-node 2-of-3 scheme, and with four nodes a two-failure event is somewhat more likely, not less. What 3-of-4 buys is collusion and seizure resistance: forging needs three nodes instead of two.

**Provider selection criteria:** dedicated hardware (no VPS); 8+ cores x86_64, 64 GB RAM, 2 TB NVMe, 1 Gbps unmetered; no shared parent company with any other node's provider; jurisdiction preserves no-single-order-reaches-two-nodes property. US providers excluded (CLOUD Act 2018).

*L2 (18 Dec 2026) recommends, without locking, what the five nodes are for if two-server PIR is adopted: see "Open evaluation — BitcoinPIR" → Topology under this recommendation.*

### Cashu NUT status

| NUT | Status | Reason |
|---|---|---|
| NUT-00 (BDHKE blind signatures) | **v1 — locked** | Core credential primitive. Required for all query credential issuance. |
| NUT-01/02 (mint info / keysets) | **v1 — locked** | Vocabulary adopted. Required for mint operation. |
| NUT-06 (mint info endpoint) | **v1 — locked** | Browser session start: confirms mint is live and which window is active. |
| NUT-07 (token state check) | **v1 — locked** | Credential validity verification without account state. |
| NUT-11 (P2PK spending conditions) | **v1 — locked** | Enterprise credentials bound to client public key. Prevents credential theft and replay. |
| NUT-12 (DLEQ proofs) | **v1 — locked** | Browser-side, mandatory. Proves the mint signed honestly without revealing the message. |
| NUT-19 (idempotency) | **v1 — locked** | Prevents duplicate credential issuance on retry. Required for batch query reliability. |
| NUT-29 (batched minting) | **v1 — locked** | Breach scenario: 47 addresses → 47 credentials in one round-trip. Essential. |
| NUT-17 (WebSocket subscriptions) | **Rejected — v1** | Requires persistent connection — incompatible with ephemeral session model. |
| NUT-21/22 (bolt11/bolt12 melt) | **Rejected** | Monetary melt operations. Legend mint is non-monetary. Structurally absent. |
| NUT-27 (clear text memos) | **Permanently rejected** | Would attach human-readable context to a credential — directly undermines unlinkability. |
| NUT-09 (restore signatures) | **Permanently rejected** | Restore requires the mint to hold issuance state — breaks forward secrecy of rotating mint instances. |
| NUT-13 (deterministic secrets) | **Permanently rejected** | Deterministic secrets would allow a compromised client device to reconstruct credential history — the opposite of ephemeral. |
| NUT-28 (P2BK spending conditions) | **v2** | Hardened successor to NUT-11. Enterprise credential binding upgrade at v2. |
| NUT-24 (HTTP 402 payment required) | **v2+** | May gate credential top-up flows if abuse requires throttling. Not active at v1 launch. |

### Merkle proof scope

| Scope | Version | Notes |
|---|---|---|
| Cross-node header fetch + in-browser SPV verification | **v1** | Locked Legend-0a. Browser fetches block header from a different node than the query, verifies inclusion. No server trust required for proof validity. |
| Proof export artefact (downloadable, machine-verifiable) | **v2** | Required for estate solicitor £50 block-height balance statement. Depends on /legend/verify stub. |
| Estate integration — ZK-backed proof accepted by PI insurer methodology | **v3** | Depends on full /legend/verify endpoint and ZK balance proof architecture. |

### Plain-language script rendering

Displaying raw scriptPubKey hex or ASM is correct for developers and wrong for solicitors, accountants, and distressed holders. Plain-language script rendering (e.g. "2-of-3 multisig — requires any two of these three keys to spend") is a **v2 item**. v1 shows script type label only (P2WPKH, P2WSH, P2TR, etc.) with raw script accessible on expand. Plain-language quorum descriptions for multisig and Miniscript policies ship at v2, timed with the professional market layer.

### Professional use cases in scope (v1)

**Breach response (primary launch use case):**
Batch query up to 50 addresses privately. Results: `Intact` or `Activity detected`.
No account. No friction. Targets Coldcard/Coinkite breach scenario and any future
hardware wallet incident. This is the distress moment feature. It must be zero friction.

**Self-custody monitoring:**
Private address balance and UTXO check. No account. No logs.

**Sparrow Wallet / custom Esplora endpoint:**
Legend is API-compatible with Esplora from electrs lineage. Sparrow users paste
Legend's endpoint URL into Server preferences. No plugin, no custom code.
Instruction article ships with the Phase 1 build.

**UTXO consolidation advisor (qualitative):**
Single informational flag when an address has 5+ UTXOs:
`Consolidating these UTXOs will permanently record co-ownership on-chain.`
Plain statement. No score. No recommendation. Honest scope — the flag is qualitative in v1.

**Fee Context Layer (locked UC-7 Opus):**
A conditional display layer that activates when the current fee rate exceeds the 90th
percentile of the trailing-12-month daily-median fee rate. Not a mode — a network-state-
triggered layer. Architectural sibling to the degraded-privacy banner (N-1/N-2), not
to the Recipient-View family.

Two fidelities:
- *Network-context* (no address queried): percentile sentence + comparable-spike duration
  history. Text only. No chart.
- *Personalised* (address queried): adds the human-cost calculator and per-UTXO economic-
  dust flags, computed in-browser against the already-returned UTXO set. No additional
  server query required; no address leaves the browser.

The layer obeys the active register. Distress/Affordability: personal-cost first, network
context secondary. Stewardship: sats, network-first, calm. Standard: network-first.
Network-cost figures are USD-first (fifth contextual denomination rule, locked UC-7 Opus).

**Wallet-line boundary:** Legend computes the cost of a hypothetical consolidation from
the user's own returned UTXO set and script types, under a stated assumption (one output,
current script types). It never constructs, signs, or broadcasts a transaction. Pricing
a hypothetical is not wallet behaviour.

**Denomination toggle:**
Sats / BTC / USD (at time of transaction) / GBP (at time of transaction). Session-persisted.
Resets on new session. No localStorage. GBP added UC-2 Opus. Denomination defaults vary by
context — see `legend-copy-index.md` §8. Fifth contextual rule (network-cost = USD-first)
locked UC-7 Opus.

**UI modes and layers (locked UC-1/UC-2/UC-3/UC-4/UC-5/UC-6/UC-7 Opus):**
Distress Mode (mobile, first query, single address) — inferred, never named. Two registers:
  bereavement (UC-1) and affordability (UC-7). Distress Mode is not inherently bereavement.
Stewardship Mode (desktop, 1–2 addresses, no outbound activity) — inferred, never named.
Verification Mode (explicitly invoked via `Create a verification →` on standard/Stewardship
results) — Legend's first explicitly-invoked mode.
Treasury Watch Mode (explicitly invoked via `Create a watch →`) — Legend's second
explicitly-invoked mode. Never appears in Distress Mode.
Civic Treasury View (v1 read surface, declared address-set; v2: Civic Treasury Mode,
explicitly invoked via `Publish a treasury view →`) — Legend's third explicitly-invoked
mode at v2. Specifies the parked public-body transparency module.
Federation Settlement View (v1: settlement-pattern display enhancement on standard result +
declared read surface reusing Civic Treasury View; v2: Fedimint-attestation rendering).
No new explicitly-invoked mode — variant of Civic Treasury View.
Fee Context Layer (UC-7) — conditional display layer, network-state-triggered. Not a mode.
Sibling to the N-1/N-2 degraded-mode banner in trigger architecture.

**Legacy print layout (locked UC-2 Opus):**
`@media print` stylesheet. Paper theme only on print. Full untruncated addresses.
Solicitor-legible chain-of-custody document format.

**Shareable verification links and Recipient/Lender View (locked UC-3 Opus):**
URL-fragment share links (address + reference block, never transmitted to server).
In-browser cross-node SPV on recipient side. Lender View: read-only, chrome-less,
GBP-first, three-reads stillness constraint.

**Watch links and Watch Recipient View (locked UC-4 Opus):**
Same URL-fragment mechanism as verification links; re-runs SPV on every open.
Watch Recipient View: institutional register, movement status as load-bearing element,
canary summary line, no-alert honest-scope footer.

### Professional use cases out of scope (v1)

- UTXO provenance scoring (quantitative) — deferred to v2
- ZK balance proofs — deferred to v2
- Compliance report generation — deferred to v3
- Family office credential management — deferred to v3
- Insurance pricing layer — v3 or beyond
- Estate / solicitor verification tooling — v3 or beyond. Exception: the v1 Legacy print layout (UC-2) must render full untruncated addresses to ensure estate chain continuity — a solicitor may commission a v2 Merkle-verified report from nothing but the holder's v1 printout.
- Formal estate/solicitor verification endpoint (`/legend/verify`) — v3 or beyond
- Bitcoin-backed lending formal integrations (Ledn, Unchained, Lava) — v3 or beyond
- Movement alerting (watch push notification) — v3 only, blind channel, see below
- Mempool-anomaly cause detection (attack attribution heuristics) — v3; descriptive anomaly only, never causal accusation

### What ships at v1 launch alongside the explorer

- Article 14: `what-your-block-explorer-knows-about-you`
- Eleventy static landing page at `refueler.io/legend`
- Onboarding modal (first visit)
- Privacy explainer modal (per result)
- Batch query flow (breach scenario)
- Distress Mode, Stewardship Mode
- Verification Mode + Recipient/Lender View
- Treasury Watch Mode + Watch Recipient View
- Fee Context Layer (network-context + personalised fidelities)
- Credential status icon (confirms: private queries active)
- Paper/Carbon theme toggle (rs-theme cookie)
- Open source repo with MIT licence

---

## Open evaluation — BitcoinPIR (L2 recommendation · 18 Dec 2026 · not locked)

> Logged Multi-17 · 6 Oct 2026. Written as a **recommendation** at L2 · 18 Dec 2026, then
> **corrected the same day** by an Opus read and a first benchmark. **Not locked.** The v1 claim, the
> "not PIR" copy rule and the B9 build gate all stand until Rajesh locks a change. Founder direction: privacy level must not drop at any step.
> Partner and price detail is kept out of this public repo (private notes only).

### Recommendation

Research and build toward **two-server DPF-PIR for the address → balance/UTXO path, the second
server run by an independent operator in another jurisdiction, and each table row a bucket of about
800 addresses rather than one.** Then **one-server PIR (OnionPIR
first)** as the v2 path that removes the second-operator dependency. **Enclaves are an optional
second layer on each server, not the guarantee.** The **role split stays only for the paths PIR does
not cover**, with its own honest claim.

Why: the threat model's central finding (§2.2) is operator compulsion. One operator running every
node can be compelled, once, to log prospectively, and the role split has no answer to that. An enclave
answers it only by moving trust to the chip maker, the cloud that hosts it and whoever signs
upgrades. Two operators under two legal systems answer it with law instead of hardware, and the
servers learn nothing worth compelling.

**Why rows are buckets.** With one address per row, both servers read together reveal the exact address.
The role split, read in full, reveals only a prefix bucket (if its second stage is oblivious). So
one-address rows would be a privacy **drop** whenever one operator runs both servers. Fetching a whole
bucket by PIR and picking the address out in the browser removes the drop: the worst case is then the
role split's bucket, and the normal case is nothing.

**Sequence, no step lowers privacy (only with bucket rows no finer than the role split's prefix):**
1. **Two DPF servers, both Legend's** (different providers and jurisdictions). Claim: *neither server
   alone learns anything about which address you asked about. If both were read together, they would show
   a group of about 800 addresses, not yours.* One operator can still be compelled on both.
2. **A second operator takes one server.** Claim: *unless the two operators collude.* Only this step
   buys independence from operator compulsion.
3. **OnionPIR** as an additive API (threat model §5) once its cost falls: today it is about 50 times the
   server work of DPF (figures below), so it is not a free-tier option. Claim: *holds even if
   the server keeps every request forever*, resting on a lattice assumption and its implementation.
4. **Enclave layer** on each server only when the conditions below are met.

### What each design trusts

| Design | Trusts | One server or node curious | Operator compelled (IPA) | Two servers or operators together |
|---|---|---|---|---|
| **Role split**, 3–5 nodes, one operator (v1, locked) | One person runs every node; stage-2 obliviousness (not yet verified); k-anonymity behind the client IP | Learns a prefix bucket, joined to your IP. **Three or more buckets from one wallet can name the wallet** (below) | **One notice reaches every node.** Fails | IP + timestamp join the halves: the bucket, if stage 2 is oblivious; the exact address if it is not |
| **One enclave** (AWS Nitro) | The chip maker and cloud (AWS, US); whoever signs enclave upgrades; side channels; the page that pins the measurement | Operator cannot read memory, if attested | Holds only if clients pin the measurement independently of the compelled operator | n/a: one server. AWS or its signing key fails it |
| **Two-server DPF, two operators** | The two operators do not collude; the PRG; the client page. **No hardware** | Learns nothing about the address, even logging everything | One server compelled learns nothing | Joint reading of kept request shares reveals the **bucket** (the exact address if rows are single addresses) |
| **DPF + enclave on each** | As DPF, plus the chip | As DPF | As DPF | Needs collusion **and** a broken chip, and keeps request shares out of ordinary logs |
| **One-server PIR** (OnionPIR, Spiral) | The lattice assumption and the implementation. No second party | Learns nothing | Holds even if every request is retained | n/a: one server |

Reading the table honestly:
- Two-server DPF is **not** safe against retained logs plus a later joint order. Both operators keeping
  request shares, then handing them to one authority, reveals every past query's bucket. The enclave layer is
  the control for that, which is why it stays on the list.
- One-server PIR is the only design with no second party and no hardware trust. Its cost, not its
  security, is why it is v2. No independent audit has been found.
- An enclave is also bounded in scope: the full Esplora index (about 1 TB) does not fit enclave
  memory, and a host-provided disk leaks its access pattern. An enclave covers the UTXO path at most,
  like PIR does.

### Refined findings (Opus read, 18 Dec 2026)

1. **The role split is weaker than the threat model says, for anyone checking a wallet.** A bucket hides
   one address among about 800. But each of four nodes sees about half of all lookups, and an analyst who
   already groups addresses into wallets can look for the one wallet that fits *all* the buckets seen from
   one IP. Worked example (assumes 10 million known wallets of 50 addresses): two buckets leave about 6
   false matches, three leave about 0.004. For a 10-address check, one given node sees three or more
   buckets 95% of the time. So a **single curious node** can often name the wallet, if its addresses are
   already linked on chain. The breach check (up to 50 addresses) is the worst case. PIR removes this for
   one server; it returns only if both are read together.
2. **The next click can undo the private lookup.** If the result page then fetches history or a
   transaction by its ID from a normal endpoint, that server learns the address. No non-PIR request may
   fire automatically after a PIR lookup; each is the user's choice, with its own claim beside it.
3. **A lying server can learn from the browser's reaction.** It corrupts one row and watches for a retry
   or an error. Every answer is checked against a root both operators sign, and a failed check must look
   the same on the wire as a good one: no automatic retry.
4. **Batch size must not show.** Two fixed request shapes: one address, or a full 50 padded with dummies.
   A 12-address check looks like any other batch. *Which* of the two shapes was used still shows.
5. **Freshness looks solvable.** Bucket rows can be updated in place as each block arrives, with no
   table rebuild. Shown on a private test network (regtest, 18 Dec) at tiny size, not at real size or speed.
6. **Every answer names its block (Rajesh, 18 Dec).** The client refuses if two servers answer from different
   blocks: in the regtest, one block apart made over a third of balances wrong. Every balance and report then
   says "as of block N", with the date, because a wallet and the chain can honestly disagree (a payment knocked
   out by a replaced block still counts as spent in the wallet). Use the block-and-date strings already in
   `legend-copy-index.md`.

### Benchmarks

**Ours, 18 Dec 2026.** Laptop (Apple M3 Pro, 5 threads), random data, one server's table scan only: no
network, key expansion or integrity check. 65,536 rows of 55 KB, 3.6 GB in memory, sized from upstream's
figures (about 55 million funded scripts, about 3.1 GB of UTXO data plus tags). All recovered rows correct.

| Lookup | Server time | Server CPU | Download, both servers |
|---|---|---|---|
| 1 address | 0.06 s | 0.09 s on one core; 0.28 s across five | 111 KB |
| 10 addresses in one pass | 0.22 s | 1.1 s | 1.1 MB |
| 50 addresses in one pass | 1.2 s | 5.9 s | 5.5 MB |

Not yet known: the same on Node A-class x86 hardware (no node is provisioned), under load, and how to
treat addresses with thousands of UTXOs, which would overflow an equal-sized bucket.

**Upstream's published figures** (its `docs/ONIONPIR_PARAMETERS.md` and `DB_V3_DESIGN.md`, 10–15 Dec 2026):
- OnionPIR, a fixed 60-address batch on a 6-core Hetzner-hosted server: **26.9 s, 311 CPU-seconds, 7.1 MB
  up, 5.7 MB down**; 25.4 GB of tables. That is about 3,200 batches a day for the whole machine.
- DPF, the same data: about 6 CPU-seconds per server for the two main rounds, over 13.7 GB of tables
  *(derived from its cost model; integrity rounds extra)*.

### Assumptions every design shares (not differentiators)

- **IP and timing stay visible.** PIR is query privacy, not IP privacy. Tor (Enterprise) and later OHTTP
  address the IP; the copy keeps the two apart.
- **The client page.** A compelled host can serve a modified page. Needed: reproducible builds, the
  release hash published by both operators, a copy of the client hosted by the partner, and a desktop
  client option.
- **Manifest swap.** A compelled Legend operator holds 3-of-4 FROST shares and could sign a manifest
  that points the "second server" at a machine it controls. The partner's key must be pinned in the
  client build, and the partner must co-sign its own manifest entry.
- **PIR hides which address, not that you asked.** Upstream also leaks how many data chunks an address
  has (admitted in its `SECURITY.md` and `params.rs`). Equal-sized bucket rows close that by design.

### Conditions before any claim is printed

1. **Freshness.** Upstream serves one fixed snapshot ("later payments and spends are not reflected") and
   has not yet built an update for its current format. The distress check needs near-tip data: prove
   finding 5, or keep that check on the role split with its own claim.
2. **Benchmarks on Node A-class hardware**, including load and large addresses. Then redo the scaling table
   in `legend-economics.md`: every free query is now a full table scan, not an indexed read.
3. **Partner server down:** no silent swap to a Legend-run server. The state is shown as reduced, not
   broken: claim reverts to step 1's.
4. **Non-PIR paths** (history, blocks, Silent Payments, fee history, SPV proofs, Esplora and Sparrow
   compatibility) stay on the role split. Copy states the claim per path: *two servers that see your
   IP can join the halves.* No overall downgrade.
5. **Encryption rule** (`~/.claude/CLAUDE.md`): fresh randomness per query for every DPF key and XOR
   mask (a reused mask lets a server compare two requests and see which rows differ); transport sealed with an audited scheme using
   ephemeral keys (a static enclave key sends stored traffic to "collect now, decrypt later");
   per-purpose keys by HKDF; known-answer vectors for anything new.
6. **Legal:** the Opus-C IPA question (threat model §7) widens to a partner in another country.

### What would change the call

| If | Then |
|---|---|
| No independent second operator agrees by launch | Ship step 1 with the single-operator claim; bring OnionPIR forward |
| OnionPIR's server cost falls by roughly 10 to 50 times, or a paid tier carries it | It becomes the primary path there; a second operator becomes optional |
| An enclave host appears outside US jurisdiction, in production, with reproducible builds, independent upgrade custody and a published side-channel position | Enclave layer on each server moves from optional to planned |
| AMD SEV-SNP is offered on bare metal at our providers | Self-hosted enclave layer, no US cloud; check first |
| Freshness cannot reach near-tip | PIR serves a "balance at snapshot" lane only; the distress check stays on the role split |
| Upstream goes quiet (small project; last commit 15 Dec 2026, last release tag 27 May 2026) | Fork the DPF path or write our own, under the encryption rule |
| The Opus-C answer shows a partner in another country is compellable the same way | The independence argument weakens; one-server PIR rises |

### Topology under this recommendation (answer to the L2 question)

Query privacy no longer depends on how many nodes there are. The jobs that remain:

| Node | Jobs left |
|---|---|
| **A, B, C, D** | FROST 3-of-4 share, mint, canary (unchanged). The Esplora path for the non-PIR queries (full index; the role split needs two). Legend's DPF server or servers: A–D already hold the full chain the UTXO database is built from; two of them, in different jurisdictions, serve step 1 (a table of about 3.6 GB against 64 GB of RAM) |
| **D** | Warm standby as before |
| **E** | **No query job.** Only FROST continuity: it caps the four-node window after D is used. Keep in plan, provision last, and review in the January economics session |
| **Partner's server** | Not one of A–E. No FROST share. A separate `pir` role in the signed manifest, co-signed by the partner. A partner share changes the quorum arithmetic and gives the partner a say in the canary: a separate decision, not taken here |

What goes away: the "3–5 query nodes" as a privacy device, and the threat model's 1-in-6 pair
arithmetic for the PIR path. Nothing adds a node.

### Vendor and upstream claims checked 18 Dec 2026

- **BitcoinPIR** (site, repo docs and scripts read): four backends: OnionPIR (1-server), Direct ORAM
  (1-server, AMD SEV-SNP), DPF-PIR and HarmonyPIR (2-server). One snapshot, block 976,083, on every host.
  **Who runs the two DPF servers:** a Hetzner machine and a MacBook, both checked by one project's own
  production script, so one operator *(inferred, not stated)*: the two-company version does not exist
  yet. A June 2026 code review found the code strong against a curious server and fragile against a
  hostile one; its critical findings are marked fixed. `VERIFICATION_OVERVIEW.md`, `CREDITS.md`,
  `PRODUCTION_OPERATIONS.md` and `OPERATOR_GUIDE.md` are not in `docs/` on `main`. Dual Apache-2.0/MIT.
  *Correction: the first L2 draft said upstream publishes no performance figures. It does.*
- **Enclavia** (site, docs, terms read): AWS Nitro; **public beta**, terms say not production-ready;
  terms bar EU and UK personal data; its hosted proxy can see plaintext unless the client verifies
  through the SDK; in managed custody its backend can sign an upgrade; side-channel position not
  found. Operated by a Delaware company. Nitro on AWS conflicts with the locked "no US providers"
  node rule (`legend-node-plan.md`).
- **AWS Nitro Enclaves** (docs read): the attestation document is signed by the Nitro Hypervisor and
  carries PCR0–2 (image, kernel, application) and optional PCR3, 4 and 8; debug mode zeroes them; no
  persistent storage; vsock is the only channel. `[verify]` the root-of-trust page, the whitepaper's
  operator-access and side-channel sections: not reached.
- **AMD SEV-SNP on our providers:** not checked. `[verify]`

**Homework still open:** founder research on the BitcoinPIR team and roadmap; the Node A-class benchmark.

**Files a locking session would touch:** `CLAUDE.md` (locked Legend decisions), this file (v1 claim
and the "PIR-inspired sharding" row), `legend-threat-model.md`, `legend-economics.md`,
`legend-copy-index.md`, `legend-ux-language.md`, `legend-node-plan.md` (§3, §1 jobs).

---

## Version 2 — Cryptographic rigour (Phase 2–3, estimated 2027)

v2 makes the privacy claims mathematically exact. v1 claims are honest but
architecture-level. v2 makes them formally verifiable.

### Cryptographic upgrades (v2)

| Primitive | v2 status | Notes |
|---|---|---|
| Spiral PIR (MIT 2022) | **Yes** | Replaces v1 sharding approximation. Single-server PIR for UTXO lookups. |
| Path ORAM-compatible indexing | **Yes** | Access pattern hiding. Prevents server from inferring query from access pattern. |
| ZK balance proofs | **Yes** | Groth16 or PLONK on bellman or arkworks. Pedersen commitments underneath. |
| Proof-of-query receipt verification | **Yes** | Full client-side verification tooling. Completes the v1 stub. |
| Homomorphic aggregate queries | **Experimental** | Batch query aggregation without revealing individual addresses. If viable. |

**Canonical Merkle-anchored, FROST-signed artefact (locked UC-2/UC-3/UC-4 Opus):**
The v2 verified-holdings statement is shared across four consumers — UC-2 (estate),
UC-3 (loan), UC-4 (watch attestation), UC-9 (Chain Trace Report). Single locked field
format; any change must be checked against all four. Watch attestation variant adds
`watch created at block [height]` line. Commissioning direction: subject-present for
UC-3 and UC-4; verifier-commissioned for UC-2; Recovery coordinator for UC-9.

**Proof of control via BIP-322 (locked UC-3/UC-4 Opus):**
BIP-322 signed-message verification. Legend checks the signature; Legend never
handles keys. BIP-322 only — BIP-137 (legacy; P2WPKH-only; not Taproot-compatible;
not multi-sig-compatible) is never used. In UC-3: at verification generation time.
In UC-4: at watch creation time only. A signature proves control at the moment of
signing — not ongoing.

### Protocol expansions (v2)

| Protocol | v2 status | Notes |
|---|---|---|
| Lightning channel state (partial) | **Yes** | On-chain correlation with own node. Not off-chain routing. |
| UTXO provenance scoring | **Yes** | Quantitative. For the holder querying their own UTXOs. Not third-party analytics. |
| Stablesats / DLC recognition | **Yes** | Identify DLC-settled outputs and stablesats-related patterns on-chain. |
| CoinJoin (extended) | **Yes** | Wasabi, JoinMarket, Whirlpool pattern recognition. No de-mixing. |
| xpub / HD wallet scanning | **Evaluate** | Privacy complexity is significant. Evaluate during Phase 2 planning. |
| Lightning node pubkey → channel correlation | **Yes** | Holder's own node only. Private. Nothing leaves the session. No other explorer supports this. |
| Cashu mint health → reserve verification | **Yes** | On-chain Lightning liquidity footprint only. Mint blindness preserved. Mint does not know it was checked. |

### Professional use cases (v2)

**ZK balance proof generation:**
A holder generates cryptographic proof they control ≥ X BTC without revealing addresses.
Use cases: Bitcoin-backed lending (Ledn, Unchained, Lava), estate verification for solicitors,
compliance demonstration to legal team. No addresses exchanged. Verifier checks the proof.

**UTXO provenance scoring (quantitative):**
Holder queries their own UTXOs and receives a scored assessment: mixing history,
coinbase distance, known-service interaction. For compliance professionals receiving
BTC who need to understand what they're holding. Credential-gated. Never revealed
to operator. Never used for third-party surveillance.

**Lightning channel correlation:**
Private correlation of on-chain channel opens/closes with own node's channel history.
Requires the holder to provide their own node pubkey. Nothing leaves the session.

**Cashu mint health verification:**
Private on-chain verification of a Cashu mint's Lightning liquidity footprint.
Query input: mint public key + block height. Output: channel open/close history,
reserve consistency check. Does not query token state — mint blindness is preserved.
The mint does not know it was checked.

**UTXO consolidation cost projection (v2 — UC-7):**
Extends the v1 Fee Context Layer's in-browser consolidation estimate with a fuller
projection tool: per-UTXO spending cost at multiple fee levels, break-even analysis,
historical fee context. Not a wallet; no transaction construction.

**Lightning "you may have off-chain options" framing (v2 — UC-7):**
Where the v1 Fee Context Layer shows a factual Lightning channel-activity note, v2
adds a brief framing for users who may have Lightning-capable options available,
with honest scope (Legend cannot tell whether Lightning channels are currently funded).

**Public-body transparency module (v2 — specified as Civic Treasury Mode, UC-5 Opus · Multi-14):**
A publicly-funded body or civic institution uses Legend to publish declared Bitcoin
holdings and transaction history to the public. Scoping session requirement met:
Civic Treasury Mode is the specification for this module. Full spec in `legend-ui-modes.md`.
Requires no new query infrastructure beyond the Civic Treasury View (v1) and the
UC-3/UC-4 URL-fragment publication mechanism. v2 adds the Civic Treasury Mode modal
(publication flow) and monthly summary export. ⚠ Optional signed civic attestation
parked as a v2 decision item — would be the fifth consumer of the canonical
FROST-signed artefact; field-format check across all four current consumers (UC-2/3/4/9)
required before implementation.

**Article pipeline unlocks at v2:**
- Article 19: `zk-balance-proofs-bitcoin`
- Article 20: `spiral-pir-bitcoin-legend`

---

## Version 3 — Category definition (Phase 7–8, estimated 2028–2029)

v3 is the tool that gets cited in regulatory working groups. It requires everything
in v1 and v2 to be stable, audited, and trusted before a line of v3 code is written.

### Protocol expansions (v3)

| Protocol | v3 status | Notes |
|---|---|---|
| Liquid Network | **Yes** | Confidential transactions, L-BTC, Liquid assets. Requires separate indexer. |
| Silent Payments BIP-352 contribution | **Yes** | Contribute Legend's batch scanning optimisation upstream to the BIP. |
| Federated chain analytics | **Yes** | Multiple Legend nodes pooling analytics without sharing raw query data. |

### Cryptographic architecture (v3)

| Primitive | v3 status | Notes |
|---|---|---|
| Camenisch-Lysyanskaya credentials | **Yes** | Enterprise credential attributes — role, clearance, access scope — without revealing identity. |
| Federated Cashu mint coordination | **Evaluate** | Multiple mints issuing Legend credentials. Evaluate post-v2 audit. |

### Professional use cases (v3)

**Compliance report generation, family office credential management, insurance pricing layer, estate/solicitor verification tooling, self-custody estate planning:**
See full detail in v3 section — these are credential-gated, client-side generated professional outputs for solicitors, accountants, trustees, and compliance officers.

**Movement alerting — Treasury Watch (locked UC-4 Opus):**
Watch push notification for movement on a watched collateral address. v3 only.
**Architectural constraint (non-negotiable):** alerting is delivered through a blind,
unlinkable channel (Pass Access-class credential, per UC-9 architecture) or it is not
offered. Any non-blind delivery channel (email, webhook with address) would let Legend
join the recipient's identity to the watched address and destroy the core claim.
Alerting is reactive (post-on-chain-confirmation) and never preventive. NUT-12 DLEQ
mandatory. No redemption-linkable address binding.

**Multi-signatory watch (locked UC-4 Opus):**
Council + developer + solicitor multi-party watch. Requires two-operator milestone
and v3 credential architecture. Part of the council API tier.

**Mempool-anomaly heuristics (v3 — UC-7):**
Descriptive anomaly detection only. Legend may flag that a fee event is statistically
anomalous against a multi-year baseline. It never asserts cause (nation-state actor,
miner coordination) from chain data alone. Named-event historical comparison (e.g.
"comparable to the [period] congestion event") ships at v3 once a verified historical
index justifies the comparison.

**Academic and regulatory contribution:**
External cryptographic audit of PIR and ZK implementations. Co-authored academic
paper on privacy-preserving chain analytics. Engagement with regulatory working
groups on Bitcoin privacy standards. London BitDevs as the primary network.

---

## Permanent out of scope (any version)

These are never in scope. Not deferred. Not reconsidered without a full session.

| Item | Reason |
|---|---|
| Ethereum, Solana, or any non-Bitcoin chain | Legend is Bitcoin infrastructure. Adding alt-chains dilutes the positioning and multiplies infrastructure cost. The category is defined by depth, not breadth. |
| Third-party chain analytics surveillance | UTXO provenance scoring is for the holder. It is never exposed as an API for tracking other people's addresses. This is the line that separates Legend from Chainalysis. |
| Private key handling or transaction signing | Legend does not touch private keys. Not a wallet. Not a signing device. Never. |
| Server-side query storage | Not even for debugging. Ephemeral sessions are non-negotiable. If a debug requirement arises, it is satisfied client-side. |
| External video or analytics platforms | No YouTube, Vimeo, Google Analytics, Mixpanel, or equivalent. Applies to the Legend surface and all article pages. |
| Advertising or data monetisation | Legend's business model is Enterprise contracts. Not data. Not advertising. The data is not ours to monetise — structurally impossible by design. |
| Account creation for free tier | No account. No email. No identity. Free tier is anonymous by default. This is the only honest position for a privacy product. |
| Claiming "anonymous" for Lightning payments | Lightning payments are pseudonymous. Blink internal correlation possible. Documented honestly. Never claimed as anonymous. |
| Fee-spike cause attribution | Never assert "nation-state attack" or "miner coordination" from on-chain data. Descriptive anomaly heuristics at v3 only, stated as such. |

---

## Scope creep rules

**Before adding anything to any version:**
1. Does it serve the distress moment user or the professional user?
2. Does it require storing or correlating query data?
3. Does it require trusting a third party with query content?
4. Does it introduce a cross-product dependency that creates friction?

If 1 is no, or if 2–4 are yes: the answer is no. Bring it to a planning session if it needs revisiting. Do not build first and rationalise second.

**The Share lesson:** The Share-upload-to-Legend-queries link was a good idea on paper and was dropped because it introduced cross-product friction. That is the correct outcome. Apply the same discipline here.

---

## Version summary

| Area | v1 | v2 | v3 |
|---|---|---|---|
| Bitcoin mainchain | Full | Full + provenance | Full + federated |
| Lightning | On-chain only | Channel correlation | — |
| Liquid | — | — | Full |
| Silent Payments | Full scan | — | BIP contribution |
| CoinJoin | Detection flag | Extended recognition | — |
| PIR | Sharding approximation | Spiral PIR | — |
| ZK proofs | — | Balance proofs | Credential architecture |
| Cashu credentials | Infrastructure | — | Federated mints |
| Breach response | Yes | Yes | Yes |
| UTXO advisor | Qualitative flag | Quantitative score | — |
| Compliance reporting | — | — | Yes |
| ZK balance proofs | — | Yes | Lending/estate integration |
| Family office tooling | — | — | Full |
| Academic contribution | — | Audit input | Co-authored paper |
| Lightning node correlation | — | Own node, private | — |
| Cashu mint health | — | Reserve check, blind | — |
| Estate planning tooling | — | — | Probate verification, time-lock monitoring |
| Public-body transparency module | — | **Specified as Civic Treasury Mode (UC-5).** Scoping session requirement met. See Civic Treasury Mode spec in `legend-ui-modes.md`. | — |
| /legend/verify endpoint | — | Stub (estate/loan) | Full verification flow |
| Merkle proof | Cross-node SPV v1 | Export artefact (4 consumers: UC-2/3/4/9) | Estate PI methodology |
| Script rendering | Type label only | Plain-language quorum | — |
| SP tweak index | Build prerequisite (v1) | — | — |
| Fee-rate history index (12-mo per-block) | **Build prerequisite (v1)** — Fee Context Layer percentile claim requires it | — | — |
| Distress Mode | Yes (two registers: bereavement + affordability) | Yes | Yes |
| Stewardship Mode + Legacy print | Yes | Yes | Yes |
| Verification Mode + Recipient View | Yes | + Signed artefact + BIP-322 control | + ZK address-hiding |
| Treasury Watch Mode + Watch Recipient View | Yes (live link, canary summary, no-alert footer) | + Signed watch attestation + BIP-322 control | + Blind-channel alerting (Pass) + Council API + Multi-signatory watch |
| Civic Treasury View (UC-5) | Read surface: aggregate display, SP-integrity, declared-not-exhaustive footer, live anchor, canary | Civic Treasury Mode (publication flow, = public-body module) + monthly export; ⚠ optional signed civic attestation parked (would be 5th artefact consumer — field-format check required) | Multi-signatory treasury (council + auditor) + ZK aggregate proofs |
| Federation Settlement View (UC-6) | Settlement-pattern enhancement (descriptive, undeclared) + conditional absence note + declared federation read surface (reuses Civic Treasury View) | Declared Fedimint-attestation rendering + weekly export (reuses UC-5 flow) | Multi-federation aggregation — declared/attested provenance only, never inferred |
| Fee Context Layer (UC-7) | Network-context (percentile + comparable-spike history, text only) + personalised human-cost calculator (in-browser, economic-dust per-UTXO, USD-cost) | UTXO consolidation cost projection; Lightning "you may have off-chain options" framing | Descriptive mempool-anomaly heuristics (never causal); named-event historical comparison |
| Denomination toggle | Sats / BTC / USD / GBP (contextual defaults: sats · GBP-holdings · USD-cost · GBP · GBP · BTC by mode/context — see `legend-ux-language.md` §4) | — | — |
| Proof of control | — | BIP-322, UC-3 and UC-4 | — |

---

*"Nothing stops this train."*
