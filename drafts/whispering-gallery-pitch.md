# The Whispering Gallery — Legend pitch story

> **Status:** Draft 6 · 15 Dec 2026. Rajesh to shorten during the week. More to come: an image, possibly a sub-plot.
> **Use:** spoken pitch (about 70 seconds), opening on an image of the gallery. Talks, conversations and articles only.
> Not product UI (same rule as all Legend metaphors; see `REFUELER-BRIDGE.md` → Whispering Gallery).
> **Built with:** Claude, session of 14–15 Dec 2026 (after the BlackIce review).

---

## Current text (about 193 words)

> London, 1720. After prayers, merchants climbed to the Whispering Gallery to talk business in private. The dome carried every whisper along the wall, and along the wall waited their wives. They had married into the nobility, and their wives' first loyalty was to their own families: East India stockholders, whose money had helped raise these very walls.
>
> So the merchants wore masks, sure that hiding who they were kept them discreet. But the company never needed names. It needed the deals, and it still heard every one.
>
> One merchant whispered that his ship was late and his money short. By morning the company had bought his debts cheaply from nervous lenders, and with them the right to his cargo when the ship came in.
>
> The gallery was a public block explorer. The mask was Tor. It hid who was speaking, not what was said. And the walls belonged to someone else. People whisper most at their weakest moment: when their wallet maker has been breached and they're checking whether their coins are still there.
>
> Legend's first answer: screens along the wall, so no one hears more than half a whisper. Its real answer: the whisper reaches the other merchant, and no one along the wall hears a word.

---

## How the story maps onto Legend

| Story | Legend |
|---|---|
| Merchants whispering | Users looking up addresses |
| The dome carrying every whisper along the wall | A public block explorer |
| Wives waiting along the wall | Whoever runs the servers: placed where the whispers travel |
| Their families / the East India Company | The observer: chain analysis firms, or anyone who can compel or own a server |
| "The walls belonged to someone else" | Infrastructure owners hear everything: the VPN provider, the explorer's servers. The VPN point is implied here, never named |
| The mask (the chapter 2 twist) | Tor: hides who is asking, not what is asked |
| The ship, the debts, the cargo | What a leaked lookup costs, at the worst moment |
| Wallet maker breached (present tense) | The moment people look up their addresses most |
| Screens along the wall | v1: each lookup split between two of four nodes, chosen at random |
| The whisper reaches the other merchant, and no one along the wall hears a word | v2: PIR (+ OHTTP). The server carries the lookup without understanding it |

## Decisions made (keep unless Rajesh changes them)

- **Past tense throughout.** Only the wallet-breach line is present tense. The last paragraph avoids tense ("first answer: screens…").
- **Wives, not servants.** Merchants married into the nobility; the wives' loyalty lies with their own families, who hold East India stock. The motive matters more than a paymaster.
- **"Helped raise these very walls"**, never "built and funded". St Paul's was rebuilt (1675–1710) mainly with a tax on coal coming into London. "Helped raise" leaves room for private gifts.
- **Name Tor only.** "The mask was Tor, or a VPN" was cut because it blurred the line. The walls line carries the VPN point.
- **The last line is about a conversation not being overheard**, not about "handing back a reply". Merchants talk; they don't ask questions.
- **The Chainalysis line is not used here.** "Chainalysis works for the observer. Legend works for the owner." stays locked for articles and presentations, used apart from this story.
- **The "first answer" line stays honest about v1:** v1 is splitting, not PIR. Don't let the story imply v1 hides everything.

## Facts behind it (for when someone checks)

- St Paul's was finished in 1710. The East India Company was at its height in the 1700s; East India House was on Leadenhall Street, a short walk away.
- **1720 is the South Sea Bubble year**: fortunes collapsed and debts were bought up cheaply. The debt beat fits the year.
- **Gallery access:** in the 1700s visitors paid the vergers a fee to climb. Money, not rank, decided who got up. Don't claim it was limited to the nobility.
- **Church:** law and custom still expected everyone to attend a place of worship on Sundays. After the Toleration Act 1689, dissenters could use their own chapels; many City merchants were dissenters.
- **Business in the cathedral:** not in the new St Paul's as far as we know (merchants used the Royal Exchange and coffee houses: Jonathan's, Garraway's). But the nave of the old cathedral, "Paul's Walk", was a real place for deals, gossip and hiring until the 1666 fire. A good aside if pressed.
- **The acoustics:** Lord Rayleigh explained the effect in 1878. Sound clings to the curved wall instead of spreading across the dome ("whispering-gallery waves"). Screens across the wall really would break the path, so the v1 metaphor holds physically.
- **Masks:** masquerades were a London fashion in the 1700s.
- **The spying wives are fiction.** Keep them clearly a story beat, not a historical claim.

## Artwork ideas

- **Opening image:** the gallery. Photography isn't allowed in St Paul's galleries, so use a licensed image or an out-of-copyright engraving of the dome (pre-1900).
- **The screens:** Coromandel lacquer folding screens reached London on East India Company ships. The merchants protect themselves with the company's own import, a quiet irony.
- **Divider / v1 diagram:** the gallery from above as a ring, four screens making four bays (A–D). For one lookup, two bays light up and the whisper arc breaks across them. Matches the real v1 design: two of four nodes, picked at random.
- **v2 slide:** the same ring, screens gone, the whisper crossing to the other merchant, and nothing reaching the wall.

## Open threads

- Rajesh shortening it this week (target under 60 seconds). Easy cuts: "After prayers", or tighten the wives sentence.
- An image, and possibly a sub-plot. Ideas not yet discussed: a wife who changes sides; a merchant who works out the wall is the leak; the lender who sold the debts.
- Possible later uses: opening of Article 14, conference talks, the Legend Labs card (as an image, not copy).
- Wednesday 16 Dec: friendly chat with a developer. The two-sentence and 30-second technical pitches are in the same session; the one-liner: "v1 splits each lookup across two of four nodes, so privacy depends on those two not colluding. v2 uses PIR, so one node is enough and colluding stops mattering."
