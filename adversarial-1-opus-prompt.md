# Adversarial-1 — Opus Prompt
## Legend v1 Transport and Query Architecture Threat Model
### Paste into Opus with extended thinking enabled

---

You are conducting a targeted adversarial threat review of Legend v1 — a privacy-first Bitcoin block explorer. This is **not** a full cryptographic transport analysis (that is a later session). Your job is a pre-build threat review: what can a well-resourced attacker extract from the v1 design, what does the architecture structurally fail to protect against, and do any current build decisions foreclose better v2 transport options.

Produce a single document: `legend-threat-model.md`. It should be honest, precise, and uncomfortable where the architecture warrants it. Do not soften findings. Do not pad with caveats about how the architecture is "still better than alternatives." Report what is extractable, what is not protected, and what is foreclosed.

---

## Architecture summary

Legend v1 is a privacy-first Bitcoin block explorer with the following components:

### Query privacy model
- **Role-split querying (v1):** The user's browser splits a query across two nodes. Node 1 (index role) receives a prefix of the query — enough to return a candidate UTXO set, not the specific address. Node 2 (data role) receives opaque row identifiers from stage 1, not the original query string. The browser reconstructs the result. Neither node holds the complete query.
- **This is collusion-resistant query splitting, not cryptographic PIR.** Single-server PIR (Spiral PIR) is the v2 privacy upgrade. The v1 claim is accurate and limited: it requires both nodes to collude AND retain data they are not designed to retain in order to reconstruct the original query.
- **The browser performs node selection** — it picks which two nodes serve each query. This is hardcoded role-split logic in browser JS, not a server-mediated assignment.
- **No sessions, no cookies, no server-side query logs.** Ephemeral by architecture, not policy.

### Cashu credential layer
- NUT-00 blind signatures: the Cashu mint signs credentials without seeing the plaintext request.
- NUT-12 DLEQ proofs: browser verifies the mint signed honestly.
- NUT-11 P2PK binding: Enterprise credentials are bound to a public key, preventing theft and replay.
- NUT-07: credential validity check without account state.
- NUT-29: batched minting — 47 addresses → 47 credentials in one round-trip.
- The mint is **non-monetary**. No Lightning node. No melt. No restore (NUT-09 rejected — requires mint-held issuance state, breaks forward secrecy). No deterministic secrets (NUT-13 rejected — allows compromised device to reconstruct credential history).
- The mint uses **rotating monthly instances** — each month's mint key is independent. Past credential issuance cannot be linked to present credential use across rotation boundaries.
- FROST 3-of-4 threshold signing for mint key management. The full mint key never exists on a single machine. Ceremony required to issue or rotate keys.

### Node topology
Five dedicated bare-metal nodes:
- **Node A:** Hetzner AX52, Falkenstein, Germany (EU/GDPR)
- **Node B:** Frantech/BuyVM, Luxembourg (EU, independent corporate entity, distinct MLAT path)
- **Node C:** FlokiNET, Reykjavik, Iceland (EEA, non-EU — separate MLAT pathway)
- **Node D:** OVHcloud NA, Beauharnois, Canada (non-EU, non-CLOUD Act, UK-Canada bilateral MLAT)
- **Node E:** Infomaniak, Geneva, Switzerland (sovereign non-EU, Swiss FADP — chain-only cold standby, no Esplora index, no FROST share)

Nodes A–D are full participants: Bitcoin Knots full node + BLAKE3-accelerated Esplora index + Legend query API + FROST key share + warrant canary publication.

All nodes are **dedicated bare metal** — no VPS, no shared hosting. Each holds a **full Bitcoin chain index** (not sharded). Roles (index/data) are logical assignments per query, not physical partitions.

### Transport
- **Free tier:** Standard HTTPS (TLS 1.3). Client IP visible to contacted nodes.
- **Enterprise tier:** Tor hidden service endpoint. IP protected at the transport layer.
- **Free-tier users who want IP privacy** are told to use Tor Browser or route through their own Tor instance. This is documented honestly.
- **v2 Enterprise upgrade (not v1):** Double Ratchet (Signal-style) over Curve25519 for forward secrecy + ML-KEM-768 hybrid for post-quantum resistance. Not in scope for this threat review.

### Warrant canary
- Per-node canary, FROST 3-of-4 signed. A seized node cannot forge its own canary — a canary update requires 3 of 4 FROST participants.
- Published to Nostr relays (damus, nostr.band, nostr.wine) — at least one off-node channel required.
- 72-hour canary expiry. Sub-quorum state (fewer than 3 FROST participants) means no new canary can be signed.
- The operator is a single person in London, subject to the UK Investigatory Powers Act 2016 (IPA 2016).

### FROST signing
- `frost-secp256k1` Rust crate. 3-of-4 threshold configuration.
- Used for: warrant canary signing, mint key management, credential issuance.
- DKG ceremony duration not yet measured. Sub-quorum behaviour (2 remaining share-holders) is an open question — implementation confirmation required before any node goes live.

### Key build decisions (Legend-6 through Legend-10)
The following decisions are locked and in scope for the "foreclose v2 options" question:
- Browser-direct role-split (no gateway node — a gateway is a single surveillance point)
- Full index per node (not sharded)
- HTTPS for free tier (no mandatory Tor)
- Non-monetary Cashu mint (no Lightning dependency at v1)
- Bitcoin Knots over Bitcoin Core (BIP110 policy, RBF disabled)
- Rotating monthly mint instances
- Nostr as canary publication channel
- No server-side query logs (architecture constraint, not policy)
- Silent Payments (BIP-352) precomputed tweak index (hard v1 prerequisite — reduces per-scan compute from hours to ~8 minutes parallelised)

---

## Attacker profiles

Model three distinct attackers. They have different capabilities, different legal levers, and attack differently. Do not conflate them.

### Attacker 1 — The Commercial Surveillance Firm (Chainalysis tier)

**Budget:** $50–200M annual revenue. Hundreds of analysts. Graph analysis infrastructure at scale.

**Technical capabilities:**
- Full Bitcoin blockchain copy with their own proprietary UTXO graph model
- Heuristic clustering (common-input ownership, change detection, address reuse, CoinJoin peeling)
- Lightning channel correlation from on-chain open/close transactions
- Subpoena capabilities in US jurisdiction — can compel US exchanges for KYC data to anchor clusters
- No direct server access to Legend nodes
- Can run their own nodes and observe the Bitcoin P2P network

**Legal levers:**
- US grand jury subpoena (if Legend has any US nexus or US users)
- UK RIPA/IPA production order served on the operator personally (London-based)
- Contracts with law enforcement agencies in multiple jurisdictions — they are not the enforcer, they are the analyst

**Attack posture:** Passive correlation. They don't need to breach Legend. They observe the Bitcoin chain and correlate on-chain behaviour. What they want from Legend is: what queries were made, by whom, about which addresses, and when. They want to anchor a cluster to an identity. If they can't get query logs, they will attempt to infer query behaviour from timing and traffic patterns.

**What they cannot do:** They cannot compel Legend nodes directly. They cannot access FROST keys. They have no legal mechanism to reach Icelandic or Swiss bare metal without going through those jurisdictions' processes.

### Attacker 2 — The UK Law Enforcement / Intelligence Agency (GCHQ / NCA tier)

**Budget:** State resources. No meaningful budget constraint for a targeted operation.

**Technical capabilities:**
- Full bulk interception capability under IPA 2016 Bulk Interception Warrants — can intercept internet traffic at UK internet exchange points
- Equipment Interference (EI) warrants — can compel installation of malware or monitoring on target devices
- Can serve compelled disclosure notice on the operator personally under IPA Schedule 7
- Cannot directly access non-UK nodes without MLAT — but MLAT timelines vary by jurisdiction (Germany: fast; Iceland: slower; Switzerland: slowest)
- GCHQ/Five Eyes signals collection means they may already hold historical traffic they can decrypt if keys are later obtained
- NSL-equivalent: National Security Notices under IPA Part 3

**Legal levers:**
- IPA 2016 Schedule 7: compelled disclosure by operator
- IPA 2016 s.49: compelled decryption / key disclosure
- IPA 2016 Part 3: National Security Notice (can compel technical assistance, modification of services)
- UK-US MLAT (fast) — if Five Eyes sharing is involved, US capabilities may be applied
- UK-Canada MLAT (separate bilateral treaty — Node D)
- UK-Germany via EU mutual assistance (fast lane — Node A)
- UK-Iceland via separate MLAT (EEA non-EU — slower process)
- UK-Switzerland via bilateral UK-Swiss treaty (separate, non-EU — slowest process)
- Cannot compel a Luxembourg or Icelandic provider without going through those countries' domestic legal processes

**Attack posture:** Targeted. Operator-level compulsion is the most direct route. Serve the London-based operator. The geographic distribution of nodes protects against hosting-provider orders — it does not protect against operator personal compulsion. The IPA's compelled-canary-continuation question (whether an operator can be legally compelled to continue publishing a warrant canary while under a gagging order) is an open legal question that has not been answered by a UK solicitor. This is a known gap.

**The Boltz failure mode:** The Boltz canary lapsed in August 2026. The ambiguity between "operator forgot" and "operator is under legal compulsion and cannot speak" is exactly what Legend's FROST architecture is designed to resolve. But: if the operator is compelled under IPA s.49 and the FROST signing ceremony requires operator participation, the compelled operator cannot trigger the canary expiry signal that would alert users. Model this explicitly.

### Attacker 3 — The Passive Network Observer (ISP / Traffic Analysis tier)

**Budget:** Low. ISP-level infrastructure already exists.

**Technical capabilities:**
- Can observe TLS metadata: source IP, destination IP, SNI (server name), connection timing, payload size
- Cannot decrypt TLS 1.3 content without the server private key
- Can observe which Legend nodes a user connects to, in what sequence, with what timing
- Can correlate: user A connected to Node B at time T1, then to Node C at time T2. The two-hop timing gap is the role-split query duration.
- Traffic volume analysis: a Silent Payments full-range scan produces a materially larger payload than a single address lookup. Observable from payload size even over TLS.

**Legal levers:**
- UK ISP data retention under IPA Part 4 (Communications Data retention — 12 months)
- ISP-level production order (much lower threshold than MLAT)
- If user is on a corporate network: corporate network logging

**Attack posture:** Passive. No active interference. Collect now, analyse later. Does not need to breach Legend. Observes the connection metadata the architecture exposes even over TLS.

---

## Attack surface inventory

Enumerate findings against each surface. Do not skip the boring ones.

### Surface 1 — The browser making direct split queries to nodes

The browser selects two nodes and makes sequential HTTPS requests: stage-1 to Node X, stage-2 to Node Y. Both nodes see the client IP. The sequential timing is observable to a passive network observer (Attacker 3). If the same client IP makes queries to multiple node pairs over time, the IP becomes the correlation handle even if individual queries are split.

Specific questions:
- What does a single role-split query reveal to Node X alone, to Node Y alone, and to a passive observer watching both connections?
- What does a sequence of role-split queries from the same IP reveal?
- What does a Silent Payments full-range scan reveal (larger payload, longer compute time, observable from traffic size)?
- Can the node-selection logic in the browser JS be reverse-engineered by Attacker 1 to predict which node pairs will be chosen, enabling targeted observation?
- Does the "opaque row identifiers" in stage-2 actually achieve row-level opacity, or do the identifiers encode structural information about the stage-1 result that leaks query content?

### Surface 2 — The Cashu credential issuance flow

The browser requests credentials from the mint before querying. The mint signs blindly, but the mint sees: the timing of credential requests, the batch size (number of addresses being queried), and the mint endpoint the request arrives at.

Specific questions:
- What does the mint learn from a batch credential request? (47 addresses → 47 credentials reveals that 47 addresses are about to be queried, even if the mint doesn't know which ones.)
- If an attacker controls the mint (or compels it under FROST key recovery), what can they retroactively determine about query behaviour?
- The rotating monthly mint instances mean credentials from month N cannot be linked to credentials from month N+1. But within a single monthly window, does a high-volume Enterprise client's credential issuance pattern reveal query volume to the mint?
- NUT-11 P2PK binding prevents theft and replay. Does the binding itself create a linkage — a P2PK-bound credential ties queries to a public key, which is a persistent identifier. How does this interact with the unlinkability claim?

### Surface 3 — The node endpoints themselves

Each node exposes: a Esplora/electrs query API, a Cashu mint participant endpoint, a canary publication service, a status health endpoint. All are reachable from the public internet.

Specific questions:
- The status health endpoint is public and unauthenticated. What does it reveal? (Chain height, canary status, reachability.) Can an attacker use this endpoint to map the node topology and confirm which providers are in use?
- The Esplora query API is the stage-1 and stage-2 endpoint. What does a node learn from the requests it receives as the stage-1 (index) node vs. the stage-2 (data) node? Are these distinguishable at the API level?
- What does a node's query traffic pattern reveal to a passive observer of that node's network interface, even without query log access?
- Bitcoin Knots full node: the node participates in the Bitcoin P2P network. It broadcasts its IP. Is this a deanonymisation vector for the node operator? (Separate from user privacy — this is about node-level exposure.)

### Surface 4 — The canary publication channels (Nostr)

Canaries are published to three Nostr relays (damus, nostr.band, nostr.wine). The Nostr public key used for canary publication is a persistent identifier.

Specific questions:
- The Nostr publication is "at least one off-node channel." If all three relays are reachable and cooperative, what is the failure mode if one or more relays is compelled or goes offline?
- The FROST signing ceremony requires 3-of-4 participants. If the UK operator is under IPA compulsion and cannot participate in the ceremony, what is the minimum signing set available? (Node operators in Luxembourg, Iceland, Canada.) Can the ceremony proceed without the UK-based operator? This is a critical question for the C/D scenario distinction.
- What does the timing of canary publications reveal? If canaries are published on a predictable schedule, an attacker can observe the schedule and detect deviation. What is the canary publication frequency and is it regular enough to fingerprint?
- Nostr relay cooperation: a relay could in theory be compelled to suppress publication or modify relay behaviour. The "at least one off-node channel" criterion is met by three relays — but if all three are in CLOUD-Act-adjacent jurisdictions, the geographic diversity of the relays may not match the geographic diversity of the nodes.

### Surface 5 — The FROST ceremony

The FROST 3-of-4 DKG ceremony is the root of trust for mint key management and canary signing. It has not yet been run on real hardware.

Specific questions:
- What is the attack surface of the DKG ceremony itself? (Network channel between participants, ceremony coordination, key material in memory during the ceremony.)
- If an attacker compromises one of the four FROST participants during the ceremony, what do they learn? (One share only — not the key. But: timing, participant identities, ceremony coordination channel.)
- Post-ceremony: the full mint key never exists on a single machine. But the four key shares are individually held. What is the attack surface of each share at rest? (Encrypted at rest on each node — but node compromise gives an attacker one share. Three nodes must be compromised simultaneously to reconstruct the key.)
- The `frost-secp256k1` crate is the implementation. Has it been audited? What is the known vulnerability surface of this crate?
- Sub-quorum behaviour: if exactly 2 FROST participants remain, can they produce a valid canary signature under the existing 3-of-4 scheme? The node plan flags this as an open question. This needs to be answered before any node goes live — if 2-of-remaining cannot sign, the sub-quorum canary expiry gives a false signal.

---

## Three questions Opus must answer

### Question 1 — What can an unlimited-budget attacker extract from the v1 design?

For each attacker profile (Chainalysis tier, GCHQ/NCA tier, passive network observer), enumerate:
- What they can extract from v1 as designed, assuming perfect implementation
- What they can extract from v1 if they compromise one node
- What they can extract from v1 if they compromise the operator directly (UK person, IPA compulsion)
- What they can extract from v1 if they compromise two of four FROST participants

Be specific. "Query metadata" is not specific. "The IP address of the browser that initiated stage-1, the timing of stage-1 and stage-2, and the payload size of the stage-2 response (which is correlated with result set size)" is specific.

### Question 2 — What does the architecture structurally fail to protect against?

Distinguish between:
- **Things v1 is designed not to protect against** (e.g., IP privacy on free tier — honest and documented)
- **Things v1 claims to protect against but does not** (e.g., if the "opaque row identifiers" in stage-2 actually encode query content)
- **Things v1 is silent about but should be** (e.g., timing correlation across sequential queries from the same IP)

Do not soften this section. If there is a gap between the claim and the reality, name it precisely.

### Question 3 — Do any current build decisions foreclose better v2 transport options?

This question requires thinking forwards, not just backwards. The locked decisions are:
- Browser-direct role-split (no gateway node)
- Full index per node
- HTTPS for free tier
- Rotating monthly Cashu mint instances
- Nostr as canary publication

For each: does this decision create path dependency that would require architectural change (not just upgrade) to implement a better v2 transport? Specifically:
- Does browser-direct role-split (rather than client-side proxy or Tor integration) foreclose v2 transport improvements?
- Does the full-index-per-node decision enable Spiral PIR as a v2 upgrade, or does the current API surface require changes that would constitute a breaking change to v1 clients?
- Does the HTTPS-for-free-tier decision — and the client IP exposure it creates — foreclose any privacy improvements that don't require Tor (e.g., OHTTP, Oblivious HTTP RFC 9458)?
- Does the rotating monthly mint instance design foreclose any v2 credential improvements that depend on mint state continuity?

---

## Scope boundary

This is **not** CryptoRoadmap-2. Do not:
- Conduct a full cryptographic transport analysis of the Double Ratchet or ML-KEM-768 v2 design
- Evaluate Spiral PIR implementation options in depth
- Analyse the ZK balance proof or Path ORAM v2 features
- Assess the xpub/HD wallet scanning design

Those are later sessions. Stay within: the v1 transport and query architecture as described, the five attacker/attack surface combinations, and the three questions above.

If a finding is relevant to v2 or v3, flag it as a carry-forward item with a one-line note. Do not elaborate.

---

## Output format

Produce `legend-threat-model.md` as a single document with:

1. **Executive summary** — three paragraphs maximum. What v1 protects well. What it structurally cannot protect. What is foreclosed.
2. **Attacker findings** — one section per attacker profile. What each can extract in each scenario (clean node, one compromised node, operator compulsion, two FROST shares compromised).
3. **Attack surface findings** — one section per surface. Findings only — not architecture description (the architecture is already described above).
4. **Architecture gaps** — things v1 is silent about but should not be. Claims that require qualification.
5. **Foreclosed options** — v2 transport options that current decisions constrain or eliminate.
6. **Hardening candidates** — a ranked list of changes to v1 that would materially improve the threat model without requiring architectural replacement. Include implementation cost estimate (days of build effort) and privacy impact.
7. **Carry-forward items** — items flagged as relevant to v2/v3 or requiring legal input (specifically: the IPA compelled-canary-continuation question, the sub-quorum FROST signing open question).

Do not pad. Do not hedge. Where the architecture is strong, say so once. Where it has gaps, name them precisely and do not soften.
