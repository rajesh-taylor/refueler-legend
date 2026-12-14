# legend-design-spec.md — refueler-legend
> **Version:** 1.8 | **Created:** Multi-4 · 3 Aug 2026 | **Updated:** Multi-[n] restructure · 25 Aug 2026
> UI/UX design specification for Legend — privacy-first Bitcoin block explorer.
> Load in build sessions. Not by default.
> Covers: page architecture, query flow, result anatomy, credential UX, breach scenario,
> modal inventory, theme behaviour, navigation, funding model, status page.
> UI mode specs (Distress, Stewardship, Legacy print, Verification, Recipient View,
> Treasury Watch, Watch Recipient View) are in `legend-ui-modes.md`.
> Appendix (session roadmap, post-B9 scope additions) is in `legend-design-appendix.md`.

---

## Vision

Legend is professional infrastructure for a world where Bitcoin is a global payments rail,
the world's second currency, and the preferred long-term savings account. In that world,
accountants qualify in chain analysis, insurers price against UTXO provenance, banks check
chain history before allocating loans, and solicitors verify holdings for estates.

Legend is the only explorer built for that professional class — private by design, audited
in public, beautiful enough that a new Bitcoiner is not put off, precise enough that a
family office trustee trusts it with fiduciary responsibility.

The closest comparison is Blockstream's explorer, taken seriously as a design object,
rebuilt with privacy as the foundational constraint, and extended into the professional
market that does not yet have a tool built for it.

**Design register:** Legal document precision. Not developer dashboard density.
The same register Share established. Calm, authoritative, legible.

---

## Funding model

Legend is free at point of use. No account. No payment. No rate limit at launch.
No friction at the distress moment — ever.

**Why this works:**

The free tier is not a loss leader. It is the proof of concept that makes the Enterprise
sale credible. Every Bitcoiner who uses Legend privately and finds it works is a future
referral into a professional context. The pleb and the family office are the same person
at different scales and different moments in their Bitcoin journey.

**Revenue sources, in order of priority:**

1. **Enterprise contracts** — family offices, compliance teams, Bitcoin-backed lenders,
   wallet apps wanting a private Esplora endpoint. Contract rate covers: dedicated nodes,
   Tor API, Silent Payments scanning, compliance reporting, SLA, quarterly security review.
   What they're buying is not the software — the software is free. They're buying the
   institutional wrapper: the contract, the documentation, the support relationship,
   the accountability. A family office trustee does not self-host their Bloomberg terminal.

2. **Refueler merchant network pipeline** — merchants accepting BTC via Refueler POS
   already have sats moving through their business. Their customers earn sat rewards,
   self-custody via paynym. The merchant's accountant, solicitor, and family office
   are the warm Enterprise introduction. Legend is already trusted inside the ecosystem
   before the professional sale happens.

3. **Self-hosting** — open source, AI-assisted setup guide, Umbrel/Start9 packages.
   Distribution channel, not revenue. Every self-hosted instance is a user who trusts
   Legend enough to run it. This strengthens the Enterprise sale rather than undermining it.
   "Don't trust us, read the code" is a stronger statement to a sophisticated buyer
   than "trust our terms of service."

4. **Share as discovery** — no integration required, no gate. Curiosity does the work.
   Share subscribers encounter Legend naturally. Legend drives Share conversions upward
   without forcing the connection.

**Infrastructure cost:** ~€673/month planning estimate (~£566/month) ex-VAT (five dedicated nodes across five jurisdictions and three continents: Hetzner AX52 (DE), Frantech/BuyVM (LU), FlokiNET dedicated (IS), OVHcloud NA (CA), Infomaniak (CH)). Providers selected Legend-8, August 2026; confirmed quotes pending provider replies. One Enterprise client covers years of infrastructure. The free tier is sustainable before the first Enterprise contract closes.

**No voluntary tip jar. No 21 sats prompt. No friction at the distress moment.**

---

## Page architecture

`refueler.io/legend` — not a separate domain. Domain authority consolidates on main domain.

### Static shell (Eleventy)

Renders: Refueler nav, footer, SPA mount point, above-the-fold content.
Handles: initial page load, SEO, below-the-fold product explanation.
Does not handle: query logic, result states, modals, credentials, theme toggle.

### SPA (vanilla JS)

Mounts into container div on the Eleventy page. Owns everything interactive.
No page navigation occurs on query. URL does not change. User never leaves
`refueler.io/legend`.

From the user's perspective there is no seam between the static shell and the SPA.

### Above the fold

Query input is the first element. No hero. No product description above the search bar.
The page opens the way a search engine opens — with the thing you came to do.
Product context lives below the fold for first-time visitors and is irrelevant to
returning users.

### Below the fold (static, Eleventy)

Three short sections:
1. What Legend does differently
2. Who it's for
3. How the free tier works

These are acquisition content, not active-use content.

---

## Query flow

### Input — idle

Single text input, full width of content column.
Placeholder: `Address, transaction ID, or block height`
No submit button visible by default. Enter submits.
On focus only: batch icon appears (right edge of input field) — opens batch input modal.
Below input, tertiary text: `Private query. No logs. No tracking.`

### Input — focused

Batch icon appears. Nothing else changes. No autocomplete. No suggestions.

### Input — submitting

Input locks. Tertiary line beneath input becomes PIR progress:
`Querying node 1 of 4…` through `Querying node 4 of 4…` then `Assembling result.`
Five discrete states, each replacing the last. Text updates only — no spinner, no animation beyond text change. This is honest about what the infrastructure is doing. Exact strings in `legend-copy-index.md` §8.

### Result — funds intact

Calm. Address, balance in sats, UTXO count, last activity timestamp.
No alarming colour. Clean and tabular.
The result lands quietly. That is the correct emotional register for "nothing has moved."

### Result — funds moved

Immediate. Timestamp of last outbound transaction is prominent.
Destination addresses shown where available. Amount moved.
Plain statement: `Last outbound: [amount] on [date] at block [height].`
No red. No alarm iconography. Precision is the signal, not colour.

### Result — not found (standard address)

`No activity found for this address.`
Then: `This address has not appeared on-chain. If you're expecting a payment,
it may not have confirmed yet.`

### Result — not found (Silent Payments address)

Different copy because the reason is different:
`This is a Silent Payments static address (BIP-352). Outputs are derived per sender
and do not appear on-chain as this address. Legend scans every block for derived outputs.`
Then either: `No derived outputs found.` or the derived outputs listed correctly.

### Error state

Single plain sentence describing what happened and what to do.
No technical jargon. No stack traces. Written from the user's side of the screen.

---

## Result anatomy

Top to bottom for a confirmed result:

**Address bar**
Queried address in IBM Plex Mono, truncated with full address on hover.
Copy-to-clipboard icon. No other decoration.

**Status line**
`[N] UTXOs · [balance] sats · Last activity [relative time]`
Single line. IBM Plex Mono for values. DM Sans for labels.

**UTXO table**
Columns: TXID (truncated, Mono), value (sats), age (block height + relative time),
confirmations. All columns same font weight, same colour.
No lighter secondary-text treatment on any column. If it's in the table it has
the same authority as the rest of the table.

**Transaction history**
Collapsible. Inbound and outbound with direction indicator (arrow, not colour).
Amount, timestamp, block. Default collapsed for addresses with >20 transactions.

**UTXO consolidation advisor**
Appears only when address has 5+ UTXOs.
Single line in tertiary text:
`Consolidating these UTXOs will permanently record co-ownership on-chain.`
No score. No recommendation. A true statement. Honest scope — this is a qualitative
flag in v1, not a heuristic or a number.

**Silent Payments section**
Appears only when queried address is a BIP-352 static address.
Lists derived outputs found during block scanning with block height and value.

**Denomination toggle**
Sats / BTC / USD at time of transaction / GBP at time of transaction.
Persists across queries within session. Resets on new session. No localStorage.

---

## Breach scenario design

The Coldcard/Coinkite use case. A user with a list of potentially exposed addresses
needs to check all of them privately, at once. This is the most important user journey
in Legend and the one that must have zero friction.

### Entry point

Batch icon in query input (visible on focus). Opens batch input modal.

### Batch input modal

Title: `Check multiple addresses`
Body: textarea.
Placeholder: `Paste addresses, one per line. Up to 50 per batch.`
Note below textarea: `Each address is queried independently. Results below.`
Actions: `Cancel` and `Run batch query`
Run button disabled until at least two addresses present.
Single address routes through standard query flow, not batch.

### Batch in progress

Modal stays open. Textarea replaced by progress:
`Checking address 1 of 47… 2 of 47…`
Determinate. Cancellable.

### Batch results modal

Full-screen modal on desktop, full-screen on mobile.
Table: address (truncated Mono), status, last activity date, sats balance.
Status values: `Intact` or `Activity detected` — only these two.
Not `Compromised`. Not `Swept`. We know what moved, not why.
Sortable by status — `Activity detected` surfaces first by default.
Single action: `Copy results` — plaintext, newline-separated, no metadata.
No CSV download. No filename in browser history. No third-party export.

---

## Modal inventory

### Onboarding modal

Trigger: first visit, no cookie `legend-seen`.
Dismiss: click outside or explicit close. Sets cookie on dismiss.
Title: `How Legend works`
Three lines maximum:
1. Queries are not logged and cannot be linked across sessions.
2. No account required. No session stored.
3. The code is open source. Read it.
GitHub link. Dismiss button: `Start querying`

### Credential status modal

Trigger: credential status icon (top-right of SPA chrome).
Shows: current tier, queries remaining (free) or `Unlimited` (Enterprise).
For Enterprise: PIR stack status, Tor API status.
No top-up flow in v1 — free tier is unlimited at launch.

### Batch input modal

Covered above in breach scenario design.

### Batch results modal

Covered above in breach scenario design.

### Privacy explainer modal

Trigger: `How is this private?` link below each result in the result view.
Not in onboarding — this is for users who query first and ask second.
Three sections: ephemeral sessions, query architecture, open source verification.
Plain prose. No diagrams in v1.
Link to Article 14's Tor section (`But I use Tor`) when published. Article 16 was merged into 14.

---

## Credential status icon

Small circle, top-right of SPA container, adjacent to theme toggle.
Filled: credentials healthy (or unlimited).
Outlined: low (future use — not active at v1 launch).
Colour: gold accent (`--accent: #C8A96E`) only. Never orange.
Clicking opens credential status modal.
In v1 this icon simply confirms: `Private queries active. No logs.`

---

## Theme behaviour

Paper is default on arrival from `refueler.io` (cookie already set by main site).
Paper is default on direct arrival (no cookie).
Carbon toggle: single icon button, top-right of SPA chrome, adjacent to credential icon.
Setting: writes `rs-theme` cookie scoped to `.refueler.io`.
Transition: `0.35s` simultaneous on all token properties.
Detection: `dataset.theme === 'carbon'` only. Never `classList.contains`.

---

## Navigation

Legend consumes existing Refueler nav and footer from `refueler-io` unchanged.
No new nav items. No Legend-specific navigation chrome.

**Product label in nav:**
Small label beneath Refueler wordmark: `Legend`
Satoshi 400, tertiary text colour (`--text-tertiary`).
No separate brand identity. A product surface under the Refueler system.

**Legend wordmark in SPA:**
The word `Legend` appears once, above the query input.
Satoshi 700. Scale between h2 and h3.
Not a logo. Not a separate brand. A product name on a product page.

---

## Design principles specific to Legend

**Information density is a choice, not a default.**
Mempool.space is dense because it was built by engineers for engineers.
Legend is precise because it is built for professionals and distressed users alike.
Every element on screen earns its place.

**Calm is the correct register for most results.**
A UTXO that hasn't moved doesn't need drama. Precision is reassurance.
Reserve visual urgency for the rare case where something has actually gone wrong —
and even then, factual language over alarm iconography.

**New entrants must not be put off.**
Bitcoin is already intimidating. A block explorer that looks like a terminal from 1994
tells a new Bitcoiner this is not for them. Legend tells them it is.
Clean type, generous whitespace, plain language in result states, helpful copy
in not-found states. The professional user and the new entrant use the same interface.

**Branding sessions are first-class sessions.**
Every major build phase opens with a design and brand pass.
A tool people find beautiful is a tool people trust.
A tool people trust is a tool institutions eventually pay for.

---

## Design tokens (inherited from Refueler system)

All tokens inherited from REFUELER-BRIDGE.md. No Legend-specific tokens in v1.

**Backgrounds — Paper:** `--bg: #E8E2D8` · `--surface: #DAD4CA` · `--surface-raised: #D0C9BE`
**Backgrounds — Carbon:** `--bg: #1A1917` · `--surface: #242424` · `--surface-raised: #2E3035`
**Text — Paper:** `--fg: #1A1A1A` · `--fg-muted: #5A5550` · `--fg-subtle: #9A9590`
**Text — Carbon:** `--fg: #E8E2D8` · `--fg-muted: #B0AAA2` · `--fg-subtle: #6A6560`
**Text aliases (transition):** `--text-primary: var(--fg)` · `--text-secondary: var(--fg-muted)` · `--text-tertiary: var(--fg-subtle)`
**Borders — both themes:** `--border: rgba(...)` (theme-respective) · `--border-mid` solid · `--inset-rule: var(--border)` (neutral, never gold)
**Accent (restricted consumers only):** `--accent: #C8A96E` · `--accent-hover: #E0C48A`
**Abolished:** `--accent-action` (orange) · `#F7F4EF` · `#1E1F22` · `#F5820A` · `#D4690A` — must not appear in Legend CSS

Canonical values sourced from `REFUELER-BRIDGE.md` and `global.css`. `legend.css` inherits all tokens — no Legend-specific `:root` block.

**Suite watchmaker palette (Share Design-Theory-Opus-1 · 13 Oct 2026).** Share and Legend share one aesthetic — calm, considered, understated luxury (reference: JLC Polaris). Full reasoning: `refueler-share/docs/design/share-design-theory-v1.md` §4.5–4.6a.
- **Decided (Rajesh, 13 Oct):** the one accent stays **gold**, not Polaris coral (coral sits next to the abolished orange). Two colours in the whole suite: gold accent + one amber for attention (`--canary-expired` below becomes the shared `--attention`). No red, no green — faults and done states are said in ink, as this spec already requires.
- **Proposed, pending Rajesh's section review — not yet applied here:** `--fg-subtle` fails WCAG AA in both themes (Carbon `#6A6560` 3.05 : 1, Paper `#9A9590` 2.30 : 1) → `#8F897F` / `#67625C`; Paper `--canary-expired #B8860B` fails as text (2.53 : 1) → `#805E0A`; Paper gold as text → `#7A5F2E`.
- **Stale here:** Carbon `--fg #E8E2D8` and `--surface #242424` above differ from `global.css` (`#F5F0E8`, `#26282C`); the canary block below uses `.theme-paper` / `.theme-carbon` classes, but theme detection is `dataset.theme` only. **Decided (Rajesh, 13 Oct): fix both in one refueler-legend session when the suite contrast fix lands** — not before.

**Suite motion, components, stage chip (Share Design-Theory-Opus-2 · 13 Oct 2026 — proposals; nothing in this spec changed yet).** Full text: `refueler-share/docs/design/share-design-theory-v1.md` §7–§12; each section ends with a "Legend:" paragraph.
- **Motion (§7):** suite vocabulary = arrive, settle, fade the changed figure, press; one easing. It is a ceiling — **Legend's stricter rules stand** (no animation on result arrival, no pulse, PIR "text updates only", stewardship stillness). Legend uses press and the 0.35 s theme turn only.
- **Haptics (§8):** none in Legend.
- **Components (§9):** Legend never truncates an address or TXID (the link-box style without the two-line clamp); results are a ledger on the page, not a slip; short explainers could become in-place disclosures instead of modals — for a Legend design session.
- **Stage chip (§10):** the same ink-and-hairline chip beside "Legend" when Legend has a public build. Never a coloured badge.
- **Account indicator (§11) — open for a Legend design session:** the gold credential-status circle (§Credential status icon, filled / outlined) carries state in colour and shape; the proposal is the suite's header text slot instead (e.g. `Private queries` as a text link to the credential modal).
- **A/B (§12):** only the graded dial and a date-window framing of a figure apply to Legend; stewardship stillness outranks any variant.

**Typography:**
- `--heading: 'Satoshi', 'DM Sans', sans-serif` — wordmark, product name, key labels (700)
- `--sans: 'DM Sans', sans-serif` — UI, body copy (300/400/500)
- `--mono: 'IBM Plex Mono', monospace` — addresses, TXIDs, values, table cells (400/500)

**Structural:**
- Border weight: `0.5px`. Card radius: `10px`. Button radius: `8px`. Modal radius: `12px`.
- Theme toggle transition: `0.35s` simultaneous on all token properties.

---

## Status page — `refueler.io/legend/status`

### What the status page is

A public, unauthenticated page showing three things: per-node operational status,
current privacy mode, and per-node canary status. Nothing else. The page exists so
users can understand the current state of the infrastructure without querying the
infrastructure to find out.

It is not a monitoring dashboard. It is not a metrics surface. It does not show
query volumes because no query volumes are recorded. It does not show traffic graphs
because the architecture produces no traffic data to graph.

The established pattern is `share.refueler.io/status`. Legend's status page inherits
that structure and adds the privacy mode indicator and canary section beneath it.

---

### Page structure

Three sections, top to bottom:

1. **Privacy mode** — single line across the top; the most operationally relevant
   signal for a user who has arrived because something felt wrong
2. **Node status** — per-node reachability and chain sync height; the operational layer
3. **Canary status** — per-node canary health; a different kind of claim, visually separate

Privacy mode sits above node status because it is the user's question, not the
operator's. A user arriving at this page wants to know: *is this safe to use right now?*
Privacy mode answers that. Node status explains why. Canary status says something
categorically different and is separated accordingly.

---

### Section 1 — Privacy mode

Single line. DM Sans 400. `--text-primary`.

Five states, exact strings (updated Legend-7B for five-node topology):

| State | String | Colour |
|---|---|---|
| Full splitting | `Full splitting active — four nodes operational.` | `--text-primary` |
| Reduced splitting (one offline) | `Reduced splitting — one node offline.` | `--text-primary` |
| Reduced splitting (two offline) | `Reduced splitting — two nodes offline.` | `--text-primary` |
| Sub-quorum | `Reduced availability — credential issuance paused. Queries available.` | `--text-secondary` |
| Rotation in progress | `Credential rotation in progress — queries available, new credentials paused.` | `--text-tertiary` |

**The "Single node" state is retired.** With five nodes (four full participants plus a warm
standby), a single surviving node is a sub-quorum state, not a distinct UI mode with its own
string. The **Sub-quorum** state replaces it: fewer than three FROST share-holders operational.
Credential issuance halts at sub-quorum; queries on surviving nodes continue; Node D warm
standby promotes immediately if available.

The string changes when node reachability or mint state changes. No animation. No
colour change between full splitting, reduced splitting, or rotation states — all
are operationally normal. Sub-quorum acquires `--text-secondary` (not amber, not red)
because it is a factual reduction requiring attention, not a confirmed failure requiring
alarm. Rotation in progress acquires `--text-tertiary` — it is a background ceremony.

**Note for build:** the status page must surface **per-canary time-to-expiry** continuously
in sub-quorum state. The incident protocol (§3D) requires the operator to know the expiry
deadline in real time. The status page is the mechanism that surfaces this. No new design
token is required; the existing canary expiry countdown serves the purpose. Ensure the
countdown is rendered for all four full-participant nodes when sub-quorum is active, not
suppressed.

Beneath the privacy mode string, in `--text-tertiary`, a one-line description that
does not change with state:

`Your browser selects which nodes handle each stage of your query. This page reflects
current node availability.`

---

### Section 2 — Node status

Inherits `share.refueler.io/status` layout. Five node cards (four full participants A–D,
one cold standby E) in a row (desktop); stacked (mobile). Card border `--border`. Card
radius `10px`. Card background `--surface`.

**Node E** displays with a distinct label: `NODE E  ·  STANDBY`. Chain height shown;
no canary block in the canary section (Node E holds no FROST share and publishes no canary).
Node E's card uses `--text-tertiary` for its status label — it is always `Chain only`, never
`Live` (it does not serve queries). This distinguishes it visually from the four active nodes
without introducing a new token or alarming colour.

**Per-node card contents (active nodes A–D):**

```
Node A · Falkenstein, DE          [Live]
Chain height: 906,412
Last seen: 4 seconds ago
```

**Per-node card contents (Node E, cold standby):**

```
Node E · Standby                  [Chain only]
Chain height: 906,412
Last seen: 4 seconds ago
```

**Label:** Node letter and city only (or `Standby` for Node E). No IP addresses. No
provider names in the user-facing status page (provider names appear in the privacy
explainer modal and contract materials — not on a page a user checks under stress).

**Status badge:** `Live` or `Unreachable`. DM Sans 500.
- `Live` — `--text-primary`. No background. No colour treatment.
- `Unreachable` — `--text-secondary`. No background. No red. Factual, not alarming.

**Chain height:** comma-formatted integer. IBM Plex Mono 400.

**Last seen:** relative time string. `Just now` / `N seconds ago` / `N minutes ago`.
Updates on page refresh only — the status page is not a live dashboard.
No auto-refresh. A user who wants fresh data refreshes the page.

**What the card does not show:**
- Query response time / latency
- Memory or CPU utilisation
- Inbound or outbound traffic
- Number of active connections
- Any metric that could reveal query load patterns

These are absent because they do not exist as logs, and because their absence is
part of the product's honest scope. The status page does not pretend they exist
and choose not to display them.

---

### Section 3 — Canary status

Visually separated from Section 2 by a full-width rule (`--border`, `0.5px`).
A typographic section header above the rule:

`Warrant canaries`
DM Sans 500. `--text-secondary`. Not a heading hierarchy element — this is a label.

The canary section is categorically different from the operational section. Node
reachability is about whether the infrastructure is running. Canary status is about
whether the infrastructure is under legal compulsion. These are different claims.
Sharing visual language between them would imply that a dead canary is an operational
incident. It is not. Separation is the correct design.

**No custom icon at v1.**

**Per-node canary display:**

Each full-participant node's canary is displayed as a single typographic block. Four blocks
(Nodes A, B, C, D), same left-to-right order as the node cards above. Node E has no canary
block — it holds no FROST share and publishes no canary. This is structural, not an omission;
the status page does not display a "missing" canary for Node E.

```
NODE A  ·  CANARY
Signed at block 906,412
Expires in 51 hours
```

- `NODE A  ·  CANARY` — IBM Plex Mono 400. Small caps rendering via
  `font-variant: small-caps`. `--text-secondary`. This is the label line.
  The middot is the same separator used in the result status line — consistent
  with the rest of Legend's typographic system.
- `Signed at block [height]` — IBM Plex Mono 400. `--text-primary`.
  Block height comma-formatted.
- `Expires in [N hours/minutes]` — DM Sans 400. `--text-tertiary`.
  Counts down to the 72-hour expiry window. No seconds display. Hours until
  fewer than 1 hour remain; then minutes.

**Live canary — no colour.** A valid canary is the expected state.
The expected state needs no visual emphasis. Its absence is the signal.

**Expired canary — muted amber only.**

When a canary has expired, the label line becomes:

```
NODE A  ·  CANARY  ·  EXPIRED
```

The word `EXPIRED` appended after a second middot. IBM Plex Mono. Small caps.
Colour: `--canary-expired: #B8860B` (Paper) / `#C9A227` (Carbon).
These are muted amber values — neither orange nor yellow. Amber signals
attention required. It does not signal breach.

The body lines change to:

```
Last signed at block 906,412
Expired [N hours] ago
```

`Expired [N hours] ago` in the amber value. Body lines only — the typography
shifts; nothing else does. No icon. No border change. No background highlight.
No red. No pulse animation. No modal triggered.

**Why amber and not red:**
A dead canary is not confirmed bad news. It may be a node maintenance event,
a publication failure, an operator error. Red communicates certainty about a
negative outcome. Amber communicates: something has changed; pay attention.
The status page states what it knows. The user draws the conclusion.

**FROST integrity note (status page only):**
Beneath the three canary blocks, in `--text-tertiary`, DM Sans 400, one line:

`Each canary is signed by a 3-of-4 threshold signature across separate nodes.
A single compromised node cannot produce a valid canary statement.`

This is the one piece of canary architecture that belongs on the status page
for non-technical users who want the plain version. The full technical detail
is in the privacy explainer modal (Section 5 of this spec) and in Enterprise
contract materials.

---

### Token additions for canary expired state

Two new tokens, scoped to `.theme-paper` and `.theme-carbon`:

```css
/* Paper */
--canary-expired: #B8860B;

/* Carbon */
--canary-expired: #C9A227;
```

No other status-page-specific tokens. All other values inherit from the existing
Refueler token set documented in the Design tokens section of this spec.

---

### What the status page explicitly does not show

This list is part of the spec, not editorial commentary. Build sessions must
not add these without a new spec session:

- Query volumes — no logs exist to count them from
- Traffic graphs — no traffic data is retained
- Response time or latency metrics — these would reveal query load patterns
- Error rate logs — errors are transient; none are stored
- Node CPU, memory, or storage utilisation — operational tooling only, not public
- Historical uptime percentages — not calculated, not stored
- Canary publication history beyond current state — the GitHub mirror is the
  historical record; the status page shows current state only

The status page knows three things: reachability, chain height, canary state.
It shows those three things. It stops.

---

### URL and navigation

`refueler.io/legend/status` — static Eleventy page.
Linked from the Legend page footer only. Not in nav. Not linked from the SPA chrome.
The degraded mode banners (Section 7 of `legend-copy-index.md`) do not link to
it — a banner is a functional notice, not a navigation element.

The status page is for users who know to look for it, not a surface pushed
at every user. Enterprise clients receive the URL in their contract onboarding.
Free-tier users find it in the footer.

---

*"Nothing stops this train."*
