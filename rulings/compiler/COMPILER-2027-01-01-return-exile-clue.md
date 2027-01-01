# Compiler ruling: return and exile what a card describes, Clue and Food, and mana in new places

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One slice, build and review together under $25.
Advances: ROADMAP "Later" 1. No walkthrough. `CHECKLIST.md` applies. Starts from `b953fa1` (PR 43 merged; review: `COMPILER-2027-01-01-07271f5-review.md`).

**In plain terms:** the engine already plays "Return target nonland permanent to its owner's hand", "Exile target creature or enchantment" and "Investigate", but the compiler can't read them yet. Reading them brings 188 cards, like Boomerang, Utter End, Despark, Thraben Inspector and Thran Dynamo, and Infernal Scarring comes back: about 6,400 in all. What could go wrong: a phrase read too wide. Nothing is needed from you.

**Hard limits (user, 2026-12-31):** no supported card is lost, games get no slower, bugs the user reports come first. A wrong card is worse than a missing one (C4).

## Keep the session small
- Two commits, in the order below; push after each (prepush first). **Before the first push that changes the pin, run every test file once**, split over four processes: PR 43 went up with three stale tests, because prepush runs none.
- **Stopping point:** 150,000 tokens of context, about **50 tool calls**. Past that, at the next push: what is left in `HANDOFF.md`, push, open the pull request as a draft if it isn't open, report, stop.
- No command prints more than 60 lines or 200 characters a line. Never search the engine's source.

## 1. First commit: the pin
Contract and checker of **0.3.94** from `relay/`, or the newest that has both there when you start (to 0.3.94: no new shapes, schema as it is). O-40 and its refusal (`finished_card.granted_farewell`) go: Infernal Scarring is back, proved by a script with one "destroy target creature". Nothing else changes status.
`batch3` and `batch5` import each other, so `pytest tests/test_batch3.py` alone fails: break the circle by moving the shared words to a module both read, no reading changed.
Two tests for `oracle_described.py`: an older rule that takes the shape still takes it, and a state the table doesn't name is refused.

## 2. Second commit: the phrases
Where: `joined_parts._own`, beside "tap, untap, destroy". `notes/return-exile-clue-trial.diff.txt` is my trial, 80 lines: it shows the shapes, it is not the code to copy; `notes/return-exile-clue-cards-2027-01-01.tsv` has the 188 names with their group. **Name every difference, both ways.**

| Group | Cards | Read | As |
|---|---:|---|---|
| return, exile | 90 | "return [target ...] to its owner's hand", "exile [target ...]", also "until ~ leaves the battlefield"; "return ~ to its owner's hand" as an activated effect | `moveZone`, `hand` or `exile`, with `until: sourceLeaves` |
| Clue, Food | 64 | "investigate" (701.16), "create a Clue/Food token", two or three of them | `createToken` with the token's ability written out (111.10) |
| mana | 19 | "add {C}{C}{C}" behind any cost we read; at most two colours | `addMana` with `amount` |
| enchanted creature | 8 | "{R}: enchanted creature gets +1/+0 until end of turn" on an Aura | `pump` on the host |
| can't be blocked | 7 | "This creature can't be blocked this turn" in an ability: `_subject` misses the capital T | `grantKeyword` on itself |

- "Noncreature artifact or noncreature enchantment" is an `anyOf` of two members.
- `oracle_zone_returns.py` line 195 crashes on a list of one effect (Alley Evasion): refuse instead, with a test.
- **Stay unread:** "white or black creature" (the engine takes no colour inside `anyOf`; never `colors` with both, that asks for both), "exile target card from a graveyard", "return up to ...", Exhaust, Boast and Power-up (each adds a rule).
- Refused by the checker and left so: 12 Auras with "return ~ to its owner's hand" or a firebreathing shape of their own (Shimmering Wings, Whip Silk, Crown of Flames ...): "Sequence contains no elements" is the checker's own gap.

## Scripts (`tools/card-play/scripts.json`)
One card each, with a permanent that fits and one that differs in that single point: return a nonland permanent (a land can't be chosen; a token ceases to exist, 111.7; a stolen permanent goes to its **owner**); exile by mana value "or greater"; exile a tapped creature of an opponent until the source leaves; return itself; a Clue, sacrificed for a card; a Food, used for 3 life and paid as "Sacrifice a Food"; three mana behind "{U}, {T}"; the host's bonus, gone at end of turn; can't be blocked, this turn only.

## Done when
At least 6,390 cards supported (say why if not), none lost, scripts pass and can fail, every test run once and CI green. The reviewer reads 50 random new cards (seed: the pull request's number) and plays them with `notes/probes-abilities/` (`triggers.py.txt` for triggers).
