# Engine ruling: stack preview for "Resolve all"

Date: 2027-01-01 · **Built, reviewed and merged by Duet. Builder model: Sonnet. Reviewer model: Sonnet.** One build session and one review session. No walkthrough: a read-only preview, no new decision type, no change to replacement, layers, copy, casting or pause/resume. If one turns out to be needed, stop and report; the slice then runs on Opus.
Advances: ROADMAP "Huge numbers" 3 (`rulings/play/PLAY-2027-01-01-resolve-all.md` waits for it).

**In plain terms:** the engine tells the screen how many identical triggers are waiting and what happens if they all resolve. Cost: one build and one review. What could go wrong: an end result the engine can't promise, which it must say. Nothing is needed from you.

## Start when
After the play-ahead slice, ahead of card group 3: "Resolve all" is next but one in the user's Play order.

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

## Hard limits
Checklist: `notes/engine-slice-checklist.md`. No new cards, no per-card code.

## Readings for the user
None.
