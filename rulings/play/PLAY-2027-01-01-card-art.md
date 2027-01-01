# PLAY 2027-01-01: card art

2027-01-01. Builder: Sonnet. Reviewer: Sonnet. No walkthrough.

**Advances:** `ROADMAP.md` "New game screen", Art.

**In plain terms:** a button downloads the real card pictures for your decks, and the cards on screen use them. Cost: one
build and one review. What could go wrong: pictures too small to read, or a token left without one. Nothing is needed
from you until the link arrives.

## Start when
Play speed is merged (done). Branch from `origin/main`. Ask the coordinator for newer bug reports first.

## Goal (the user's spec: mtg-play `docs/SCREEN.md`, "Card art" and "Limits"; read it)
Optional real card images. Nothing downloads until the user confirms; the game works fully offline without them.

## Build
1. **Button and confirmation** naming Scryfall, the number of files and the rough size. Cancel downloads nothing. Show
   progress, allow stopping, and a second run fetches only what is missing.
2. **What:** only cards and tokens of the four decks (basic lands included), one image each, both faces of a double-faced
   card. Full card images, never a crop, so artist and copyright are on the picture. Find cards by the decks' `oracleId`
   (`/cards/collection`, 75 a request) and tokens by what Scryfall links to those cards. A token or card that can't be
   matched for certain keeps its plain face; never guess one.
3. **Manners:** check Scryfall's API page for the current rules; send a `User-Agent` naming the app (no personal detail)
   and an `Accept` header; stay under its request rates; keep their image rules (no cropping, covering, stretching or
   recolouring).
4. **Where:** the program downloads, into a folder in the user's local app data, so a new build finds them. The page only
   ever loads from `127.0.0.1`. No image in the repo, a build, a bug report or a record.
5. **On screen:** art replaces the plain card on the table, in hand, in pickers, in the move panel and in "Card you point
   at". The name strip stays and doesn't cover artist or copyright. Everything the plain card tells about the game (power
   and toughness now, counters, damage, tapped, summoning sick, attacking, targets, picked) stays readable on the art.
6. **P7:** change its text and tests in this slice to the one approved exception: this download, after confirmation, to
   Scryfall's two hosts only.

## Carried from the PR 39 review
- A repeated trigger with other targets is skipped at play speed, repeats add no count, and the last one carries into a
  new game. Put targets in what makes two the same, show the count, reset it.
- While a move shows, keep "Card you point at" working.
- When moves aren't watched (Instant), take no extra seat view after each step.
- A trigger's words say "P1" to "P4" on the page: show the deck names (and "you"); change no record.

## Done when
Tests against a local stand-in server (no real network in tests): nothing is requested before the confirmation; only the
two hosts and only the decks' cards and tokens; a stopped download resumes; with no images the page is as today. The
screen check passes with art and without, at 1920x1080, normal and Large; `verify` on real Windows 0 faults; CI green.
The report says how many files and how big, which cards or tokens stayed plain and why, and says plainly if the real
download could not be run in the builder's container. A Windows build for the user.

## Readings for the user
None.
