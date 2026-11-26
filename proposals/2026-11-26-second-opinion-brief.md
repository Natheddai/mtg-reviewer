# Second-opinion brief: session-start docs for a multi-chat AI build

**Context, in short.** One human runs three separate AI chats on a hobby project: an Engine builder (a C# rules engine), a Compiler builder (Python) and a Reviewer, which verifies the builders' GitHub pushes and writes rulings. Each chat starts fresh and learns its job only from docs: a builder's `CLAUDE.md` + `HANDOFF.md` + invariants, and for the reviewer, the files attached to its claude.ai Project. The attached proposal (`2026-11-26-session-start-overhaul.md`) restructures these docs.

**Constraints from the user:** no hard line limits (a past trim lost valuable lines); avoid growing complexity; worried about "lost in the middle" (models attending less to the middle of long context).

**Please answer only these, briefly:**
1. Is the three-layer split (**Start** with no state / **State** replaced each slice / **Reference** indexed and read on demand) the right shape against lost-in-the-middle? Does any layer still invite drift?
2. Is "every moved line must have a recorded new location, checked by script" a sound guard against losing valuable lines without a line limit? Is there a simpler guard?
3. The GitHub connect-and-verify checklist (§4, two routes: the GitHub plugin tools, and git through the session proxy): anything missing that would make a fresh chat fail silently? Is "use whichever route works" safe, or should one route be mandatory?
4. Anything in §3–§5 you'd **remove** to keep complexity down?
