# CLAUDE.md — refueler-legend
> **Version:** 1.5 | **Initialised:** CC-64 · 8 July 2026 | **Updated:** Legend-5 · 6 Aug 2026
## File load instructions

Load `CLAUDE.md` + `SESSIONS.md` at every session open. No other files by default.

**UC Opus sessions:**
  Load `legend-use-cases.md` (UC-1–4) or `legend-use-cases-2.md` (UC-5–9)
  Load `legend-copy-index.md` for any session producing new locked strings

**Build sessions (Sonnet):**
  Load `legend-design-spec.md` always
  Load `legend-ui-modes.md` if the session touches a UI mode spec
  Load `legend-copy-index.md` if the session touches any copy register

**Scope/planning sessions:**
  Load `legend-scope.md`
  Load detail files (node-plan, economics, enterprise-pricing) on demand only

**Never load by default:**
  `legend-design-appendix.md` · `legend-use-cases-2.md` · `SESSIONS-ARCHIVE.md`
  `MASTER.md` — retired as of this restructure; content distributed across split files

---

## What this repo is

`refueler-legend` has two complementary scopes:

**1. BLAKE3-accelerated Esplora fork (original scope)**
A fork of esplora-electrs optimised for ARM architecture and low-power hardware
(Raspberry Pi, Umbrel, StartOS). BLAKE3 replaces SHA-256 for internal RocksDB
index lookups only — Bitcoin consensus hashing is untouched. Enables multi-core
parallel indexing on ARM SIMD/NEON hardware, cutting sync times and RAM pressure.

**2. Legend — privacy-first Bitcoin block explorer (AP-7 scope)**
A privacy layer built on top of the BLAKE3 Esplora foundation. Legend adds
Cashu blind-signature query credentials, ephemeral sessions, PIR-inspired
query sharding, Silent Payments (BIP-352) native support, Tor-native API,
and proof-of-query receipts. Lives at `refueler.io/legend` post-B9.

The two scopes are not in conflict. The ARM performance work is the engine.
Legend is the privacy interface built on top of it.

**Public listing (Dec 2026):** `refueler.io/labs/` as a RESEARCH card; the homepage Labs panel mentions "private Bitcoin lookups". `refueler.io/legend` stays the post-B9 home. Labs and homepage copy follow Legend's copy rules (`legend-ux-language.md` §1) and are edited in `refueler-io`.

**Local path:** `/Users/rajeshtaylor/Documents/refueler-legend/`
**GitHub:** `rajesh-taylor/refueler-legend` (public)
**Licence:** MIT (matches upstream esplora/electrs — fork compatibility)

---

**Nav architecture (locked AP-8):**
- Legend page in `refueler-io` must pass `wordmarkSection: "Legend"` in frontmatter —
  this is what triggers the `REFUELER / Legend` breadcrumb in `nav.njk`.
  Pages that omit `wordmarkSection` show a clean `REFUELER` wordmark with no slash.
  Do not hardcode a default breadcrumb value in `nav.njk` — AP-8 removed this.
- Theme detection: `dataset.theme === 'carbon'` only. Never `classList.contains`.
  Cookie `rs-theme` scoped to `.refueler.io` (30-day rolling, SameSite=Lax).
  This applies to Legend's inline theme script and any Legend JS that reads theme state.

  ---

## Upstream lineage

| Project | Licence | Role |
|---------|---------|------|
| electrs | MIT | Electrum-compatible Bitcoin indexer |
| esplora | MIT | Block explorer and API layer |
| refueler-legend | MIT | BLAKE3-accelerated ARM fork + Legend privacy layer |

---

## Locked decisions

**BLAKE3 scope (original):**
- BLAKE3 replaces SHA256 for internal RocksDB index lookup keys and cache tag generation only
- Bitcoin consensus hashing (SHA-256d) remains 100% unmodified throughout
- ARM/Raspberry Pi is the primary deployment target for the indexer
- Must not break compatibility with existing Electrum protocol clients

**Legend scope (AP-7):**
- Privacy-first query architecture — no session persistence, no client correlation
- Cashu query credentials — same blind-signature infrastructure as Refueler Share
- PIR-inspired sharding across 3–5 nodes — no single node sees the complete query
- Silent Payments (BIP-352) native support — first explorer to do this correctly
- Tor-native API for Enterprise tier
- Open source — "don't trust us, read the code" is the only honest privacy claim
- Licence stays MIT to match upstream — Apache 2.0 is for Share, not this repo
- Do not start Legend build before Share Lightning node is live at B9
- v1 privacy claim is collusion-resistant query splitting with blind credential unlinkability — not PIR, not ZK. Use precise language always.
- Bitcoin Knots over Bitcoin Core on all nodes — BIP110 policy, RBF disabled. Closes known attack vector against multisig users with compromised seed phrases. Consistent with Legend's position as infrastructure that works for the owner, not the observer.
- No gateway node ever — browser talks to nodes directly. A gateway sees everything and is a surveillance point with extra steps.
- **FROST threshold: 3-of-4 across Nodes A–D** (locked Legend-7B; source of truth `legend-scope.md` § Node topology). Node E holds no share. Two shares can never sign anything, canaries included. Any other figure in a doc is stale: fix it there.
- Blink/POS sat rewards integration is explicitly out of scope for Legend. Product clarity over cross-product feature creep.

**Query credit model (locked Multi-4):**
- Free tier: unlimited queries at v1 launch. No account. No rate limit. No friction at distress moment.
- Paid Share tiers: Share discovery drives Legend awareness — no query gate on Legend
- Enterprise: unlimited, PIR-sharded, Tor-native

---

## Locked phrases

- **"Chainalysis works for the observer. Legend works for the owner."** — coined Multi-5, 3 Aug 2026. Use in Article 14, Article 15, and any Legend investor or conference presentation. Never in UI copy.
- **N1 / Article 14 opening line** (revised 17 Dec 2026: a lookup shows what is watched, not what is owned) — "Every time you look up a Bitcoin address on a public block explorer, you tell that server which Bitcoin addresses you're watching. It doesn't prove you own them. It doesn't need to." The launch article may add: "Here's what we built instead, and why it matters for our clients."
- **"Nothing stops this train."** — closing line, all planning documents.

---

## Copy register — permanent rules

These apply in every session that touches any user-facing string. Full rules and all locked strings are in `legend-ux-language.md` Section 8.

- Never: anonymous, military-grade, bank-grade, Swiss-grade, end-to-end (unless exact), zero-knowledge as v1 headline, PIR without qualification, exclamation marks
- Never call a degraded mode "secure" — it is reduced, not broken
- "No logs" always requires the structural qualifier: not a policy promise, an architectural constraint
- Distinguish IP privacy (Tor) from query privacy (architecture) whenever both are relevant
- Denomination default: sats. Toggle: sats · BTC · USD at time of transaction · GBP at time of transaction

---

## Build sequence

1. B9 — Share Lightning node live (prerequisite, non-negotiable)
2. B9-plan — Legend planning session before any code
3. Post-B9 — Esplora fork, Paper/Carbon design pass, Cashu credential gating
4. Post-B9 — PIR sharding layer, Tor API, Silent Payments scanner
5. Post-B9 — Family office reporting, Lightning channel correlation
6. Post-B9 — `refueler.io/legend` live, article 14 published

---

## Session queue

See `SESSIONS.md`.

---

## Key articles

- **Article 14** (unlocks post-B9): "The metadata leak nobody talks about — what querying a public block explorer tells the world." Opening line locked — see Locked phrases above.
- **Article 15** (unlocks post-B9): 44-year cryptographic lineage arc — Chaum 1982 → DigiCash → Bitcoin → Cashu → Legend.
- **Article 16** — retired 14 Dec 2026, merged into Article 14 as its Tor section ("But I use Tor"). That section is what the privacy explainer modal links to.

---

*"Nothing stops this train."*
