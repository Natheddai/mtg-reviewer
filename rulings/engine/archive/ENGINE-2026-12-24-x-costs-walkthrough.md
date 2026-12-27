# Walkthrough — {X} costs

Date: 2026-12-24 · Written by the reviewer who wrote `ENGINE-2026-12-24-x-costs.md`, from engine `943064d` (0.3.58). Row numbers are that ruling's. **Design only; no code was tried.** Checked against the code and corrected by a second session, 2026-12-24. Ward and modes have changed some of this code since: §0 says where; elsewhere follow their shape, keep the rules here.

## 0. What modes left (0.3.61, D95; added 2026-12-24 by the modes reviewer, read in the code)
- **The place for the X question** is `ContinueCastChoices` (`EngineCastChoices.cs`): modes, way to pay, gift, **X**, then targets. All spells go through it, modal or not.
- **What was chosen** travels as one record, `CastChoices`, on the staged cast, `CastPayTail`, `CastTail`, `SpellCastEvent`, `StackItem` and `SpellCopiedEvent`; both places that create a copy use `CopiedChoices`. X can ride it, for abilities too. **Trap:** `ResolveTop` sends every spell with a `CastChoices` to `ResolveSpellParts`, which throws for a spell that isn't an effect list (Magmaquake as a whole spell). Send only modes and gift there, or lower such a spell to a list.
- **"Up to X targets" in a mode:** a mode takes exactly one target today. `ModeLegal` calls a mode with no legal target unchoosable, which is wrong for "up to" (Klauth's Will's second mode with nothing to hit is legal). The mode's target question has a least and a most of 1; `SubmitModeTargets` and `SubmitModalCopyTargets` want exactly `TargetsRequired` and don't refuse the same target twice; `CopyTargetsNeeded` says 1. `ResolveSpellParts` hands on several targets only for `AnyNumberOfTargets`, and the destroy effect of a list hits one. The storage is ready: targets are kept per mode, as a list.
- **Klauth's Will's first mode:** the pattern `damageEach` takes a fixed number only; X needs an amount there. `ModesTests` has the card without its X (`m_will`): replace it with the real one.
- The two places that rebuild a `SpellCastEvent` from a copy for "cast or copy" triggers don't pass `CastChoices` on. Harmless for modes; with X there it must be passed (§3).
- `check-card` plays a card once per mode (`CheckModes.cs`): its X goes there too.

## 1. Where X is asked (601.2b; 602.2b for abilities)
| Step | After this slice |
|---|---|
| Modes | from the modes slice |
| Way to pay | `free` / `printed`, plus Kentaro's way (§6) |
| **Value of X** | `ChooseXRequest`, only if the cost being paid has an X. The `free` way: X = 0, not asked (107.3b) |
| Targets (601.2c) | "up to X" uses the answer as its maximum |
| Total, mana sources, payment | unchanged, on a cost without X |

`ChooseXRequest`: source, spell or ability index, smallest (0), greatest, the cost as printed. Cancelable. Asked even if only 0 is possible, so the player sees it. The early "needs a legal target" checks (`BeginCast`, `CastableNow`) must let an "up to X" spell through without any target. The offer (`Payable`, `Affordable`, `ManaPlan`) is priced at X = 0: a spell is on offer when X = 0 is payable. `ManaPlan` then taps too little for a larger X; the sources question during payment covers that. Say so in `PLAYER_API.md`.

**The greatest X:** the largest X whose total the player can pay with pool and sources. The total only grows with X, so search by halving with the existing `CastAffordable` / `Feasible`; no second affordability rule. Start from pool + most the sources can make + all generic reductions: a reduction pays for X too, so mana alone is too low a limit. Like every offer, it knows only the sources the engine plans (D75); mana from others is made first, and the question says so. Tagged mana counts only where it may be spent. If a reduction depends on the target (`TargetDependentReduction`), take the best legal target here; `SubmitTargets` refuses the others, as today.
For X counters: the number on the source.

## 2. The cost
- `ManaCost` gets a count of {X} symbols, left out of the JSON when 0. `Total` ignores it: right everywhere except on the stack (107.3g).
- One method turns it into an ordinary cost: generic + X times the count. **Only `Costs` calls it** (I11): `SpellTotal` and `AbilityTotal` take X, and every total they return is free of X. `CanPay` and `Pay` throw on a cost that still has one.
- **Trap:** `IsZero` reads `Total`, so a cost of only {X} looks free. Its readers before X is known must not think so: `SpellChoice`, `CostsNothing` (EngineE9a.cs), and `PlanSources`, which would plan an {X} mana ability as a free source. Leave those abilities out of the plan.
- **Trap:** `Costs.Add`, `Costs.Times`, `ManaCost.AddPlain` and the sum in `EngineE9b.cs` list the fields one by one and would drop the count silently. So does the free way's base cost, on purpose.
- The loader accepts {X} in a card's mana cost and in `cost mana` of an activated ability. Ward, equip, `pay` other than row 8, attack costs and modifiers keep refusing it by name (`ManaCostUnimplementedSymbols`, and `manaPattern` in the manifest).

## 3. Where X lives
X is a logged decision (I8), a fact in the event, and never read again from the card or the mana spent:
`PendingCast` / `PendingActivation` → `CastPayTail` → `CastTail` → `SpellCastEvent` → `StackItem`; for abilities the item in `AbilityActivatedEvent`, and `ManaAbilityActivatedEvent` (Crucible has no stack item). `SpellCopiedEvent` states it too; both places that create it must pass it (Engine.cs, about lines 2563 and 5158). A third place would lose it: "whenever you cast or copy" rebuilds a `SpellCastEvent` from the copy (Engine.cs, about line 215) and must hand X on, or the copy's mana value is wrong. On resolution `AbilityRun` and `AmountContext` carry it. All optional and left out when unset, so old logs and hashes stay the same.

**Readers of mana value on the stack** must add X (202.3e): `CastSpellCandidate` (it reads `def.Cost.Total`), `Amounts.PrintedStat` for a spell's own mana value, `SpellMatches`, and the spell's view in PlayerApi. A search for `.Total` finds the rest. `StackItemView` shows X, and `Describe` says "X = 3".

## 4. X as an amount
- `{"kind":"x"}`, optional `plus` and `times`, in the slots that already take a computed amount. `Amounts.Evaluate` reads it from the context; no value there is a loader bug and throws.
- The loader accepts it only in a spell with {X} in its cost, or an activated ability with X in its own cost (107.3i-k). One named constraint, in the manifest oracle too.
- **Up to X targets:** `quantity: {"kind":"upTo","n":{"kind":"x"}}`. `AnyNumberOfTargets` is a yes/no with "all of them" as the maximum: replace it with a least and a most. New targets for a copy: `SubmitChooseCopyTargets` wants exactly `TargetsRequired`; here it is the number the original has, and with none nothing is asked. Resolution already takes a list of targets and skips illegal ones. "Artifacts and/or enchantments" as a target has no shape today, not even for one target; the modes slice builds artifact and enchantment as separate modes, and E10 row 10 a similar choice (artifact, enchantment or tapped creature) only if it had room.
- `check-card` casts with X = 2, and X = 5 when the card has a threshold.

## 5. The single pieces
- **Reveal and choose (rows 4, 8):** extend `lookTop`; no second effect. New: a computed count; legal in a spell's list; `reveal: true` (all the cards in one `CardsRevealedEvent`, every seat sees them); `take` as a list of filters, each up to one, or `all`; a destination, with a condition on X for "hand or battlefield". One question holds the cards and the destination. A card may fill any filter it matches, only once. At least one is required when the effect says so (reading 1). The taken cards move as one group (I5, I6), then the rest goes to the bottom through `LookRestTail`. `all` asks nothing.
- **Any combination of colours (rows 5, 6):** `ChooseManaMixRequest`: the amount and the colours; the answer is a number per colour, adding up exactly. Amount 0: not asked, no mana. The result is one pile per colour chosen, each with the same tag. For the trigger it is asked on resolution, for Crucible after the costs, like today's colour choice.
- **Restricted mana from a trigger (row 5):** three gaps. The loader drops `spendOnly` on a trigger's `addMana` in silence (`TryTriggerEffect`, Dsl.cs): read it. `ResolveTop` adds that mana without a pile. And a pile finds its rule by ability number among the **activated** abilities only (`ManaTagEffect`); a trigger runs as number -1, so its mana could never be spent. The pile must be able to name a triggered ability. Test: Klauth's mana pays for a spell, and is refused for an ability.
- **Restricted mana (rows 5, 6):** `spendOnly` gets `activate` beside `cast`. `SpendRank(caster, null)` means "an ability" and refuses every restricted pile; it needs to know **which** source is activated, and that it is on the battlefield. A payment during resolution stays refused. Klauth's piles are also "kept until end of turn" (E10): two piles that differ only in that must not merge.
- **Planning:** mana abilities with a restriction are left out of the plan today (`PlanSources`), so Crucible is used before casting, by hand. Keep it so, and say it in the report.
- **Payment options:** `ManaAllocations` lists every way to pay generic mana. With X = 12 from a pool of four of each kind that is 1,751 options. Above 100, offer the default rule only. Spells don't use this list.

## 6. Kentaro's way (row 7)
A static, like `freeFirstEquip`, with a spell selector. Its base cost is generic mana equal to the spell's mana value; the rest of `SpellTotal` is unchanged. `SpellTotal` takes "the base cost of the chosen way" from the modes slice; if it still has only a `free` flag, change that here.
Before the answer, today's code prices a spell at {0} if that is allowed. Now ask each way whether it is payable: generic is usually the easier one, but not for {2/W} or Phyrexian symbols. The spell is on offer when any way is. A Samurai spell with {X} doesn't get this way: none is known, refuse by name.

## 7. "You may pay {X}" as it resolves (row 8, 107.3f)
The runner from the ward slice, with one more question before the sources: X from 0 to the greatest payable, or decline. X goes into the run, so the look reads it like any other. Paying 0 counts as paid. If someone leaves while it is asked, the greatest X is worked out again (as E8b does for sources). A pause after the payment keeps X (I18).

## 8. Preview (I24)
Takes the greatest X and names it in `Choices`. A mix of colours: all of the first colour. The reveal in rows 4 and 8 is hidden information: nothing is taken, flagged as every look is.

## 9. Tests to add to the ruling's cases
| Case | Expected |
|---|---|
| Ablations: X lost in `CastTail`, in a copy, in `Costs.Add` | each fails, named |
| {X}{X}, X = 3 | six generic; mana value on the stack counts X twice |
| A reduction of {2} with two lands fewer than X needs | payable; the greatest X counts the reduction |
| "Whenever you cast a spell with mana value 5 or greater" | sees X |
| X = greatest and greatest + 1 | accepted; refused, question stays |
| Paying X with a Treasure whose sacrifice pauses (616.1) | same X after the pause, replay equal |
| Tyvar's Stand copied for a new target | same +X/+X |
| "Up to X" with X = 3 and two targets, copied | two targets again, not three |
| A "cast or copy" trigger that reads mana value, with a copied {X} spell | the copy counts X |
| A spell whose whole cost is {X}, X = 0 and X = 2 | {0} and {2}; X still asked |
| Klauth's mana beside ordinary red, partly spent over two phases | only Klauth's stays |
| Crucible's mana: a Dragon's ability, the same ability of a non-Dragon, a Dragon card's ability in hand | yes, no, no |
| Kentaro with a Samurai commander cast for the second time | mana value + {2}, all generic |
| Twilight at X = 5: creature with a Dragon trigger and a land enter together | one event; the trigger sees both |
