"""Removed-lines check (REVIEWER_START 3.6). Run inside a builder clone:
    python3 <path>/removed_lines.py <old-sha> <new-sha> [files...]   (default: CLAUDE.md HANDOFF.md)
Prints each clause (>=25 chars, punctuation-insensitive) of the old Start/State docs that appears in no
live .md at <new-sha>. History folders (reports/, rulings/, docs/archive/) and CHANGELOGs don't count as
"kept": nobody reads them at session start. Beside each hit: the closest line in the new live docs and its
similarity, so rewordings (high score) can be told from real losses (low score) without opening files.
A clause whose only surviving copy is in CHANGELOG is listed with "[changelog]": fine for finished
history, a loss for a standing rule."""
import difflib, re, subprocess, sys

HISTORY = ('reports/', 'rulings/', 'docs/archive/', 'notes/archive/', 'notes/status-archive.md')

def show(rev, p):
    return subprocess.run(['git', 'show', f'{rev}:{p}'], capture_output=True, text=True).stdout

def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()

base, head = sys.argv[1], sys.argv[2]
targets = sys.argv[3:] or ['CLAUDE.md', 'HANDOFF.md']
files = subprocess.run(['git', 'ls-tree', '-r', '--name-only', head], capture_output=True, text=True).stdout.split()
md = [f for f in files if f.endswith('.md') and not f.startswith(HISTORY)]
live = [f for f in md if 'CHANGELOG' not in f]
live_text = {f: show(head, f) for f in live}
corpus = ' '.join(norm(t) for t in live_text.values())
changelog = ' '.join(norm(show(head, f)) for f in md if 'CHANGELOG' in f)
lines = [(f, l.strip()) for f, t in live_text.items() for l in t.splitlines() if len(norm(l)) >= 15]
keys = [norm(l) for _, l in lines]

hits = 0
for p in targets:
    raw = re.sub(r'\s+', ' ', show(base, p))
    for cl in re.split(r'(?<=[.;:!?)])\s+|\s+—\s+', raw):
        n = norm(re.sub(r'^\W*(\d+[a-z]?\.|C\d\.)\s*', '', cl))
        if len(n) < 25 or n in corpus:
            continue
        hits += 1
        tag = ' [changelog]' if n in changelog else ''
        best = difflib.get_close_matches(n, keys, n=1, cutoff=0)
        if best:
            i = keys.index(best[0])
            score = difflib.SequenceMatcher(None, n, best[0]).ratio()
            print(f'{p}{tag}: {cl[:150]}\n    ~{score:.2f} {lines[i][0]}: {lines[i][1][:150]}')
        else:
            print(f'{p}{tag}: {cl[:150]}')
print(f'-- {hits} clause(s) not found verbatim in live docs', file=sys.stderr)
