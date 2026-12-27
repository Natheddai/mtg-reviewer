# Walkthrough: Auras

Date: 2026-12-24 · Written by the reviewer who wrote `ENGINE-2026-12-24-auras.md`, from engine `943064d` (0.3.58). **Design only; the only code tried is one scratch test** (§5). Checked and corrected by a second session, 2026-12-24. The engine's 2026-11-20 walkthrough was reviewed and sound; this keeps its design and says what is different now. Ward, modes, {X} and convoke have moved some code: §0 says where; elsewhere follow their shape, keep the rules here.

## 0. What ward, modes, {X} and convoke left (0.3.63; added 2026-12-24 by the convoke reviewer, read in the code)
- **Every function this page names is still there,** and the entry code (§4, §5) hasn't changed. `EntryKind` for the preview's rule label is still in `EnginePreview.cs`.
- **Targets of a cast** (§3): the questions come from `ContinueCastChoices` (`EngineCastChoices.cs`), which also calls `LegalTargetOptions` and `ValidateTarget`. An Aura has no modes and goes the plain way in `Engine.cs`; the branch inside those two functions covers both.
- **`AbilityAsSpell`** (§3, trap) is now also called for modes and for an ability's X. Clearing the enchant selector inside it covers them all.
- **Selectors** know `state: tapped | untapped` and `sharesTypeWith: commander` since 0.3.63. Each works only where the caller fills it in, and `tapped` throws elsewhere. The enchant selector refuses both by name; `Selector.AllRead` is the ready test for that.
- **A cast can be taken back just before it is paid** (`ReverseCast`). It leaves nothing behind, so an Aura spell needs nothing for it.
- **Shared creature type** (§7): use `CreatureTypes` in `EngineConvoke.cs`, after the ruling's step 0.

## 1. The card
- `{"kind":"keyword","keyword":"enchant","selector":{…}}`, in the open DSL version. The selector is a permanent selector, read like a target's: types, subtypes, supertypes, their "any" and "not" forms, `anyOf`, controller. `of: player` and cards in a graveyard are refused by name.
- Loader rules, in the manifest too: `selector` belongs to `enchant` only, and `enchant` needs it; `enchant` needs the subtype Aura, and Aura needs `enchant`; exactly one per card; no `spell` body; not also a Creature. Aura leaves `UnimplementedSubtypes`.
- `CardDefinition.EnchantSelector`; `TargetsRequired` is then 1. It isn't an ability that does anything, so its expansion stays empty.

## 2. One legality test (I20)
`LegalAuraHost(aura, you, host)`, beside `LegalEquipHost`. The host is on the battlefield, isn't the Aura itself, matches the enchant selector through the **full** characteristics view with `you` = the Aura's controller, and has no protection from the Aura's colour (702.16c). It isn't targeting: hexproof and shroud don't matter here.
It has three callers: resolution (§4), entering without being cast (§5) and 704.5m (§4). For an Aura not on the battlefield yet, colours and selector come from the definition it enters with, and `you` is the player it enters under.

It is a pure function of the state it is given (state, cards, Aura, `you`, host), because §5 calls it from inside the replacement pass on `BeforeBatch`, not on the live state. `LegalEquipHost` reads the live `State`; don't copy that.

**Trap:** the target options for spells use the short `PermanentCandidate(o)`, which carries controller and types only. "Basic land" needs supertypes, so an Aura must use `Amounts.PermanentCandidate`.

## 3. Casting (303.4a, 601.2c)
An ordinary targeted spell: the existing `TargetSelectionRequest`, no new question. `SpellTargetSelector` returns the enchant selector; `LegalTargetOptions` and `ValidateTarget` get one branch each, like the one for `SpellTargetWord`. Shroud, hexproof and protection come from `WhyUntargetable`; ward from the ward slice. **Trap:** `AbilityAsSpell` builds an ability's view with `def with { … }`, so an Aura's own targeted activated ability would inherit the enchant selector and be offered the wrong targets. Clear it there. Test: a made-up "enchant land" Aura with "{1}: put a +1/+1 counter on target creature".

Flash (Sigarda's Aid) and casting from the graveyard (Norika) already go through the same path.

## 4. Resolving, staying, falling off
- **Recheck** (608.2b, 608.3b): `ResolveTop` does it for any spell with targets; an illegal one goes through `FizzleSpell`.
- **Entering** (608.3c): the host is part of the move itself: `NewObject.AttachedTo` on the `ObjectMovedZoneEvent`. There is never an unattached Aura in between, and no separate `AttachedEvent`. The applier sets `AttachTimestamp` to the event's Seq (613.7e).
- **Pause:** `MoveResume` gets one flag, "attached to the spell's target". `RebuildProposed` reads the host again from the stack item (I18), which is still there until the spell has resolved.
- **Redirected** (616.1): if a replacement sends the entering Aura elsewhere, the host is cleared, or `ValidateState` fails: `AttachedTo` is for battlefield objects only.
- **704.5m:** in the state-based batch, gathered from the state before it: every Aura with no host, or with one that fails `LegalAuraHost`. It is a **move** (reason `704.5m: …`), so it is replaceable and may pause like 704.5f, through `SbaBatchRemainder`. `IllegalAttachments` must skip Auras, or they would be unattached as Equipment (704.5n).
- A host that dies in the same batch was still legal before it: its Aura goes in the next check. Koll and other last-known-information readers see the Aura attached.
- **I20's new text:** a second writer, the move event of an entering Aura; a second legality test for Auras. Still one reader, `HostOf`. Extend the IL scan and its decoy.

## 5. Entering without being cast (303.4f-g)
**The question already exists.** `EntryChoiceRequest` stops the entry, keeps the answers in `EntryAnswers`, and runs the pass again on live state. Add the kind `enchant`; its options are the ids of legal hosts, never "none". Tried in a scratch copy: Banishing Light left, the linked return stopped at a creature type question for the card's owner, the card was still in exile, and the answer finished the return and the replay check.

- **When:** at the end of the pass, in `Apply` and in `ApplyOrdered`, after `CommanderPostPass`, so after every replacement has applied, if the object is still entering the battlefield, its definition as it enters has an enchant selector, and no host is set. That is the order the rules want, so D24's approximation goes. A copy that enters as an Aura is covered, because the definition is the copied one.
- **Who:** the player it enters under. Always asked, also with one legal host, like the other entry questions.
- **Which hosts:** computed on the state the pass gets. That is `BeforeBatch`, so cards entering in the same event aren't there yet, and two Auras returning together don't see each other's effect.
- **None:** the move doesn't happen. Nothing is committed: return no event **and no applications, emission or reveals** (`AppendReplaced` and the resume log `outcome.Applied` even when the event is null). The object keeps its id and its zone, and the caller's tail runs as for a skipped move: a search still shuffles, a link stays ended. Only a spell on the stack goes to the graveyard instead, and a cast Aura always has its host, so that is reachable only for a copy that enters as an Aura.
- **Several at once:** `ContinueMoves` asks one after the other. With several owners the order is the turn order from the active player (101.4; Open the Vaults, 2020-08-07); `LinkedReturnStep` gives link order today. Sort there, stable, so one owner's cards keep their order; it also sets the timestamps right (613.7m). `MoveListRemainder` carries the rest.
- **Someone leaves while it is asked:** `ResumeAfterLeave` runs the pass again: the owner left, the card is gone (800.4a); a listed host left, new options, or none left: it stays where it is.
- **Answers after a leave:** `ResumeAfterLeave` can ask the 616.1 order again and keeps the old `EntryAnswers`, which are read by position. When the order is asked again, start the answers empty; otherwise an old answer (a creature type) could be read as the host. An answer that isn't a legal host is asked again, never treated as "none".
- **A loop:** "goes to the battlefield instead of the graveyard" with an Aura that has no legal host: 704.5m finds it again and nothing changes. That is the case the INT-1 guard exists for: a loop nobody can stop is a draw (104.4b). Test that it ends that way and doesn't hang.
- **Preview:** takes the first option, on a fork (I24). Its rule label for the kind `enchant` is 303.4f; the default there says 614.1c.

## 6. Bonuses and layers
"Enchanted creature" is the selector equipment uses, `relation: host`; the bonuses, granted keywords and granted abilities work for an Aura unchanged. No edit to `LayerPass`, `LayerOf` or `DependencyOrder`.

The 2026-11-20 argument for the order of effects assumed that the enchanted thing is never itself an attachment. A general enchant selector breaks that for one kind of bonus: `changeTypes` (layer 4) on an Aura that can enchant an Equipment or another Aura could end that object's own bonus. So the loader refuses `changeTypes` on an Aura unless its enchant selector asks for a creature. Power, toughness, keywords and abilities (layers 6 and 7) don't change what anything is attached to.

**Counts:** `anyTypes` becomes legal where a count's selector stands. One permanent matches once, whatever its types. Types and controllers are the derived ones (I21, I23).

## 7. Konda's Banner (only if there is room)
- **Restriction:** a field on the Equipment, `attachOnlyTo`, with a permanent selector. `LegalEquipHost` reads it, so equip, Sigarda's Aid and 704.5n all follow it (rulings: O-Naginata 2020-08-07, Gate Smasher 2015-02-25). It is not an equip quality: that would limit only the target (702.6c), and here any creature you control stays a legal target.
- **Shared colour, shared type:** two statics on "each creature", each with a new selector field naming what is shared with the host: colour or creature type. The caller works out the host's colours and types and passes them in (I21). It is read in layer 7c, after colours and types are settled. No host: nobody gets anything.

## 8. Tests to add to the ruling's cases
| Case | Expected |
|---|---|
| Ablations: no 704.5m; host lost in the pause; host not cleared on a redirect; hosts read from the live state inside a batch; short candidate for "basic land" | each fails, named |
| An Aura spell redirected to exile as it would enter | in exile, attached to nothing |
| 704.5m on two Auras with two replacements, both orders | one check, one group; the rest runs after the answer |
| An Aura that can't enter although a replacement applied to its entry | no event at all in the log, a one-use replacement not used up |
| Two replacements ordered, the enchant question open, then a player leaves | asked again with live options; no old answer read as the host |
| Wrong, missing or illegal id as the answer | rejected, question stays (I15) |
| An Aura returns, then its host dies | graveyard, and Banishing Light's link doesn't come back |
| An Equipment and an "enchant creature" Aura on something that stops being a creature | the Equipment stays, unattached; the Aura goes to the graveyard |
| Loader: each refusal of §1 and §6 | named, and the manifest oracle agrees |
