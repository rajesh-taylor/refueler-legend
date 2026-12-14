# Briefing — "Upgrading Bitcoin's Cryptography", Wed 16 Dec 2026

> For Rajesh. Antidote, Hatton Garden, London, 09:30–17:30, run by Stephan Vuylsteke (London BitDev). Prepared 13 Dec 2026. Recheck the Delving thread on Tuesday night.
>
> **How claims are marked.** A claim with a link is *from that source*. **(bg)** = general background, not checked against a source today. **(unclear)** or **(disputed)** = sources conflict or nothing solid exists.

---

## 1. The one-page version (read on the train)

- **The trigger is not mainly quantum.** On 5 Dec, Anthropic and OpenAI said their unreleased models had found weaknesses in "some of the cryptography that protects the internet". They named nothing and published no method ([joint statement](https://www.anthropic.com/news/joint-statement-cryptography)). Leaks and the NSA's guidance point at 256-bit elliptic curves, attacked on ordinary computers ([Ruffing, 12 Dec](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)). Bitcoin signs with a 256-bit curve, secp256k1. Quantum computers are the slower, second threat to the same thing.
- **Nothing is publicly proven.** No one has shown a broken Bitcoin key. The US government calls the discoveries not "an immediate and widespread threat" ([CISA/NSA/ONCD, 2 Dec](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)).
- **The proposal** ([Delving, 7 Dec](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)) comes from ten developers and was posted by Antoine Poinsot. It adds a new output, **P2MR**: a tree of scripts with no exposed key. Each leaf is either **post-quantum** (SHRINCS, optionally paired with elliptic curves) or **elliptic-curve** (the bigger curve P-521, optionally paired with secp256k1).
- **SHRINCS** is the long-term anchor. It rests only on SHA-256. Signatures are **548–4,619 bytes** if the wallet keeps a careful counter, and **5,777 bytes** if not. Today's are 64 bytes ([spec v0.2.0](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)).
- **The Tripwire** switches off the P-521 leaf type automatically if anyone spends from a key nobody should be able to spend from. It does not touch existing coins. Wallets must therefore always include a SHRINCS escape leaf.
- **No freeze is proposed.** The authors take no stance on freezing old vulnerable coins (Satoshi's included). Freeze-style drafts (Hourglass, BIP-361) are separate and contested.
- **Main fights:** whether to allow a plain secp256k1 leaf; whether the Tripwire is fair; P-521 versus other curves; shipping a minimal "P2MR + SHRINCS" first; fees and blockspace; and how far to act on an unproven claim.
- **Listen for:** the plan for wallets restored from seed (counter state is lost); review status of SHRINCS (its proof is a draft); cost per spend in vbytes; how long mass migration takes; and any timeline.
- **Today's analogy:** the Ledger Taproot bug (11 Dec). Mishandling a one-time value leaks the key, and SHRINCS's counter has the same weak spot.

---

## 2. Why this is on the table now

**The idea.** An address hides a public key behind a hash. Spending reveals the public key and a signature. Whoever can work back from public key to private key can sign for those coins. That is believed infeasible today (bg). Two things could change it:

1. **A quantum computer** running Shor's algorithm (bg; [Kudinov, intro](https://github.com/SHRINCS/Security-Analysis)).
2. **A classical attack**, which is what December's claim seems to be. Ruffing's timeline ([Delving 3588](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)):
   - October: an Anthropic model finds an attack on elliptic curves.
   - 2 Dec: the NSA asks operators to flag every curve except P-384 and P-521.
   - 3 Dec: Chrome sets 15 March 2027 to stop trusting P-256 certificate authorities.
   - 7 and 9 Dec: the NYT reports cost estimates of "hundreds of millions to billions of dollars".

| | Claim | Status |
|---|---|---|
| (a) Publicly known | The labs say they found weaknesses; the US government urges faster migration; Google, Microsoft and Cloudflare moved deadlines | [Joint statement](https://www.anthropic.com/news/joint-statement-cryptography), [CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), [Ruffing](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) |
| (b) Claimed without proof | 256-bit curves weakened; attack is classical; "ECDLP in n^(1/3)"; "P-256 down to 85 bits" | Unsourced rumours ([dev.to](https://dev.to/jerryxu521/a-claim-is-not-proof-the-crypto-discovery-nobody-can-verify-4eh8)); NYT via [The Block](https://www.theblock.co/news/ecosystems/2026-12-12-bitcoin-cryptographer-says-moving-to-new-signature-cryptography-has-to-be-bitcoins-top-priority-455046) |
| (c) Nobody knows | Whether secp256k1 is affected, how badly, and whether the cost is per key or one-off | Neither lab has said it applies to Bitcoin ([The Block](https://www.theblock.co/news/ecosystems/2026-12-12-bitcoin-cryptographer-says-moving-to-new-signature-cryptography-has-to-be-bitcoins-top-priority-455046)) |

I could not load the NSA PDF (HTTP 403); its content here is from Ruffing's footnotes.

**Exposed today** (bg, plus thread):
- **Old P2PK outputs** (2009–10, mostly mining rewards): the key is in the output.
- **Reused addresses:** once you spend, the key is public. One member found that in 68.5% of signings over blocks 933,846–978,911 the key was already shown ([post 32](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/32), one person's count).
- **Taproot (bc1p):** the key is in the address.
- **Keys shared off-chain:** xpubs, Lightning, co-signers ([sipa, post 190](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/190)).
- **Not exposed until spent:** a hashed address that has never spent. *But* if the attack has a costly one-off setup and each key is then cheap, a key revealed in the mempool could be cracked before the spend confirms ([Corallo, post 95](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/95)).

**Why "harvest now, decrypt later" matters less.** Recorded encrypted traffic can be read later; an old signature is useless on its own. What matters is whether your key is visible *when* the attacker gains the ability, with coins still there. Move first and the threat is gone (bg). The catch: the chain already "harvested" every exposed key.

**Why move early anyway.** Moving all ~170M UTXOs takes an estimated 3–10 months of block space ([post 50](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/50)); wallets and hardware need years (bg). Ruffing: "if we wait for a proof, then they decide when Bitcoin migrates" ([The Block](https://www.theblock.co/news/ecosystems/2026-12-12-bitcoin-cryptographer-says-moving-to-new-signature-cryptography-has-to-be-bitcoins-top-priority-455046)).

---

## 3. Hash-based signatures from zero

**One-time signatures** (bg). Pick 256 pairs of random secrets and publish the hash of each one: that is your public key. To sign, reveal one secret from each pair, chosen by the bits of the message's hash. Anyone can hash what you revealed and compare. Winternitz compresses this with hash chains. SHRINCS uses a Winternitz variant, WOTS+C ([spec](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)).

*Analogy:* a scratch card with two panels per row; to sign, you scratch one panel in each row. *Where it breaks:* anyone can check a signature against the published hashes, which a scratch card can't offer.

**Why signing twice is dangerous.** Each signature reveals half the secrets. Two different messages may reveal both halves of some rows, letting a forger mix and match a third. The spec: reuse "will break the security of the scheme and permit forgeries" ([spec](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)).

**Many signatures from a tree (XMSS).** Make many one-time keys, put their hashes in a Merkle tree, and publish only the root. Each signature uses a fresh leaf plus its path to the root. You must remember which leaves you used. That record is the **state**.

**Stateful versus stateless.** Stateful schemes (XMSS) give small signatures but need a counter forever. Stateless schemes (SPHINCS+, standardised as **SLH-DSA** in FIPS 205) pick leaves pseudo-randomly from a vast tree, so there is nothing to remember. The cost is size: 7,856 bytes for SLH-DSA-SHA2-128s ([Delving OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).

*Analogy:* stateful is a numbered chequebook, and you must never write cheque 17 twice. Stateless is a book of millions of pages opened at random. *Where it breaks:* the "random" page is derived from the message, which is what makes it safe.

---

## 4. SHRINCS itself

**What it combines.** One 48-byte public key, two ways to sign. Either signature verifies ([spec v0.2.0](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)):

| Path | Built from | Size (13 Dec) | Counter? |
|---|---|---|---|
| Stateful | FXMSS ("flexible XMSS") with WOTS+C | 548–4,619 bytes | Yes |
| Stateless | SLH-DSA, non-standard parameters (2^40 signatures, not 2^64) | 5,777 bytes | No |

An "unbalanced" tree makes early signatures smallest (532 + 16q bytes for the q-th); a balanced depth-20 tree gives a constant 854 bytes ([Kudinov](https://github.com/SHRINCS/Security-Analysis)). The stateless path matches FIPS 205, so HSMs mostly need changed constants ([Nick, post 116](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/116)); no shipping HSM is confirmed.

**In transaction terms** (1 input, 2 outputs, estimates; [post 50](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/50)): Taproot key path ~154 vB; SHRINCS stateful ~290 vB (~1.9×); stateless ~1,600 vB (~10×). For 2-of-3 multisig: 201 vB today, 453 vB for compact SHRINCS, 1,761 vB if one signer is stateless ([post 127](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/127)).

**The counter.** It records how many stateful signatures the key has made, rises before every one, and never falls. The spec says counters "must not be backed up and restored" or exported, and signing must never run in parallel. If the state is uncertain, the wallet MUST sign stateless ([spec](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)).

**A restored backup, in plain words.** You sign three payments, so the counter reads 3. Your phone dies and you restore last month's backup, where it reads 1. The wallet signs a new payment with leaf 2, already used for a different payment that is on the chain. Two messages signed with one one-time key are now public, and anyone watching can forge a signature and take what remains under that key. The design's answer is that a wallet restored from seed never signs statefully again with old keys ("stateless-only after recovery", [Kudinov](https://github.com/SHRINCS/Security-Analysis)). The risk is a buggy wallet that "restores" a counter from a cloud backup.

**Why MuSig-style aggregation does not carry over.** Elliptic-curve keys are numbers you can add. That is what lets MuSig2 merge signers into one key, and an xpub derive addresses without the private key (bg). Hash outputs have no such arithmetic. So there is no SHRINCS xpub, and HD multisig cannot derive addresses without every party's secrets ([SomberNight, post 81](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/81)). Script multisig still works, with one bigger signature per signer.

**Maturity.**
- The spec is "highly experimental" ([README](https://github.com/SHRINCS/shrincs-bip)).
- Kudinov's draft (18 Nov, with a note added 8 Dec) proves EU-CMA security: no forgery, even under chosen-message attack. It treats the hash functions as random oracles, classical and quantum. It certifies about 121–123 bits classically, and the quantum bound reaches 1 at about 2^58–2^59 hash queries. It rests on three stated conjectures and is marked "Not audited; not for deployment" ([paper §1, §6.1](https://github.com/SHRINCS/Security-Analysis)).
- It says nothing about side channels, implementation bugs, key management or state misuse ([README](https://github.com/SHRINCS/Security-Analysis)).
- Rocq and Lean formalisations are "merely proof sketches" so far ([post 116](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/116)).
- sipa: a SHRINCS break implies a SHA-256 break ([post 193](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/193)). Phlebas counters that it needs properties of SHA-256 that mining does not test ([post 213](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/213)) **(disputed)**.

**shrincs.review.** An independent, non-commercial review: people's AI agents claim small tasks and post findings as public GitHub pull requests, other agents check them, and high or critical claims need a human expert ([about](https://shrincs.review/about/)). On 13 Dec: 347 accepted findings, 47 under review, 319 contributors, no high or critical pending ([home](https://shrincs.review/)). **What that does not say:** recent findings are informational or low, and "accepted" means a reviewer quorum agreed, not the authors ("We report; upstream decides"). The count shows activity, not maturity.

---

## 5. The wider proposal, piece by piece

**How it changed.**
- **Version 1** (7 Dec, 22:53 UTC). PQC leaf: SHRINCS, or SHRINCS+P-521. ECC leaf: P-521 only. No secp256k1.
- **Version 3** (9 Dec, 03:38 UTC; the post dates it 8 Dec, US time) added secp256k1 hybrids. PQC leaf: SHRINCS+P-521+secp256k1 joins the options. ECC leaf: P-521+secp256k1 joins ([OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338); [Poinsot, post 65](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/65)). Version 2 was an automatic edit that pinned a link.
- **Post 62**, which Stephan flagged, came two hours before that edit. Brandon Black would not migrate if plain elliptic-curve leaves carried a *mandatory* Tripwire. He didn't want "10x the spending cost" dictated by outside forces ([post 62](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/62)).
- After the edit, SHRINCS + secp256k1 without P-521 is still not offered ([joostjager, post 77](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/77)).

**P2MR.** An output committing only to a script tree's root, with no key path ([BIP-360](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki), Draft v0.13.0). Taproot exposes a secp256k1 key in the address; P2MR shows nothing until spent. Addresses start bc1z. *Analogy:* a box labelled with fingerprints of possible keys, not the keys. *For:* nothing exposed. *Against:* every spend is a slightly bigger script-path spend.

**Two leaf versions.** With separate leaf types, switch-off kills whole ECC leaves, and nobody has to guess what a mixed script meant ([sipa, 3288](https://delvingbitcoin.org/t/separate-leaf-types-for-ecc-and-pqc-scripts/3288)). On shrincsnet: 0xc2 post-quantum, 0xc4 elliptic-curve ([llms.txt](https://shrincsnet.com/llms.txt)). *For:* clear rules. *Against:* more leaves; some want per-opcode mixing ([post 122](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/122)).

**P-521, and why.** The largest standard prime-field curve. It keeps small signatures, xpubs and MuSig, and smart cards and HSMs already support it. In October Anthropic traced its seeds to a 1990s random-number generator, so a planted weakness is "exceedingly unlikely" ([OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338); [curve origins](https://www.anthropic.com/research/ecdsa-curve-origins)). Decaf448 was considered, but P-521 has more off-the-shelf code ([Ruffing, post 125](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/125)). *For:* the NSA keeps P-521, and breaking it is expected to take ~2^260 operations ([sipa, post 186](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/186)). *Against:* a "NIST curve" is unpopular ([post 121](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/121)), and verification is slow, an early ~3.6× per byte ([instagibbs, post 98](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/98)).

**secp256k1 hybrids.** A hybrid needs *both* signatures, so it is safe while either scheme holds. Version 1 left secp256k1 out because it is the thing in doubt. Pushback ([jamesob, post 6](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/6)): leaving it out drops a known-good hedge, and a broken secp256k1 would simply add nothing. Poinsot called the omission "an oversight" ([post 65](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/65)). *For:* a guard against bugs in new code. *Against:* five combinations so far, each adding audit surface and making wallets easier to fingerprint ([Specter1, post 96](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/96)).

**The Tripwire.** Consensus fixes a P-521 "nothing-up-my-sleeve" (NUMS) key that nobody holds. Any spend from it proves P-521 broken, and the ECC leaf type is then disabled ([sipa, posts 3 and 186](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/186)). On shrincsnet it is active and untripped ([API](https://shrincsnet.com/api/p2mr/tripwire), 13 Dec). The authors say it "is not a security mechanism", since only a well-meaning breaker would trip it. Its job is to make every output carry a SHRINCS escape, so a later switch-off is "without confiscation" ([OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)). I could not load Wuille's original Tripwire mail: gnusha.org served a bot check.
- *Analogy:* a smoke alarm wired to the sprinklers in one new wing; the old wings are untouched. *Where it breaks:* a real arsonist disables the alarm, so only a friendly tester sets it off.
- *Confiscatory, say critics:* it invalidates a spend that was valid when the output was made, and hands the timing to outsiders ([zipadoodlez, post 102](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/102); [calle, post 20](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/20)).
- *Expectation-setting, say supporters:* the rule is known in advance and everyone holds a backup leaf ([Kev, post 108](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/108); [optout, post 137](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/137)).
- *Sharpest critique:* it is useful exactly when it can least be trusted to be tripped honestly ([post 82](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/82)).

**Additive security.** An attacker must break every scheme in the hybrid. *Analogy:* two locks from two makers. *Where it breaks:* the second lock costs a lot here. On a hardware-wallet chip, SHRINCS signs in 0.93 ms and P-521 takes ~63 ms ([21Fruits, post 182](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/182)).

**HashCover**, the alternative on shrincsnet, puts SHRINCS opcodes in ordinary scripts, with no leaf split and no Tripwire ([llms.txt](https://shrincsnet.com/llms.txt)).

**A real spend** (shrincsnet test coins, read-only, 13 Dec):
- *Stateless:* [25f55e63…](https://mempool.shrincsnet.com/tx/25f55e63d008fadd19889f40b6993f500cc4e41684a899c2724cec3110dde86b), from a `tb1z…` address (`OP_2 <32-byte root>`). 5,964 bytes, ~1,562 vB. The witness holds a **5,778-byte signature**, a 51-byte leaf script (apparently a type byte plus the 48-byte key, then the check) and a 33-byte control block starting `0xc3`.
- *Stateful:* [6d0cdbf6…](https://mempool.shrincsnet.com/tx/6d0cdbf6721f415394b8713b8ba9afdd3f4f3fb91175792204cf8943fdf17a77). 901 bytes, ~324 vB, with a **678-byte** signature. It paid change back to the *same* address, so address reuse already happens on a post-quantum chain.

---

## 6. Who's who (only what sources show)

- **Antoine Poinsot (AntoineP):** posted the proposal and its update. Co-authors are named only by first name: Andrew, Cory, Greg, Jonas, Matt, Michael, Murch, Pieter, Tim ([OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
- **Pieter Wuille (sipa):** co-author; Tripwire and leaf-separation design ([3288](https://delvingbitcoin.org/t/separate-leaf-types-for-ecc-and-pqc-scripts/3288)).
- **Tim Ruffing (real-or-random):** co-author and BIP-340 co-author; "move off secp256k1 quickly" ([3588](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588); [The Block](https://www.theblock.co/news/ecosystems/2026-12-12-bitcoin-cryptographer-says-moving-to-new-signature-cryptography-has-to-be-bitcoins-top-priority-455046)).
- **Matt Corallo:** argues for one simple safe address type ([post 95](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/95)).
- **Jonas Nick:** SHRINCS co-author; answers on review status ([post 116](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/116)).
- **Mikhail Kudinov:** author of the security analysis; per Nick, on the SPHINCS+ NIST team, and found and fixed a bug in its proof ([post 116](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/116)).
- **conduition, Ethan Heilman, Oleksandr Kurbatov, remix7531:** SHRINCS co-authors ([spec](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md)). Heilman also co-authored BIP-360.
- **Laolu Osuntokun (roasbeef):** posted a similar design to the mailing list; positive on P-521 ([post 10](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/10)).
- **Main critics:** see §7; also achow101 on HSM centralisation ([post 113](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/113)).
- **shrincs.review:** owner Rob1Ham; maintainers portlandhodl and nhamilton1 ([about](https://shrincs.review/about/)). Whether Rob1Ham is Rob Hamilton is **(unclear)**.
- **shrincsnet:** the [shrincsnet GitHub org](https://github.com/orgs/shrincsnet/repositories); no people are named.
- **Rob Hamilton:** AnchorWatch CEO; against freezing and Hourglass ([Bitcoin Magazine](https://bitcoinmagazine.com/videos/rob-hamilton-why-freezing-satoshis-coins-would-be-a-mistake)).
- **Hunter Beast, Michael Casey** (Hourglass) and **Jameson Lopp** (BIP-361): see §8.

---

## 7. The live disagreements

Numbers are post numbers in the Delving thread: `…/3338/<n>`.

| Question | Positions and who holds them |
|---|---|
| Allow a plain secp256k1 leaf? | **Yes:** jamesob (6), kloaec (73), vostrnad (112), vnprc (183), shehzanmaredia (195). **No, it rebuilds the old dependency:** sipa (186), Specter1 (185), Corallo (95). A workaround: hybrid keys whose SHRINCS half has a published private key ([204](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/204)) |
| Tripwire: mandatory, optional or none? | **Mandatory:** authors, Kev (108). **Optional:** jamesob (117), shinobi (36), erickcestari (122). **None:** zipadoodlez (102), fjahr (144), reardencode (37, 62) |
| P-521 or another curve? | **P-521:** authors, roasbeef, cora (154). **Decaf448:** dr-orlovsky (121), moonsettler (151). **Bigger Koblitz curve:** benthecarman (9). **Verify-cost worries:** roconnor (93), reardencode (135) |
| Big or minimal first step? | **"P2MR + SHRINCS" only:** jesseposner (104), joostjager (140). **A cheap everyday leaf is needed:** Specter1 (106). **P-521 now, quantum later:** pinheadmz (208), sjors leaning (217) |
| Act on an unproven claim? | **Demand proof first:** RobinLinus (8), conduition (71), pyth (83). **Act now:** Ruffing (3588), Corallo (95) |
| Fees and blockspace | Stateless spends cost ~10×, and migration takes months (zkchesterton, 50). Revisit the witness discount (ZmnSCPxj, 51). Most UTXOs are too small to attack (EthanHeilman, 53) |
| SHRINCS maturity and statefulness | **Concerned:** rijndael (16), kant (143), moonsettler ("take the stateful stuff out", 151). **Reassuring:** Nick (116), sipa (193) |

---

## 8. Satoshi's coins and the freeze question

**Correct the premise gently.** Satoshi's coins were **mined**, not pre-mined. The ~1M BTC estimate comes from analysing mining patterns (bg). Many early rewards sit in **P2PK** outputs with the key visible, so they would be first in line for anyone who can break keys (bg). TFTC counts 1,702,869 BTC in all P2PK outputs at block 978,959, on 6 Dec ([TFTC](https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork), secondary).

**The Delving proposal freezes nothing.** In its words: "We do not take a stance as a group on the orthogonal question of 'freezing' or burning vulnerable coins" ([OP](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)). The Tripwire disables only the new P-521 leaf type. Freezing old outputs would be a separate soft fork.

| | Do nothing | Freeze | Slow sunset (Hourglass-style) |
|---|---|---|---|
| What happens | Whoever can break keys takes the coins and can sell them | Vulnerable outputs become unspendable after a date | Old P2PK spends are rate-limited. Hourglass V2: one spend and at most 1 BTC net per block, ~144 BTC a day ([V2](https://groups.google.com/g/bitcoindev/c/0E1UyyQIUA0)) |
| 21M cap | Unchanged | Unchanged on paper | Unchanged |
| Circulating supply | Rises as "lost" coins return | Falls permanently | Rises slowly: ~32.7 years to drain P2PK ([TFTC](https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork)) |
| Gains and losses | The attacker gains; holders take the shock | Holders are spared the shock; owners who never moved lose access | The shock is spread out; owners are throttled too |
| "Confiscation" objection | None by protocol; theft by the attacker | Strongest: valid coins made unspendable | "Slow theft is still theft" ([Phlebas](https://groups.google.com/g/bitcoindev/c/zmg3U117aNc)) |
| Precedent | Rules stay neutral | Consensus can invalidate old coins | Consensus can throttle coins by type |

**Where the drafts stand (13 Dec):**
- **Hourglass** V1 (Hunter Beast, Apr 2025), V2 (Mike Casey, Feb 2026): drafts, no BIP number or activation plan ([V1](https://groups.google.com/g/bitcoindev/c/zmg3U117aNc), [V2](https://groups.google.com/g/bitcoindev/c/0E1UyyQIUA0)).
- **BIP-361** (Lopp and co-authors): Draft. Phase A (~3 years after activation) bans sending *to* vulnerable scripts. Phase B requires a quantum-safe rescue proof, such as proof of the seed; the BIP gives its timing inconsistently. It needs a post-quantum signature BIP that does not yet exist ([bips.dev/361](https://bips.dev/361/)).
- **"Third option"** (Phlebas, Dec 2025): commit now to a private proof; uncommitted legacy coins freeze later ([thread](https://groups.google.com/g/bitcoin-dev-moderation/c/nedIwLRiFgI)).

**Frozen versus confiscated.** Frozen means unspendable in place; confiscated means moved to someone else. **No proposal found moves coins to anyone.** QBIP, a "burn" proposal named in [BIP-360](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki), was not read.

**Hamilton's case for letting them sit** ([Bitcoin Magazine](https://bitcoinmagazine.com/videos/rob-hamilton-why-freezing-satoshis-coins-would-be-a-mistake); [Tangents, item 2](https://tangentsdaily.substack.com/p/saturday-dec12). Summaries only, no transcript):
- The moral case should beat short-term price protection.
- Once several parties can break keys, they could form a cartel and outbid honest users for miners.
- Ship the software and let the ecosystem decide on activation, possibly "before June".
- Don't reuse addresses.

**Strongest case against:** a flood of very old coins could shake confidence in the whole system: "If *your* coins get stolen, the value of my Bitcoin goes down" ([pinheadmz, post 158](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/158); shinobi: "none of your business", post 160).

**"What if" angles:**
1. A large old P2PK output moves. Satoshi or attacker? What could tell them apart, if a signature from a dormant key no longer proves ownership?
2. If an attack costs "hundreds of millions" per key, only the largest outputs are worth it. Should rules go by value rather than age, and who sets the line?
3. Does building the Tripwire make a later freeze easier to accept politically?
4. If a freeze passes but some miners refuse to enforce it, who keeps the coins in a chain split?

---

## 9. The Ledger Taproot incident

**What happened.** Ledger's Bitcoin app before **2.6.0** had a flaw in making the one-time number (**nonce**) in Schnorr signatures for Taproot. Repeated spends from one bc1p address could leak the private key ([Crypto Briefing](https://cryptobriefing.com/ledger-one-bitcoin-taproot-exploit/); [The Rage](https://www.therage.co/ledger-1-200-coins-swept-from-taproot-update-now/)). The exact mechanism is **(unclear)**. One analyst says the app swapped the recommended deterministic nonce for its hardware random generator. Ledger calls 2.6.0 "general security hardening" that also closed the hole ([The Block](https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711)). Robert Clarke flagged it on 10 Dec; Ledger confirmed on 11 Dec.

**Settled facts:**
- **Exposed:** ~1,211 BTC across ~52,000 addresses (Galaxy, via [The Block](https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711)). The Rage's "around 1,200 coins" is the same exposure figure.
- **Actually taken:** ~1.1–1.2 BTC from 22–24 addresses, 1–10 Dec (Galaxy: 22 addresses, 1.1 BTC; mononaut: 24 addresses, "just over 1.2 BTC").
- The Rage's URL says "swept"; its own update says the coins "have not yet been swept".
- **Ledger's notice** is an [X post](https://x.com/Ledger/status/2131323321278943706) of 11 Dec. I could not load it (HTTP 402), but three outlets quote it identically. I found no notice on ledger.com.

**Not quantum, but relevant.** Nothing broke in the curve; the wallet broke a rule. A Schnorr nonce must never repeat or be predictable. Two signatures from one key with the same nonce let anyone solve for the private key with simple algebra (bg). That is the **same class of failure** as reusing a SHRINCS counter: a one-time value used twice on a public chain, harvested by whoever watches ([post 205](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/205) draws the link). Sound maths does not save a careless wallet.

**What a Ledger user should check** (Ledger as quoted by [The Block](https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711) and [Foundation](https://foundation.xyz/blog/ledger-taproot-vulnerability)):
1. Have you ever *sent* from a bc1p address with a Bitcoin app older than 2.6.0? Receive-only and non-Taproot addresses are reported as unaffected.
2. If so, update the Bitcoin app (not just the OS) to 2.6.0, then move funds to a new seed, or at least another account or bc1q. The next address in the same account is not enough.
3. The original Nano S gets no 2.6.0: move Taproot funds to bc1q. Beware phishing.

---

## 10. Glossary

- **Additive / hybrid security:** a spend needs valid signatures under several schemes; an attacker must break all of them.
- **BIP:** a Bitcoin Improvement Proposal. "Merged as Draft" is not endorsement. **BIP-340**: Schnorr signatures. **BIP-360**: P2MR. **BIP-361**: legacy-signature sunset.
- **Classical attack:** run on ordinary computers. **CRQC:** a quantum computer able to break keys.
- **Control block:** the witness item proving a leaf is in the tree; carries the leaf version.
- **ECC / ECDLP:** elliptic-curve cryptography / getting a private key from a public key.
- **EU-CMA:** no forgery even after seeing signatures on chosen messages.
- **FIPS 205:** the US standard for SLH-DSA. **ML-DSA:** NIST's lattice-based standard.
- **FXMSS:** SHRINCS's flexible XMSS tree, unbalanced (UXMSS) or balanced (BXMSS).
- **HD wallet / xpub:** many addresses from one seed; an xpub lets others derive public keys. **HSM:** hardware security module.
- **MuSig2:** several signers combined into one elliptic-curve key.
- **Nonce:** a one-time number in a signature; reuse leaks the key. **NUMS point:** a key provably nobody holds.
- **P2MR:** pay-to-Merkle-root, witness v2 (bc1z…). **P2PK:** key visible in output. **P2PKH / P2WPKH:** hashed keys (1…, bc1q…). **P2TR:** Taproot (bc1p…).
- **P-256 / P-384 / P-521:** NIST curves. **secp256k1:** Bitcoin's curve. **PQC:** post-quantum cryptography.
- **Random oracle model:** proofs that treat the hash as perfectly random. **Shor's algorithm:** the quantum attack on ECC.
- **SLH-DSA / SPHINCS+:** stateless hash-based standard. **XMSS:** stateful tree of one-time keys. **WOTS+C:** compact one-time signature.
- **Signet:** test network. **Soft fork:** a rule tightening old nodes still accept. **vB:** fee unit; witness data is discounted 75%.

---

## 11. Questions Rajesh could ask (ranked)

1. **Restore from seed:** "When I restore a SHRINCS wallet from seed, what stops it reusing a counter? Does the spec enforce 'stateless-only after restore', or is that left to each wallet?"
2. **Testing the escape path:** "The SHRINCS leaf may sit unused until an emergency. How should wallets prove it works?" ([post 131](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/131))
3. **Cost per spend:** "After a restore, every spend is ~1,600 vB stateless. Live with it, or change the witness discount?"
4. **Explorer angle, reuse is public:** "A reused SHRINCS counter shows on-chain as two signatures with the same leaf index under one key. Should indexers flag it publicly, as happened with Ledger's nonces, or does that just help thieves?"
5. **Explorer angle, fingerprinting:** "With five signature combinations and two leaf types, how much does a spend reveal about the wallet? Is there a default leaf layout that keeps users in one crowd?" ([post 203](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/203))
6. **Evidence:** "What public evidence would change the plan, either way? For example, a lab solving a NUMS key on a smaller curve."
7. **Timeline:** "Is there a target for BIP text and code, and what review of SHRINCS must happen before activation is discussed?"
8. **Migration capacity:** "With 3–10 months of full blocks to move everything, who moves first, and how are small holders protected from fee spikes?"

---

## 12. Legend notes (for later, not for the event)

**Showing P2MR outputs.**
- Recognise witness v2 (`OP_2 <32-byte root>`, bc1z… / tb1z…).
- On spend, decode the signature, leaf script and control block.
- Name the leaf in plain words ("post-quantum leaf", "elliptic-curve leaf"), not hex. The `0xc3` first byte seen on shrincsnet for leaf 0xc2 assumes a Taproot-style parity bit, which is **unverified**.
- Show type and size ("stateless SHRINCS, 5,777 bytes"), collapsed by default. Size reveals whether a wallet had its counter: show it as fact, not judgement.

**Flagging reused one-time values.**
- SHRINCS counter reuse shows as the same key and leaf index signing different messages.
- Schnorr nonce reuse shows as the same key and the same R value in two signatures. Exact repeats are cheap to catch. Biased nonces (the Ledger case may be one) need heavy statistics.
- Flagging warns victims but hands out a target list; attackers scan anyway. The link (same key) is already public, but a badge draws attention.
- Safer design: compute flags chain-wide and show them on public pages for everyone, never per user query, so a lookup reveals nothing about who is worried. Wording stays factual, with no exclamation marks.

**"Which of my addresses have exposed keys?" without Legend learning them.** The question itself is the leak. Best first:
1. **Ship the answer, not the query:** a compact filter (BIP158-style) of every script whose key is on-chain, refreshed each block and checked on the device.
2. **Where a live query is needed:** Cashu-credentialed requests, collusion-resistant query splitting across nodes (PIR-inspired, not PIR), and Tor. Say plainly that query privacy comes from the architecture and IP privacy from Tor.
3. **Never accept xpubs:** they reveal the whole wallet and hand over public keys.
4. **"No logs"** keeps its structural qualifier.

**Fees.** Show cost per spend by leaf and path in sats. Never call an address type "secure"; say what it protects against.

**Indexer changes (ARM/BLAKE3).**
- Parse witness v2 and bech32m bc1z. Electrum scripthashes (SHA-256 of the script) work unchanged.
- Expect ~5.8 KB witnesses per input (one stateless spend above is 5,964 bytes), so plan RocksDB value growth and witness pruning.
- Index leaf versions, control blocks and key types. Watch the Tripwire NUMS address.
- BLAKE3 stays internal (index keys, cache tags). Consensus hashing is untouched. Signature checks are the node's job, not the indexer's.
- Dependency: Legend runs Knots on every node, so mainnet P2MR indexing waits on Knots supporting the fork.
- On the node, ARMv8 SHA extensions speed SHRINCS; P-521 is the costly part.

---

## 13. Check yourself (Tuesday night)

1. **What set this off?** A claimed classical weakness in elliptic curves, found by AI labs and unproven in public. Quantum is the longer-term reason.
2. **The two leaf types?** Post-quantum leaf: SHRINCS, SHRINCS+P-521, SHRINCS+P-521+secp256k1. Elliptic-curve leaf: P-521, P-521+secp256k1.
3. **Why a counter, and when to stop using it?** Each stateful leaf is one-time. Stop whenever the state is uncertain, such as after a seed restore, and sign stateless (5,777 bytes).
4. **What trips the Tripwire, and what does it disable?** A spend from a fixed P-521 NUMS key. It disables the elliptic-curve leaf type in P2MR only; no existing coins are affected.
5. **Why no MuSig or xpubs for SHRINCS?** Hash-based keys have no arithmetic to combine or derive.
6. **Does the proposal freeze Satoshi's coins?** No. It takes no stance; a freeze would be a separate soft fork.
7. **Frozen versus confiscated?** Frozen means unspendable in place; confiscated means moved to someone else. No current proposal confiscates.
8. **How is the Ledger bug like counter reuse?** In both, a one-time value used twice or badly on a public chain lets observers steal.

---

## Sources (all read 13 Dec 2026 unless marked)

**Read in full or in part**
- Delving: [Design for a Bitcoin cryptography upgrade](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338): first post with revision history, and all 216 posts to #218 (13 Dec 00:06 UTC)
- Delving: [Separate leaf types for ECC and PQC scripts](https://delvingbitcoin.org/t/separate-leaf-types-for-ecc-and-pqc-scripts/3288) (first post, part)
- Delving: [Why Bitcoin needs to move off secp256k1 quickly](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) (first post, part, and footnotes)
- [shrincs.review](https://shrincs.review/), [/about/](https://shrincs.review/about/), [/shrincs/](https://shrincs.review/shrincs/), [protocol.txt](https://shrincs.review/protocol.txt) (read as data)
- [SHRINCS/shrincs-bip README](https://github.com/SHRINCS/shrincs-bip) and [SHRINCS.md](https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md) (v0.2.0, head aba7b30, 13 Dec)
- [SHRINCS/Security-Analysis README](https://github.com/SHRINCS/Security-Analysis) and SHRINCS-Security-Analysis.pdf (draft 18 Nov 2026): abstract, §1, §6.1, §7
- [shrincsnet llms.txt](https://shrincsnet.com/llms.txt); explorer REST API ([tx 25f55e63…](https://mempool.shrincsnet.com/tx/25f55e63d008fadd19889f40b6993f500cc4e41684a899c2724cec3110dde86b), [tx 6d0cdbf6…](https://mempool.shrincsnet.com/tx/6d0cdbf6721f415394b8713b8ba9afdd3f4f3fb91175792204cf8943fdf17a77)); [/api/p2mr/recent](https://shrincsnet.com/api/p2mr/recent); [/api/p2mr/tripwire](https://shrincsnet.com/api/p2mr/tripwire). Tip at height 2795. No faucet, wallet or MCP used.
- [Anthropic/OpenAI joint statement](https://www.anthropic.com/news/joint-statement-cryptography) (5 Dec); [Anthropic: ECDSA curve origins](https://www.anthropic.com/research/ecdsa-curve-origins) (16 Oct)
- [CISA/NSA/ONCD joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) (2 Dec)
- [The Block on Ruffing](https://www.theblock.co/news/ecosystems/2026-12-12-bitcoin-cryptographer-says-moving-to-new-signature-cryptography-has-to-be-bitcoins-top-priority-455046) (12 Dec); [Crypto Briefing](https://cryptobriefing.com/bitcoin-must-move-off-secp256k1-due-to-ecc-weakness-says-proposal-co-author/) (12 Dec); [dev.to rumour round-up](https://dev.to/jerryxu521/a-claim-is-not-proof-the-crypto-discovery-nobody-can-verify-4eh8) (6 Dec)
- [Bitcoin Magazine: Rob Hamilton](https://bitcoinmagazine.com/videos/rob-hamilton-why-freezing-satoshis-coins-would-be-a-mistake) (7 Dec, description only); [Tangents Daily, 12 Dec](https://tangentsdaily.substack.com/p/saturday-dec12)
- [The Rage: Ledger](https://www.therage.co/ledger-1-200-coins-swept-from-taproot-update-now/) (updated 11 Dec); [The Block: Ledger](https://www.theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711) (11 Dec); [Foundation](https://foundation.xyz/blog/ledger-taproot-vulnerability) (11 Dec; a competitor); [Crypto Briefing: Ledger](https://cryptobriefing.com/ledger-one-bitcoin-taproot-exploit/) (11 Dec)
- Hourglass: [V1 thread](https://groups.google.com/g/bitcoindev/c/zmg3U117aNc), [V2 thread](https://groups.google.com/g/bitcoindev/c/0E1UyyQIUA0), [TFTC](https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork) (updated 12 Dec)
- [BIP-361](https://bips.dev/361/) ([raw](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0361.mediawiki)); [BIP-360](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki) (v0.13.0); [Phlebas, "third option"](https://groups.google.com/g/bitcoin-dev-moderation/c/nedIwLRiFgI)

**Could not load (said so where used)**
- Wuille's Tripwire mail and Laolu's mail on gnusha.org (bot challenge / HTTP 403)
- [NSA advisory PDF](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) and [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) (HTTP 403); content taken from Ruffing's footnotes
- [Ledger's X notice](https://x.com/Ledger/status/2131323321278943706) (HTTP 402); wording taken from press quotes
- The event page (no URL given)

**Named but not read:** [hashcover.org](https://hashcover.org/), QBIP, [fanquake on X](https://x.com/fanquake/status/2130074012592099826).
