# Card-schema review for duplicates (the groundwork the roadmap asks for)

Read from the 0.3.86 manifest and all 4527 supported cards. Three questions were set for it: duplicates, schema version gaps, mutation coverage (`ROADMAP.md` "Later" 1).

## The same meaning written two ways
| Meaning | Forms in use (supported cards) | Keep |
|---|---|---|
| destroy all | `destroyAll` (2), `destroy` with `mode: each` (1) | one node with `mode` |
| attacking creatures | `"attacking": true` (8), `"state": ["attacking"]` (16) | `state` |
| one keyword granted | `keyword` (562), `keywords` with one entry (20) | `keyword` for one, `keywords` for two or more |
| one token | `count` left out (200), `count: 1` (37) | left out |
| a spell's target | the word in `spell.targets` and again the selector in the effect | the selector; the word follows from it |
| what an effect may do where | about ten tables (`activatedTargets`, `triggerListTarget`, `triggerTargetAny`, `qualifiedTarget`, `spellGroups`, `activatedGroups`, `effectLists`, `eachTarget`, `destroyGroup`, `triggerTarget`) | one table: effect, place, selector |
| whole-ability patterns (engine D93) | 72 in `abilityShapes`; several fit one or two cards | keep only what no general form covers |

The last two rows are also why group 3 of the ranking is large: the engine can destroy a creature and can pick a nonblack permanent, but no table lists the two together.

## Who does what
- **Engine** (first part of the any-target, any-place slice; its schema version rises once, I13): the one table; D93 patterns lowered to general forms where one exists; the version gaps and mutation coverage left from E10 (`rulings/engine/archive/ENGINE-2026-12-23-e10-mana-dice-counts.md` point 5). Old card files keep loading. No supported card changes behaviour.
- **Compiler** (the re-pin after it): write each meaning in the kept form only. Until then its output stays byte-identical; the groundwork slice changes none of this.
