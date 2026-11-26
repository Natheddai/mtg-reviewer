# Copying, cloning, counters and "enters" effects: a reference

Reviewer, 2026-11-26. Source: Comprehensive Rules effective 2026-11-06 (engine copy: `docs/cr/MagicCompRules_20261106.txt`). Every line cites its rule; rule text is paraphrased except for short quotes. Engine status is as of release `89afa3e` (0.3.10). When a ruling cites this note, the CR text it names is the authority, not this note.

## 1. Five ideas everything else follows from

1. **A card that changes zones becomes a new object** with no memory of its old life (400.7). The exceptions are narrow and listed in 400.7a–m.
2. **Counters belong to the object, not the card.** They are not retained when the object changes zones; they aren't "removed", they just cease to exist (122.2).
3. **A copy takes only the "copiable values"** (707.2): what's printed (name, mana cost, color indicator, types, rules text, P/T, loyalty, defense), as modified only by other copy effects, face-down status, and "as … enters" abilities that set P/T. **Not copied:** other effects (type- or text-changing effects, pump spells, granted abilities), status (tapped, flipped and so on), counters, stickers.
4. **"Enters with…", "As this enters…", "enters as…" and "enters tapped" are replacement effects**, not triggers (614.1c, 614.1d). They are static abilities that happen as part of the event that puts the permanent onto the battlefield (603.6d). Nothing goes on the stack, and nobody can respond between the permanent arriving and the effect applying.
5. **Which "enters" replacements apply is judged by the permanent as it would exist on the battlefield** (614.12). That includes being a copy, which is why a copy's own copied "enters with" text works.

## 2. Counters: where they came from decides what happens

| Situation | Result | Rule | Engine |
|---|---|---|---|
| Counters put on by another effect (e.g. a sorcery: "put two +1/+1 counters on target creature"); the creature dies and returns | Returns with **none** | 122.2, 400.7 | Correct since C0 (`Test_C0_F1_*`) |
| The card's own "enters with two +1/+1 counters"; it dies and returns | Returns with **two**: the new object enters and its own ability applies again | 614.1c, 122.6 | Correct (C1) |
| An effect returns it "with a +1/+1 counter" (e.g. undying) | One counter, from that effect, as it enters | 122.6 | Not checked here |
| "Put" counters: does entering with counters count as counters being "put" on it? | **Yes**: "put" covers both putting counters on a permanent and an object given counters as it enters | 122.6 | Clone's extra counters are still put on *after* entry (O-18) |
| Who puts counters on an entering object | The effect may say; otherwise its controller | 122.6a | Not checked here |
| **Copying** a creature that has counters | The copy **never** gets them, whatever the kind | 707.2 | Correct |

## 3. Copies of permanents: Clone, token copies, "becomes a copy"

| Kind | What it is | Key rules | Engine |
|---|---|---|---|
| **Enters as a copy** (Clone: "you may have this creature enter as a copy of…") | Becomes a copy *as* it enters, not after. Copied "enters with / as … enters / enters tapped" abilities **do** apply. Copied ETB triggers **do** trigger. | 707.5 (its example: a Clone of Skyshroud Behemoth enters tapped with two fade counters) | Correct: self entries come from the copied definition (C1); copied ETBs fire |
| **Token that's a copy** ("create a token that's a copy of target creature") | Same: 707.5 covers objects that enter "that's a copy". The token's characteristics are the copiable values (111.3, with Spitting Image as the example). | 707.5, 111.3, 614.12 (its Voice of All example: the token's controller makes the "as this enters" choice) | **Gap D41:** card-level "enters tapped" works, but a token copy **ignores copied "enters with" replacement abilities.** That's wrong under 707.5; it's declared, and rare in the decks. |
| **Becomes a copy while staying on the battlefield** (Unstable Shapeshifter, Vesuvan Doppelganger's upkeep) | No new object, so no ETB or LTB triggers, and no "enters" replacements. Non-copy effects already on it keep applying (its Giant Growth stays). | 707.4 | Not implemented |
| **Copy of a copy** | Copies the copy's copiable values, i.e. whatever it is copying, plus any exceptions it gained | 707.3, 707.9a (the Clone copying the Doppelganger example) | Not checked here |
| **Choices made for the original** ("as this enters, choose a color/creature type") | Not copied. The copy's controller makes a new choice as it enters. | 707.6, 614.12a (choice made before it enters) | Unknown: worth a test when such a card is supported |
| **Exceptions** ("…except it's 7/7", "…except it's legendary", "…except it enters with X additional counters") | Part of the copying process. A "set this characteristic" exception drops the original's ability that defines it (Tarmogoyf copied as 7/7 loses its P/T ability). A conditional exception is judged as if applied without it ("if it's a creature"). An "enters with additional counters" exception is an extra effect, lost if another copy effect is applied afterwards. | 707.9a–g | Clone's counter exception is added after entry (O-18) |
| **Double-faced** | Copy the face that's up. A *token* copy of a double-faced permanent is itself double-faced. | 707.8, 707.8a | Not supported (multi-face is a later slice) |
| **Copy of a nonexistent object** | No token is created, unless the effect uses last known information | 111.12 | Not checked here |

**Layers:** copy effects are applied first, in layer 1a, before everything else (613.2a). That's why a pump spell on the original doesn't carry over: it's a later layer, and not copiable.

## 4. Copies of spells and abilities (a different thing)

| Situation | Result | Rule | Engine |
|---|---|---|---|
| Copying a spell or ability (Fork, Twincast) | A copy goes on the stack. It isn't cast (or activated), so "whenever you cast" doesn't trigger. It copies the original's characteristics **and** its decisions: modes, targets, X, kicker, costs paid. Choices made on resolution aren't copied. | 707.10 | Supported for the shipped copy effects |
| New targets | Only if the effect says so; you may keep illegal ones, but new ones must be legal | 707.10c | Supported where shipped |
| A spell copy outside the stack | **Ceases to exist** (a state-based action). It never goes to the graveyard. | 707.10a | Correct (I17) |
| A copy of a **permanent** spell resolving | Becomes a **token** as it resolves. It is **not "created"**, so "whenever you create a token" doesn't see it. | 111.13 | Not checked here |
| "Cast a copy of" a card | Follows the casting rules: it *is* cast | 707.12 | Not supported |

## 5. Replacement effects vs triggered abilities (the distinction behind most of the above)

| | Replacement ("enters with", "instead", "enters tapped") | ETB trigger ("When this enters, …") |
|---|---|---|
| Uses the stack? | No: it happens as part of the event (603.6d) | Yes: triggers, then resolves later (603.6a) |
| Can opponents respond between? | No | Yes |
| On a copy | Applies if the copiable text has it (707.5) | Triggers if the copiable text has it (707.5) |
| Several apply to one event | The affected object's controller (or the affected player) picks the order (616.1). Self-replacement effects go first (614.15). | APNAP ordering of triggers |
| Example difference | "Enters with two +1/+1 counters": a 3/3 the moment it exists, so it never dies as a 1/1 to a -1/-1 effect | "When this enters, put two +1/+1 counters on it": a 1/1 until the trigger resolves |

## 6. Open engine items this note touches
- **D41 / O-16:** token copies ignore copied "enters with" replacement abilities. 707.5 makes the correct behaviour level-1 clear, so this is a known wrong result, not an interpretation question.
- **O-18:** a Clone's "additional counters" exception lands after entry instead of with it (122.6). It matters only for effects that care when the counters arrive.
- **O-15:** "enters" replacements from *other* sources ("creatures your opponents control enter tapped") are not in yet.
- **D42:** no order choice among self entries made applicable by a redirect; 614.12's "loses all abilities" example is ignored.
- **707.4, 707.6, 707.8, 707.12, 111.13:** not supported or not tested. Each needs a test once a card in the decks needs it.
