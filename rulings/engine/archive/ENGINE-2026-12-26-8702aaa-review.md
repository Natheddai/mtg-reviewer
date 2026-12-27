# Review: engine PR 60, a board with many mana sources (head `8702aaa`)

**Verdict: approved and merged** (merge `ebf1008`), no fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. No ruling file: the coordinator's brief took its place. Engine 0.3.83; DSL v0.49 and PlayerApi 1.36.0 unchanged.
CI, all jobs green on the head, the whole suite and the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51944542591

**In plain terms:** the game no longer freezes when a player with many lands, Treasures and Goldspan Dragon casts a spell like Klauth's Will. What a player can and can't pay for is unchanged. The card checker also stops failing Battle-Mad Ronin.

## Checked
- `PaysWithComplex` and its callers, by reading. For each covered part of the coloured cost only the greatest total is kept. That is sound: mana of a colour beyond the cost's symbols can only pay generic, and more total is never worse. No per-card code.
- **Against a payer written for this review** that shares no code with the engine (`notes/many-mana-sources-review-probes.cs.txt`): 36,000 random costs and boards with lands, Treasures under Goldspan Dragon, sources of several mana, convoke, hybrid, {2/U}, Phyrexian mana and life. 12,562 can be paid, 23,438 can't, no difference.
- Restricted mana, by reading: mana in the pool is cut down to what the spell may use before the search, and abilities that make restricted mana are not counted as sources. Both are as before this change.
- Speed: 40 Treasures under Goldspan Dragon answer in 10 ms or less for each of three costs. `ManyManaSourcesTests` (13 lands, 12 Treasures, Goldspan Dragon, greatest X 34) take 3.4 s in all.
- Taking code out: keeping the smallest total instead of the greatest fails all three new tests. Not counting a source tapped for generic mana fails none; by reasoning that changes no answer, because every source on that path can also make two or more mana.
- **Random games:** `fuzz-digest` run here on both builds, seeds 0 to 999: all 1,000 digests are the same in 0.3.82 and 0.3.83.
- **The checker** on the compiler's own Battle-Mad Ronin, compiled at `a84f7a0`: 0.3.82 fails it, 0.3.83 passes it. On all 4,530 cards the compiler lists as supported or failed by the checker, with their 317 tokens, it is the only verdict or reason that changes. 24 fail in both versions, more than the compiler lists; the checker builds its test boards from the cards it is given together, and these were given in eight large files. Not looked into further, since this change doesn't touch it.
- `SHA256SUMS` of both `dist/` folders: every file matches.
- **Not checked here:** Play seed 13079 itself, and that 0.3.82 never returns on it. Both are the builder's word.

## Findings
None that need work. Known limit: each hybrid or Phyrexian symbol still doubles the work, as before.

## For the compiler (Builder)
No shape changed. C18 stays on 0.3.82 as ruled. The slice after it pins 0.3.83, and Battle-Mad Ronin then counts as supported (compiler O-36).

## For Play
The finished-decks build pins `relay/engine-player-0.3.83/`, not 0.3.82, so that the freeze is gone from it (`PLAY-2026-12-26-finish-303.md`, changed with this review). Replay seed 13079 there.

## Next
No engine slice is open.
