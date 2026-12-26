# Review: engine PR 59, prepared creatures and Lorehold Archivist (head `04f02ec`)

**Verdict: approved and merged** (merge `4e67a6b`), no fix round. Date: 2026-12-26. Reviewer: Opus, one session (MtG Builder), which did not build it. Ruling: `ENGINE-2026-12-26-prepared.md`, without row 3. Engine 0.3.82, DSL v0.49 (still open, added to), D119, PlayerApi 1.36.0; O-86 opened.
CI, all jobs green on the head, the whole suite and the 1,000 random games included: https://github.com/Natheddai/mtg-engine/actions/runs/51937007143

**In plain terms:** Lorehold Archivist works, both halves, and so does any creature with a prepare spell whose parts the engine already knows, if an ability makes it prepared.

## Checked
- The whole `src/MtgEngine` diff against the ruling, the invariants and the rules (723.2-723.4, 601.2i, 603.4, 707.2, 707.8a, 800.4a), with the report, the tests and the 19 Wizards rulings on the card. No defect found.
- Every reader of the exile zone and of the copy flag, by reading: none takes the waiting copy for a card.
- On a Release build of the head: `PreparedTests`, 27 pass.
- Two parts of the code taken out, one at a time. Without the mark following the copy to the stack, 15 tests fail. Without the caster owning the spell, `Test_OwnerLeaves_WithTheSpellOnTheStack` fails.
- **"Enters prepared" is left out:** the ruling names it as the first thing to drop. It is refused by name (O-86).
- **The older bug:** a token copy of a double-faced card kept its front face after transforming (since D104). The fix turns over what the token copies, for tokens only; a card that became a copy is untouched. Tested in `Test_Relic_EntersWith_TwoFaces`.
- `SHA256SUMS` of both `dist/` folders: every file matches.
- **CI's `suite` job took 41 minutes, 25 on PR 58.** Not the slice, as far as measured: most of the slow steps are about half as slow again, also the contract check. The step that grew most (`AttackDutyTests`) takes 28 s on the old build and 29 s on this one here, and random games 0-11 take the same time on both.
- **Not checked here:** the same verdicts and texts for the 4,508 supported and 275 deck cards, the logs of seeds 0-24, the memory number (+0.13%) and the reach counts. These are the builder's word.

## Findings
None that need work. Known limits and thin spots:
- A prepared creature sacrificed for mana for its own prepare spell: the engine takes the cast back. The builder knows of no printed card that does this (O-86).
- That a prepared permanent which is no longer a creature stays prepared has no test of its own; by reading, nothing in the code asks for a creature.
- `docs/BLOCK_MAP.md` wasn't updated. It hasn't been since 0.3.56, so this is no fault of this slice.

## For the compiler (Builder)
`COMPILER_README.md`, "Engine 0.3.82"; ruling `COMPILER-2026-12-26-yojimbo-lorehold.md` (C18) fits as written, by reading: pin 0.3.82. Refused by name: "enters prepared", "becomes unprepared", a prepare cost with {X}. `becomePrepared` also loads after other triggers than the upkeep; only the upkeep one was played, so a card script should play any other.

## For Play
No new question: the copy is offered as an ordinary `CastSpell`. `PermanentView.Prepared` and `CardView.PreparedBy` let the page show the copy beside its creature (`PLAYER_API.md` 4ze).

## Next
The user's engine order ends here. Next: C17, then C18.
