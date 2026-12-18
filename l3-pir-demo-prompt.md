# L3 — The PIR demo: a toy you can watch

Session L3 of the Legend December queue (Tue 22 Dec, or sooner). Build session: no Legend code.
Folder: `refueler.io` (`/Users/rajeshtaylor/Documents/refueler.io`). Model: Sonnet.

## Read first
- `refueler-legend/CLAUDE.md` and the top three entries of `SESSIONS.md` (L2, L5, Multi-18 / L1)
- `refueler-legend/legend-scope.md` → "Open evaluation — BitcoinPIR" (the L2 recommendation, not locked)
- `refueler-legend/legend-articles-list.md` → N3 (its beats are what this demo must support)
- The refueler.io notes template and its CSS, so the demo reads as part of the site (Paper and Carbon)
- `~/.claude/CLAUDE.md` → Encryption rule

## What to build
A small page on refueler.io, not Legend code. Two-server XOR PIR (Chor, Goldreich, Kushilevitz and
Sudan, 1995) over a table of **made-up** balances (no real addresses). Three stages the reader steps
through:
1. **Plain lookup.** You pick a row; the one server sees which row. Show what it learns.
2. **Split by prefix.** The role split Legend's current plan uses: the server sees a group of rows, not
   yours. Then let the reader look up three rows of one made-up wallet, and show that only one wallet
   fits all three groups. Hiding one lookup in a crowd does not hide a set. (Someone watching the
   wire sees who asked and when, not the contents: the connection is encrypted. Don't say otherwise.)
3. **Two servers, PIR.** You pick a row. The browser makes a random selection mask, sends it to
   server 1, and sends the same mask with your row flipped to server 2. Each server XORs the rows
   the mask selects and answers. The browser XORs the two answers and gets your row. Show each
   server's request (random-looking), its answer, and the combination.

   End the stage with a **"What if the two servers talk?"** switch that puts the two requests side by
   side and reveals the row. Then the fix Legend would use: make each row a group, so even
   then they learn a group. One switch, two states.

Then a short **"What this does not hide"** panel: your IP and when you asked (Tor's job); that you
asked at all; anything you click next that isn't private; and the one assumption, **"neither server learns which row
unless the two servers share notes."** Why that means two separate companies. One line that
one-server PIR exists, at a cost in bandwidth and computing. One line that enclaves are a different
approach and what they trust instead (the chip maker, whoever signs upgrades). Credit and link
BitcoinPIR (bitcoinpir.org) as the project already running a public demo.

## Rules
- **Fresh randomness per query.** Masks come from `crypto.getRandomValues`, a new one for every
  query, never cached or reused. A reused mask lets a server compare two requests and learn
  which rows differ. Test that each query draws new random bytes (spy on the random source). Don't test
  that masks never repeat: on a tiny table they sometimes will, by chance, and that is safe. Optional teaching
  toggle: "reuse the mask" shown as the broken case. Label it clearly as broken.
- **Known-answer tests**: for fixed masks, fixed table and fixed row, the exact requests, answers
  and recovered row. Plus property tests: every row recovers; each server's request alone is
  uniform over masks (check every mask exhaustively on a tiny table, so the test can't flake).
- No hand-rolled crypto beyond the XOR itself; no keys are needed. If you add any encryption,
  stop and check the encryption rule first.
- The servers in the demo are simulated in the page (clearly labelled "simulated"), not real
  services. No network calls, no analytics, no cookies.
- **Copy rules** (`legend-ux-language.md` §1): never "anonymous"; never PIR or "no logs" without its
  assumption; no exclamation marks; nothing unbuilt in the present tense; Legend appears only as
  research. No partner, operator, contact or price named anywhere.
- Say it is a toy: the table is tiny, the request is as long as the table, and real systems use
  cleverer schemes (distributed point functions) so requests stay short.
- Works without JavaScript frameworks; keyboard and screen-reader usable; readable on a phone.

## Done when
The page builds, its tests pass, it previews locally in the site's styling, and a short note says
which of N3's beats it supports. Then: a SESSIONS.md entry in refueler-legend, the progress board
refreshed, and the next prompt (L4, finish N1). Commit only when Rajesh asks.
