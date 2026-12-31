# Engine review: restricted mana offers (0.3.85, PR 66)

Verdict: approve. Head `10d02c8`, merged as `4b4405e`. Ruling: `ENGINE-2026-12-28-restricted-mana-offers.md`.

## Checked
- CI green on the head (test, suite, surface, four game shards, dist-check, lint); no new warnings.
- The source diff, read whole. CR 106.6, 109.2, 601.2g, 605.3a match the citations. Restricted mana is planned first, only for spells and abilities it may pay for; attack costs and payments made while something resolves still leave it out.
- The five new tests pass, and all five fail with the planning line removed.
- 200 bot-v1 and 200 random games with the four decks on the new build (seeds 2000-2199): 0 agent errors, 0 replay failures.

## Known gap (as the builder reported)
- Crucible of the Spirit Dragon's stored mana is still not counted when casts are offered (its ability removes X counters). Its colourless tap is.

## Not blocking
- No own test for a Saga spell with Fíli and Kíli (same selector as the tested ones).
- A large board of restricted sources was not timed.
- The random games on seeds 0-249 are unchanged, so they do not exercise the new planning.

## Not checked
- Whether any of the 400 games actually paid through Haven or Fíli and Kíli in a planned payment.
