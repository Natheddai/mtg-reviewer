# Engine ruling: tell the player what happened, why not, and what was chosen

Date: 2026-12-31 · **Built, reviewed and merged by Duet. Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough: no new decision type, no change to how replacement, layers, copy or casting work; if one turns out to be needed, stop and report.
Advances: ROADMAP milestone 5 (Sir's findings from Play 0.10.0).
**Starts after the numbers slice has merged** (two engine slices never run at once). The Play fixes slice waits for it.

**In plain terms:** the engine gives the page the facts for three of your findings. Cost: one build and one review. What could go wrong: a sentence reads badly for some card. Nothing is needed from you.

## 1. Trigger lines say what happened
Today `StackDescription` returns the trigger's internal name ("Tarrian's Soulcleaver dies (watcher)").
- Every triggered ability on the stack has a sentence from the card's own data (as `TriggerTargetSentence` does), and names what set it off (603.2), for example the permanent that died.
- The same for the other places a player reads that name: target prompts and dropped triggers.
- No "(watcher)" or other internal word reaches any player-facing text, checked over every shape card.

## 2. Why an ability or spell cannot be used
Today an ability with no legal target is silently not offered (601.2c, 602.2b).
- The view lists, for the player, their permanents' abilities and their hand or command-zone spells that have no legal target, with a plain reason.
- Where an object would be a target but for shroud, hexproof or protection, the reason names it and why (702.18a, 702.11b, 702.16b); `WhyUntargetable` already says this.
- Offers and what is legal do not change. Reasons use only what that player may see (P2).

## 3. Public choices are visible
Modes and X of a spell on the stack, and as-enters choices, are already public. A choice made while something resolves (colour, creature type: 608.2d) is not.
- Every player can read every public choice: who, which card, what was chosen (mode, colour, creature type, number, including dice results), in order.
- While an effect that depends on a choice lasts, the affected objects or the effect show it, and it goes when the effect ends.
- No card in the pool asks for a card name. The report says so; the same path must carry one when added.
- Hidden choices stay hidden.

## Done when
- A test per item on the real cards: Tarrian's Soulcleaver, an equip with only a shrouded creature (Frodo), Brave the Elements, Three Tree City.
- Additive `PlayerApi` change only; replay gives the same state; the combat preview records nothing.
- A player folder in `relay/`.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code.

## Readings for the user
None.
