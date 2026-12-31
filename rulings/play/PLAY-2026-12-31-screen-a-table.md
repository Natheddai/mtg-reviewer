# Play ruling: screen A, the new table and plain cards

Date: 2026-12-31 · **Builder model: Sonnet. Reviewer model: Sonnet.** Two build sessions at most and one review session. No walkthrough.
Advances: ROADMAP "New game screen", slice A.

**In plain terms:** the game looks like your first picture: opponents on top, you below, whole cards in their colours with symbols. You get a Windows build to try. Cost: one or two builds and one review. What could go wrong: something fits badly on your screen. Nothing is needed from you until the link arrives.

## Start when
Now (user, 2026-12-31: it waits for neither the friends release nor Duet). Ask the coordinator for newer bug reports first.

## Read
mtg-play `docs/SCREEN.md` and both pictures (words win over pictures). Use the Frontend Design skill. Hand-written HTML, CSS and JavaScript, no packages (P7). No rules logic in the page: it shows what the view gives (P2).

## Build
1. **Layout** as in SCREEN.md "Layout": seats, the right column (stack, effects in play, log, card pointed at), hand at the bottom. The turn bar with the phases. The menu (report a bug, Large text, concede, quit).
2. **Spots** per player for creatures, artifacts, enchantments and lands, by the view's types (a creature goes with creatures, a land with lands). Mana rocks stay with artifacts until slice C.
3. **Whole cards**, one size on the battlefield. Equipment and auras tucked behind what they're on, names showing (`attachedTo`). Tapped cards sideways. Every label today's cards carry stays reachable (on the card or in "card pointed at").
4. **Look** as in SCREEN.md "Look": card colours and blends, the type where art would be, our own drawn mana and type symbols (no Wizards files or fonts) with a sword for equipment, plain sans-serif, "…" for long names. Colour is never the only sign: symbol or word too.
5. **Large text** setting, remembered.
6. **Short numbers:** life, counters, power/toughness, counts and mana above 9,999 are shortened, exact on hover.
7. Every question the page can ask today still works and is visible without scrolling the page.

Lands and tokens may be plain rows that wrap; piles are slices B and C. The "In effect now" panel may stay hidden until C.

## Done when
- A browser check in `tools/verify` loads a made-up four-player turn-40 state (at least 30 permanents a seat, attachments, tapped cards, long names, a full hand, a long stack) and fails when, at 1920x1080, with and without Large text: two cards overlap other than tucked or piled; any of the player's cards or the question is off screen; a card name is under 12px (16px Large); any text is under 4.5:1 contrast. An oversized opponent area scrolls by itself. `verify-windows` runs it.
- `verify` on real Windows ends with 0 faults; P2/P3 page tests pass; CI green on Windows and Linux.
- The report attaches screenshots of the check (normal and Large) and gives the `mtg-play-<version>-windows` download link.

## Readings for the user
The picture's menu item "layout" is read as the Large text setting.
