# Play ruling: the Hard bot, second session

Date: 2027-01-01 · **Builder model: Sonnet. Reviewer model: Sonnet.** One build session, one review. No walkthrough.
Advances: ROADMAP "Hard bot and Deck Lab bot", step 2. Adds to `PLAY-2027-01-01-hard-bot.md`; where they differ, this wins.

**In plain terms:** Hard won 48.9% and needs 50%. One more round to make it stronger, then one long test on new games.
If it still falls short, you get the numbers and decide. Nothing is needed from you now.

## Build
- Same branch and pull request. Improve how Hard searches or scores. All limits of the first ruling stay.
- A change in choices makes it `bot-hard` 1.1.0, with a new pinned record.
- Practise on seeds 2000-2999. Seeds 100000-100999 are used up: don't tune on their games or records.
- The findings of `PLAY-2027-01-01-34ea743-review.md`.

## Done when
- At least 50% of 1,000 games, **seeds 101000-101999**, `--rotate-agents`, run once at the final bot code.
- The time limit (typically under 1 s, never over 3) measured with one game at a time, and reported beside the long run.
- The rest of the first ruling's "Done when".

## Readings for the user
None.
