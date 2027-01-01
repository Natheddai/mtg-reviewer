# Engine ruling: stack preview for "Resolve all"

Date: 2027-01-01 · **Built, reviewed and merged by Duet, Opus** (section 0 is in the state-based actions). One build session and one review session. Section 0 and the stopping point added 2027-01-01 by the reviewer of 0.3.94, before any build. No walkthrough: a read-only preview, no new decision type, no change to replacement, layers, copy, casting or pause/resume. If one turns out to be needed, stop and report.
Advances: ROADMAP "Huge numbers" 3 (`rulings/play/PLAY-2027-01-01-resolve-all.md` waits for it).

**In plain terms:** the engine tells the screen how many identical triggers are waiting and what happens if they all resolve. First, a small repair makes the bots about three times as fast. Cost: one build and one review. What could go wrong: an end result the engine can't promise, which it must say. Nothing is needed from you.

## Start from
Engine `main` (0.3.94), `HANDOFF.md`, and for section 0 the review `ENGINE-2027-01-01-967f0ee-review.md`. For section 1: `src/MtgEngine/EnginePreview.cs` (the sandbox, `Redact`, `PreviewRun`, `Drive`), D67.

## 0. First two commits: the bots' speed, and a sharper test
1. **Speed.** `RunSbaOnce` looks through every object for 704.5d and 704.6d at each check. Look only at ids made since the last check that found nothing (`_sbaClean`): a zone change makes a new id (400.7). Tried in review: `notes/probes-play-ahead/sba-made-since-clean.patch.txt`, three times as fast. Keep its debug check (the old full walk beside it), which CI runs; tidy the rest: the comment of `CommanderReturnOffers` back to its place, the condition written once. An ablation (too high an id) must fail a test by name. A test or seam that sets a state by hand starts from no `_sbaClean`.
   Proof: games 0 to 999 the same logs as 0.3.94, and `play-ahead-cost` before and after (goal 0.02 ms an answer on four threads). `PLAYER_API.md` §4zi gets the new figures.
2. **Probe E** of `notes/probes-play-ahead/Probe75.cs.txt` into `ImagineThreadTests`, a few seconds long, shown failing with the lock of `ReadMemo` taken off: today no test notices that.

## 1. Preview of the top of the stack
`PlayerSeat.PreviewStack(int count)`, read-only (I24), any seat, at a priority decision:
- `Run`: how many items from the top down are the same: same controller, same ability of the same card name, same targets, and resolving any of them does the same thing. What set a trigger off may differ only if the ability never reads it. In doubt they are not the same. Public facts and what the seat may see only (P2).
- The outcome of resolving the top `min(count, Run)` with nobody responding: each player's life, poison and hand and library size before and after; permanents gained and lost by name and count; counters changed. Triggers those resolutions cause are not resolved; say they will be waiting.
- `Complete` false with a plain reason whenever a number is not certain: a choice, a hidden card or random result, a "you may", a replacement order, a player losing partway. Never guess. State-based actions (704) that would end it are reported.
- Reuse the combat preview's rules for choices and hidden information (`PLAYER_API.md` §4c).

## 2. One screen fact
Outpost Siege's Khans or Dragons choice (614.12a, public) shows in `PermanentView.Chosen`, as a colour or creature type does. Read from the card's data, never its name (I9). The same for any other supported card that chooses a mode as it enters.

## Done when
- Tests on real cards: Soul Warden triggers (life before and after), an ability that creates tokens, two different triggers of one card (not one run), triggers with different targets (not one run), one that draws (not complete), and that a preview changes nothing and an opponent's hand never changes the answer.
- 1,000 identical triggers previewed in under 0.5 s; report the time.
- Additive `PlayerApi` change only; a player folder in `relay/`.

## Where to stop
- **Done with 0 to 2:** open the pull request and stop. Nothing else goes in.
- **At 150,000 tokens of context:** finish the test you are on, write `HANDOFF.md` (what is left), push, open the pull request, stop. Section 0 can be merged alone.
- The whole suite and the 1,000 games **once**, at the end, after changing the lists that name the version.

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code.

## Readings for the user
None.
