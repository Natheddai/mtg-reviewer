# For Play: names in the ordering questions, and two new answers (engine 0.3.68, PlayerApi 1.24.0)

From the review of engine PR 45. The user met this in his first test game: a question to order triggers that showed only numbers. Relay: `relay/engine-player-0.3.68/`, `PLAYER_API.md` §4s. When Play takes it is the Builder project's choice.

## Show what is being ordered
`TriggerOrderRequest.Items` and `ReplacementOrderRequest.Items` hold one item for each id, in the same order as the ids.
- **One row per item:** `SourceName` in bold, `Text` under it, and `Cause` last in a lighter style ("Because: Bear died"). For a replacement the cause is what would happen ("Bear would die").
- `Cause` can be null: leave that line out. `Items` is null in a log from before 1.24.0: show the old numbers then.
- `Text` can have line breaks and can be a whole card's text. Show it as it is; don't read rules out of it, the wording isn't promised.
- **Say what the order means.** Triggers: the last one in the answer resolves first. Replacement effects: the first one in the answer applies first.
- Two items can read exactly the same (two copies of one card, one card that triggers twice). Number the rows so that they can still be moved.
- "a hidden card" is meant: that card is hidden from this player.
- Until engine slice 3 of the left-over cards: Duergar Hedge-Mage's two triggers read the same, and Path of Ancestry's scry names the wrong cause.

## New to answer
- **`ChooseManaMixRequest`** (Klauth, Crucible of the Spirit Dragon): so much mana, each of one of the colours; the answer must add up exactly, each colour at most once. A bot can take what its hand needs; all of one colour is legal.
- **`ChooseXRequest` for "remove X counters"** (Crucible): 0 to the number of counters. A bot that always takes 0 taps the land for nothing.

## The Crucible and the cards marked as castable
The engine never plans mana that may only be spent on some things. A Dragon that only such mana can pay for is not offered until the mana is in the pool, as with Haven of the Spirit Dragon today. A player can miss that cast, so a line helps when an untapped land or creature of theirs makes such mana: "Use Crucible of the Spirit Dragon first, then cast." A bot that only takes offered casts never uses it.
