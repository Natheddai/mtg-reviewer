# Compiler slice checklist (rulings link it; a ruling adds its pin, its cards and their risky cases)

## Cards and tests
- A card counts when it passes the engine checker and the text check; report a miss with the checker's reason. Other cards the same shapes cover come along.
- A manifest shape is taken only as listed (C3). A test per new shape and per refusal by name (C4, C8); test shapes with unequal numbers.
- Compare `card-status.tsv` before and after the re-pin alone; name every card lost and why. Regenerate outputs, decks and corpus line.

## Every new deck card is played by `tools/play_cards.py`, in CI
- A real game on the pinned engine, every ability and mode used, compared with the card text and Wizards rulings, never with the compiled JSON or what the engine did. If they disagree, report it.
- Numbers other than 1; conditions once true and once false; exact values, never "at least".
- **Every check can fail:** with the ability or mode removed (`--mutants`), and with one detail of the compiled card changed (duration, "you control", "an opponent controls").
- Every "can't" or "not yet" has a control in the same script where it does happen, on a turn and with the means where it could.
- The relayed `MtgEngine.dll`, public members only; same result every run; no network. An engine fault goes in the report and the card counts as unsupported.

- The checker passes creatures and lands without using their own activated abilities. Script one card per target description that is new in an activated ability; the reviewer runs `tools/play_shapes.py` over all new cards.

## Finishing
- Out of room: finish the script for the cards you have rather than adding cards without it.
- Report also has: deck lines before and after, cards lost, engine faults, skips.
- A new module is named after what it reads, never the slice. Nothing from Forge's files; no Magic reading from memory.
