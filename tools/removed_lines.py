"""Removed-lines check (REVIEWER_START 3.5). Run inside a builder clone:
python3 <path>/removed_lines.py <old-sha> <new-sha> [files...]   (default: CLAUDE.md HANDOFF.md)
Prints clauses (>=25 chars, punctuation-insensitive) of the old Start/State docs found in no non-CHANGELOG .md at <new-sha>.
Reworded lines still show: read each hit against the new docs by hand."""
import subprocess,re,sys
base,head=sys.argv[1],sys.argv[2]
def show(rev,p):
    r=subprocess.run(['git','show',f'{rev}:{p}'],capture_output=True,text=True); return r.stdout
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
files=subprocess.run(['git','ls-tree','-r','--name-only',head],capture_output=True,text=True).stdout.split()
corpus=' '.join(norm(show(head,f)) for f in files if f.endswith('.md') and 'CHANGELOG' not in f)
for p in (sys.argv[3:] or ['CLAUDE.md','HANDOFF.md']):
    old=norm(show(base,p).replace('\n',' '))
    raw=re.sub(r'\s+',' ',show(base,p))
    for cl in re.split(r'(?<=[.;:!?)])\s+|\s+—\s+|\n',raw):
        n=norm(re.sub(r'^\W*(\d+[a-z]?\.|C\d\.)\s*','',cl))
        if len(n)<25: continue
        if n not in corpus: print(f'{p}: {cl[:200]}')
