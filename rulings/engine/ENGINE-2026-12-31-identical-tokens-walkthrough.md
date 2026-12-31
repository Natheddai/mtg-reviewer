# Walkthrough: identical tokens as one group (huge numbers 2)

**Design only; no engine code changed.** Ruling: `ENGINE-2026-12-31-identical-tokens.md`. Code read and run at `4b4405e` (0.3.85); rules text `MagicCompRules_20261106`. The builder copies this file to the engine's `docs/walkthroughs/` in its first commit.

**In one sentence:** every token stays its own object, and beside each game state the engine keeps a list of which tokens are the same, so it works each answer out once per group.

## 1. Where the time goes (measured)
Four players, player 1 has the tokens, everybody passes for a round, then one attack with everything. Engine only, 4 cores.

| Plain tokens | 0.3.85 | trial |
|---|---|---|
| 1,000: a round / slowest step | 12.8 s / 0.36 s | 0.5 s / 0.04 s |
| 3,000: a round / slowest step | not done in 18 s (37 events in) / 3.3 s | 1.3 s / 0.06 s |
| 10,000, with a view for each decision | not tried | 5 s / 0.18 s |
| 100,000: one pass | not tried | about 0.2 s; making them 7 s |

The causes at 1,000, largest first. All are "for each token, look at every permanent":

| Cause | Share, or cost |
|---|---|
| `LayeredPTNow` walks the battlefield for hone counters, for every creature, at every read. `ReadMemo` doesn't help: it is off while no continuous effect exists, so a plain board is slower than one with a lord | **88% of a round** |
| `PermanentViewOf` and `Amounts.FullCandidate` walk it for "what is attached to me" | about 30 ms a view |
| `DetectTapTriggers` looks at every permanent for each attacker tapped | most of the attack: 0.34 s, 3 s at 3,000 |
| `Attackers.FirstOrDefault`, `LegalBlockers`: every attacker, or attacker × blocker | 1,000 attackers into 1,000 blockers: not done in 28 s |
| `Costs.AbilityTotal`, `SpellTotal` look at every permanent for cost changes, for each Treasure | about 40 ms a pass |
| Tokens with a static ability of their own: `LayerEntriesNow` tries every token's effect on every token | 1,000: 1 to 3 s a pass |

**The trial** (`notes/identical-tokens-trial.diff.txt`, bench included) is a sketch, not the design: its key lacks combat facts and copies. It gives the same log bytes as 0.3.85 in 120 random games (seeds 0 to 59 and 500 to 559). An earlier form of it passed 1,950 engine tests before the run was stopped, with 2 failures, both structural: I11 (cost changes are read in `Costs`) and I20 (`AttachedTo` is read through `EffectHooks`). So put those two readers in those modules.

**Rejected: one object with a count in the state.** It would allow millions, but changes the state, the events and the log format, breaks "each token is its own object" at each target and choice, and touches about 100 places. Many sessions, for boards past 100,000.

## 2. What a group is
Two tokens on the battlefield are in one group when **all** of these are equal:
1. **The whole `GameObject` record except `Id`.** Compared as a record, so a field added later counts by itself. It holds the definition, owner, stored controller, tapped, damage, deathtouch mark, +1/+1 and hone counters, turn it entered, turn it last attacked, chosen type, colour or word, transformed, goaded, exerted, attack bars, prepared, class level, exile mark.
2. **What it copies:** its `CopyEntry` without `Id`, `ObjectId` and `Timestamp`, lists compared by content (707.2).
3. **Its place in combat:** whom or which planeswalker it attacks, blocked or not, removed from combat (506.4).

A token is **alone** (a group of one) when anything names it:
- it is attached, or something is attached to it (301.5, 303.4);
- it is in the affected set of an effect from a resolution (611.2c);
- it is the source of a continuous or replacement effect. Two such tokens have different timestamps (613.7d), and an effect between them can treat them differently;
- it is a target of anything on the stack or waiting to go there (115.1);
- it blocks, or is blocked by something; it is in a blocker order or a block requirement;
- it has used a once-each-turn ability, or an exile link names it;
- it has counters with other names (a list, compared by reference today).

Everything that isn't a token is alone. Being alone is always right, only slower: **when in doubt, alone.** A stack item or delayed trigger whose *source* is the token doesn't split it: no grouped answer reads that.

## 3. What splits or rejoins a group
| What happens | Rule | Effect |
|---|---|---|
| Tapped for an attack or a cost; untapped | 508.1f, 502.3 | leaves; rejoins |
| +1/+1 counter put on or removed | 122.1 | leaves; joins those with as many |
| Damaged; damage wears off | 120.3, 514.2 | leaves; rejoins |
| Equipped, enchanted; unattached | 701.3 | alone; rejoins |
| Made this turn, others earlier | 302.6 | separate, and stays so (the turn it entered differs) |
| Targeted; the spell or ability is gone | 115.1 | alone; rejoins |
| "Target creature gets +2/+0 until end of turn"; it ends | 611.2c, 514.2 | alone; rejoins |
| Another player gains control of one | 613.1b | alone |
| Becomes a copy; is a token copy | 707.2 | by what it copies |
| Attacks A, others attack B or nobody; combat ends | 508.1b, 511.3 | by what it attacks; after combat, by the turn it last attacked |
| Blocks or becomes blocked | 509.1 | alone until combat ends |
| Goaded, exerted, transformed, barred from attacking | 701.15, 701.43, 701.27, 508.1c | by the field |
| Leaves the battlefield | 400.7, 111.7 | gone from every group |
| An effect on all of them ("creatures you control get +1/+1") | 611.3a | stays: it is the same for each |

Ablations: leave tapped, damage, the copy, the attacked player, "is a target" and "in the affected set" out of the comparison, one at a time.

## 4. How it works
- **`TokenGroups.cs`**: one index for each `GameState`, in a `ConditionalWeakTable` beside `ReadMemo`; nothing in the state or on an object (I2, I10). It holds the groups by key and the permanents that are alone.
- **Carried forward.** After an event, `CommitLogged` makes the next state's index from the last one, moving only the tokens that event touched: tap, token made, damage dealt or removed, counter, attach, zone move. Attackers declared, untap all and any event without a rule of its own: built anew when next asked. Without carrying, 1,000 taps would cost 1,000 rebuilds.
- **Only stored facts are carried, never an answer.** Power, keywords and types are still worked out afresh for each state. I10's text says so after this slice, and a new invariant says that groups change speed only.
- **`ReadMemo`** keeps its answers by group instead of by object, and works while there are no effects too.
- **Loops that ask "does any permanent …"** go over groups and use one member's answer for all: `RunSbaOnce`, the watchers in `EngineWatchers`, `LegalAttackers`, `LegalBlockers`, `MayBeStoried`, `EmitPriorityRequest`, `AvailableAbilities`, mana sources, `PermanentViewOf` (made once, then the id changed). What they produce is put back in battlefield order. A loop not converted is still right.
- **Rare things get a list each**, also beside the state, so boards of all-different permanents gain too: hone counters, attachments by host, attackers by id, permanents that change costs, permanents that watch for events, effects that reach only their own source.
- **Small boards:** with fewer than about 24 tokens no groups are made. The test run also uses 2, so that the random games really group.

## 5. Identity, choices and what Play can rely on
- **Ids:** every token keeps its id. Requests list the same ids in the same order as today, and answers name ids as today. Nothing is chosen for the player.
- **"400 of these"** is 400 ids. Members of a group are the same to the rules, so any 400 do. No new answer type.
- **Attack:** one assignment per token; each is checked, with its group's answer. The declaration stays one event, then one tap each (508.1f).
- **Targets, sacrifices:** one option per token. Choosing one makes it differ; the rest stay grouped.
- **Triggers:** one for each token (603.2), each its own entry on the stack, ordered by its controller (603.3b), as today. Grouping them on screen is huge numbers 3. Measured: 1,000 attack triggers cost 4,000 passes at under 1 ms.
- **Combat damage** is dealt at once (510.2): one trigger group, one event for each token, each through the one hook (I6). State-based actions stay one check (704.3).
- **Sums** (life lost, "total power") add token by token through the numbers slice's module. Adding with a ceiling isn't the same as multiplying when signs mix.
- **Play** may pile tokens whose view, and whose entry in the pending question, are equal except for ids. The engine treats members of such a pile alike for that question. `PlayerApi` doesn't change. In the block question, members of one group share the same list object, so the page can send it once.
- **Preview and bots:** a preview runs on the same state, so it groups by itself. `PreviewMaxEvents` (20,000) becomes 20,000 plus 4 for each permanent; today 10,000 attackers run into it.

## 6. The proof
1. **Three-way logs**, seeds 0 to 999: before the slice, groups on, groups off (a test switch like `BypassReadMemo`), same bytes. Events and `RebuildFromLog` don't know groups, so old logs replay as they are.
2. **Checked mode** (tests only): in every state, the carried index equals one built anew, and for each group each member's own answers (controller, types, colours, power and toughness, keywords, ward, triggers, cost changes, may attack, may block, view without ids) equal the group's. On for seeds 0 to 199 and every test of §3.
3. **Token-heavy games:** 50 seeded games where one spell makes 300 tokens early, through 1 and 2.
4. **§3's table**, one test a row, and its ablations.

## 7. What it leans on
- **Numbers never flip:** the module for sums, and the cap on how many tokens one effect makes. It caps at a billion; memory ends far earlier (making 100,000 took 7 s). There is no limit in the engine, only a board that gets too slow, and the report says where.
- **Player-facing facts** adds public choices to the state. If one of them names a permanent, that token is alone.

## 8. Order of work, and what to cut
1. The bench and the three-way comparison. 2. The lists of rare things (most of the gain for passes). 3. The index, carried, with checked mode. 4. The loops, in §1's order. 5. The preview budget. 6. Tests, invariants, report. 7. R-13, last and alone.

It fits one build session: the trial did steps 2 to 4 roughly in part of one. **Cut first, in this order:** grouping blockers; tokens with a static ability of their own beyond the "own source" list (1,000 are then playable at about 0.03 s a pass and a 1 s attack; 3,000 aren't: the attack took 22 s). If the index itself doesn't fit, **split after step 2:** part one alone gives 1,000 tokens at about 0.05 s a pass and a 0.35 s attack; part two gives the fast attack and 3,000.

## 9. Risks for the reviewer to look at
- A converted loop reads a fact that isn't in the key. Checked mode is the guard: is its list of answers complete?
- An event with its own carry rule touches more than it says. Is each such event's list of touched objects right?
- The index is a memo that outlives one state, which D115 ruled out for answers. §4 keeps to stored facts; is that line clear enough in the code?
