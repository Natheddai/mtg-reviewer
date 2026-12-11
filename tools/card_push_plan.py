"""Rank card batches by engine gaps. Run from an mtg-compiler checkout:
python3 <path>/card_push_plan.py  (reads output/v06/deck-report.json and blocker-triage.json).
A card counts once every engine gap it is labelled with is in a batch so far; it may still need compiler patterns."""
import json,collections
r=json.load(open('output/v06/deck-report.json')); t=json.load(open('output/v06/blocker-triage.json'))
D={k:set(v['names']) for k,v in r['decks'].items()}
cg=collections.defaultdict(set)
for g in t['engineGaps']:
  for c in g['cardsBlocked']: cg[c].add(g['id'])
B=[("Equipment and keyword grants","keywords-new static-conditional trigger-grant granted-abilities equip-restricted trigger-attach"),
("Triggers: events, tokens, counters","trigger-events token-in-trigger trigger-counters trigger-watcher-filters trigger-targets intervening-if"),
("Lands and entering","entry-other activate-if-any mana-restricted hybrid-mana choose-on-entry multi-face"),
("Damage and rules changes","replacement-damage-rules rules-effects damage-targets attack-restrictions"),
("Amounts and 'if you do'","variable-amounts may-and-if-you-do multi-effect static-counted static-subtype-or-filter"),
("Zones, spells, dice","zone-return spell-continuous additional-cost activated-other-effects activated-cost-kinds dice destroy-nonCreature scry-draw-discard")]
S=set();done=set()
def pd(s): return ', '.join(f'{d[0].upper()} +{len(s&D[d])}' for d in ['dain','frodo','slow_samurai','vrondiss'])
for n,g in B:
  S|=set(g.split()); new={c for c,v in cg.items() if v<=S}-done; done|=new
  print(f'| {n} | {g} | {len(new)} | {pd(new)} | {len(done)} |'); print('   ',', '.join(sorted(new)))
print('left',len(cg)-len(done))
