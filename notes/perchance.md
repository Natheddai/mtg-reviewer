# Perchance (parked 2026-12-11)

Moved out of REVIEWER_START §7: it needs the user to paste, and the user relays nothing now. Kept for reference.

- **Use for:** bulk generation from a fixed template with a machine gate downstream (DSL translation → compiler intake); round-trip "what did this drop" diffs; tagging.
- **Never for:** CR numbers, interaction chains/loops, setup legality, deciding disagreements, code/tests/design, confidence fields.
- Measured: batch 02 got 11/11 accepted and correct; batch 01 got 2/20 with 18 honest "unsure" and none wrong.
- **Fixture pipeline:** Perchance writes → reviewer rules-check → builder legality review → encode. Only for vocabulary that loads now or next slice.
