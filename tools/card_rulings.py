"""Official card rulings, offline (REVIEWER_START 5, authority level 2).
    python3 tools/card_rulings.py "<card name>" ["<card name>" ...]
Finds each card by exact name (case-insensitive; a double-faced card also matches either face) in
relay/oracle/, then prints its rulings from relay/rulings/ with date and source. Only source "wotc" is an
official Wizards ruling; "scryfall" lines are Scryfall's own notes. Quote a ruling as:
"<comment>" (Wizards ruling, <date>, Scryfall rulings bulk 2026-11-13, oracle_id <id>)."""
import glob, gzip, json, os, sys

SKIP = {'art_series', 'token', 'double_faced_token', 'emblem'}  # not game cards
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'relay')

def lines(pattern):
    path = sorted(glob.glob(os.path.join(ROOT, pattern)))[-1]
    with gzip.open(path, 'rt', encoding='utf-8') as f:
        for line in f:
            line = line.strip().rstrip(',')
            if line.startswith('{'):
                yield json.loads(line)

wanted = {n.lower(): n for n in sys.argv[1:]}
if not wanted:
    sys.exit(__doc__)
found = {}
for card in lines('oracle/oracle-cards-*.jsonl.gz'):
    if card.get('layout') in SKIP:
        continue
    names = [card['name']] + card['name'].split(' // ')
    for n in names:
        if n.lower() in wanted and 'oracle_id' in card:
            found.setdefault(wanted[n.lower()], (card['name'], card['oracle_id']))
rulings = {}
ids = {oid for _, oid in found.values()}
for r in lines('rulings/rulings-*.jsonl.gz'):
    if r['oracle_id'] in ids:
        rulings.setdefault(r['oracle_id'], []).append(r)
for asked in sys.argv[1:]:
    if asked not in found:
        print(f'{asked}: not found in relay/oracle/\n')
        continue
    name, oid = found[asked]
    rs = sorted(rulings.get(oid, []), key=lambda r: r['published_at'])
    print(f'{name} (oracle_id {oid}): {len(rs)} rulings')
    for r in rs:
        print(f"  {r['published_at']} [{r['source']}] {r['comment']}")
    print()
