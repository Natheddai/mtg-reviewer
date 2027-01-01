#!/usr/bin/env python3
"""Rank the groups of unsupported cards by how many cards each group would FINISH (2026-12-31).

    python3 tools/bucket_rank.py <mtg-compiler checkout> <capabilities-x.y.z.json> [out.json]     # about 30 s

For every card whose text the compiler cannot read, a crude reader takes each unread line apart (trigger or cost, then
effects), lets the compiler read the parts it knows in any place, joins them, and asks the compiler's own ManifestOracle
whether the engine takes the result. NOW: every line would load on that engine. E ...: known parts, but the engine has no
shape for the combination. K, T, C, S, M, X: words nobody reads yet. It says nothing about keywords that add rules (boast,
channel, exhaust), and every number is an upper bound: read the cards before ruling a slice. It is no compiler: never copy
its readings into one (C4). Confirm NOW with the relayed checker, one hand-written card per form.
"""
import sys,json,re,collections,functools,copy,csv
ROOT,MANIFEST=sys.argv[1].rstrip('/'),sys.argv[2]
sys.path[:0]=[ROOT,ROOT+'/tools']
import corpus_line as cl
from deck_report import compile_card, normalize_card, schema_first_verdicts
M=json.load(open(MANIFEST)); S=json.load(open(f"{ROOT}/schema/card-dsl.v{M['dsl']}.json"))
O=None
def oracle():
    global O
    if O is None: O=cl.ManifestOracle(M)
    return O
NUM={'a':1,'an':1,'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10}
def num(s): return NUM.get(s) or (int(s) if s.isdigit() else {"kind":"x"} if s=='x' else None)
YOU={"controller":"you","of":"player"}
EOT={"duration":"untilEndOfTurn"}
TYPES={'creature':'Creature','artifact':'Artifact','enchantment':'Enchantment','land':'Land','planeswalker':'Planeswalker'}
COL={'white':'W','blue':'U','black':'B','red':'R','green':'G'}
KWS=['flying','first strike','double strike','trample','haste','vigilance','lifelink','deathtouch','indestructible','hexproof','menace','reach','shroud','defender','flash']
kwid=lambda k:k.strip().replace(' ','_')
def mini(text,typ):
    c={"name":"Zzyx Probe","type_line":typ,"mana_cost":"{2}","oracle_text":text,"oracle_id":"x","layout":"normal","colors":[],"color_identity":[]}
    if 'Creature' in typ: c['power']='2'; c['toughness']='2'
    try: card,ph=compile_card(c,M['dsl'],M)
    except Exception: return None
    return card
@functools.lru_cache(None)
def trigger(t,cond):
    c=mini(f"{t}, {cond+', ' if cond else ''}draw a card.","Creature — Human")
    if not c or len(c.get('abilities',[]))!=1: return None
    a=c['abilities'][0]
    if a['kind']!='triggered': return None
    a=copy.deepcopy(a); a.pop('effects'); return a
@functools.lru_cache(None)
def cost(t):
    for ty in("Creature — Human","Artifact","Artifact — Equipment"):
        c=mini(f"{t}: Draw a card.",ty)
        if c and len(c.get('abilities',[]))==1 and c['abilities'][0]['kind']=='activated':
            a=copy.deepcopy(c['abilities'][0]); a.pop('effects'); return a
    return None
def sel(t):
    """target phrase -> selector or None"""
    t=t.strip(); s={"mode":"target","of":"permanent"}
    m=re.match(r'^(up to one )?(another |other )?(up to one )?target (.*)$',t)
    if m:
        if m[1] or m[3]: s["quantity"]={"upTo":1}
        if m[2]: s["other"]=True
        t=m[4]
    else:
        m=re.match(r'^(all|each) (other )?(.*)$',t) or re.match(r'^()(other )?(.+s\b.*)$',t)
        if not m: return None
        s["mode"]="each"; t=m[3]
        if m[2]: s["other"]=True
    if t in('player','opponent','player or planeswalker','opponent or planeswalker'):
        r={"mode":s["mode"],"of":"player"}
        if 'opponent' in t: r["controller"]="opponent"
        return r
    for rx,k,v in [(r' you control$','controller','you'),(r" (an opponent controls|you don't control|your opponents control)$",'controller','opponent')]:
        if re.search(rx,t): s[k]=v; t=re.sub(rx,'',t)
    m=re.search(r' with (power|toughness|mana value) (\d+) or (less|greater)$',t)
    if m: s["stats"]=[{"stat":{'mana value':'manaValue'}.get(m[1],m[1]),"op":"<=" if m[3]=='less' else ">=","value":int(m[2])}]; t=t[:m.start()]
    m=re.search(r' with ([a-z ]+)$',t)
    if m and m[1] in KWS: s["VKW"]=[kwid(m[1])]; t=t[:m.start()]
    m=re.search(r' without ([a-z ]+)$',t)
    if m and m[1] in KWS: s["notKeywords"]=[kwid(m[1])]; t=t[:m.start()]
    if s["mode"]=="each" and t.endswith('s'): t=t[:-1]
    if t.endswith('attacking or blocking creature'): s["types"]=["Creature"]; s["anyOf"]=[{"state":["attacking"]},{"state":["blocking"]}]; return s
    parts=re.split(r', or |, | or ',t)
    ty=[];neg=[];col=[]
    for w in t.replace(',','').split():
        if w in('or','and'): continue
        if w in TYPES: ty.append(TYPES[w])
        elif w=='permanent': pass
        elif w.startswith('non') and w[3:] in TYPES: neg.append(TYPES[w[3:]])
        elif w.startswith('non') and w[3:] in COL: s.setdefault("VNOTCOLORS",[]).append(COL[w[3:]])
        elif w in('tapped','untapped','attacking','blocking'): s.setdefault("state",[]).append(w)
        elif w in COL: col.append(COL[w])
        elif w=='token': s['token']=True
        elif w=='nontoken': s['token']=False
        elif w in('legendary','basic'): s['supertypes']=[w.title()]
        elif w.title() in M['v06']['subtypes'] : s.setdefault('subtypes',[]).append(w.title())
        else: return None
    if col: s['colors']=col
    if neg: s['notTypes']=neg
    if len(ty)==1: s['types']=ty
    elif ty:
        if ' or ' in t: s['anyTypes']=ty
        else: s['types']=ty
    return s

def _tag(a,t): CRUDE.add(t); return a
CRUDE=set()
_cost0,_trig0=cost,trigger
def obj(t):
    t=t.strip(); o={"of":"permanent","controller":"you"}
    m=re.match(r'^(an?|another|two|three|four|five) (.*)$',t)
    if not m: return None
    if m[1]=='another': o["other"]=True
    n=num(m[1]) if m[1]!='another' else 1
    w=m[2]; w=w[:-1] if n>1 and w.endswith('s') else w
    for p in w.split():
        if p in TYPES: o.setdefault("types",[]).append(TYPES[p])
        elif p=='legendary': o["supertypes"]=["Legendary"]
        elif p.title() in M['v06']['subtypes']: o.setdefault("subtypes",[]).append(p.title())
        elif p=='permanent': pass
        else: return None
    return n,o
def cost(t):
    a=_cost0(t)
    if a: return a
    cs=[]
    for p in re.split(r', (?:and )?',t):
        p=p.strip(); l=p.lower()
        m=re.match(r'^((?:\{[^}T]+\})+)$',p)
        if m: cs.append({"cost":"mana","amount":p}); continue
        if p=='{T}': cs.append({"cost":"tap"}); continue
        if p=='{Q}': cs.append({"cost":"untap"}); continue
        m=re.match(r'^pay (\d+) life$',l)
        if m: cs.append({"cost":"payLife","amount":int(m[1])}); continue
        if l in('sacrifice zzyx probe',): cs.append({"cost":"sacrifice","selector":{"self":True}}); continue
        if l in('exile zzyx probe',): cs.append({"cost":"exile","selector":{"self":True}}); continue
        m=re.match(r'^sacrifice (.*)$',l)
        if m:
            o=obj(m[1])
            if not o: return None
            c={"cost":"sacrifice","selector":o[1]}
            if o[0]>1: c["count"]=o[0]
            cs.append(c); continue
        m=re.match(r'^discard (a|two|three) cards?$',l)
        if m:
            c={"cost":"discard","count":num(m[1])}; cs.append(c); continue
        m=re.match(r'^discard an? (creature|land|artifact|enchantment) card$',l)
        if m: cs.append({"cost":"discard","selector":{"of":"card","types":[TYPES[m[1]]]}}); continue
        return None
    return {"kind":"activated","costs":cs}
def trigger(t,cond):
    a=_trig0(t,cond)
    if a or cond: return a
    l=t.lower(); P={"of":"any","controller":"you"}
    T=None
    if l=='at the beginning of combat on your turn': T={"on":"beginningOfCombat","source":P}
    elif l in("at the beginning of each player's upkeep","at the beginning of each upkeep"): T={"on":"upkeep","source":{"of":"any"}}
    elif l in('at the beginning of your first main phase','at the beginning of your precombat main phase'): T={"on":"firstMainPhase","source":P}
    elif l in('at the beginning of the end step','at the beginning of each end step'): T={"on":"endStep","source":{"of":"any"}}
    elif l=="whenever zzyx probe attacks and isn't blocked": T={"on":"attacksUnblocked","source":{"self":True}}
    elif l=='whenever zzyx probe deals damage to an opponent': T={"on":"dealsDamage","source":{"self":True},"recipient":{"of":"player","controller":"opponent"}}
    elif l=='whenever zzyx probe deals damage to a player': T={"on":"dealsDamage","source":{"self":True},"recipient":{"of":"player"}}
    elif l=='whenever zzyx probe deals damage': T={"on":"dealsDamage","source":{"self":True}}
    elif l=='whenever zzyx probe deals combat damage to a creature': T={"on":"dealsDamage","source":{"self":True},"combat":True,"recipient":{"of":"permanent","types":["Creature"]}}
    else:
        m=re.match(r'^whenever (you cast|a player casts|an opponent casts) an? (.*?) ?spell$',l)
        if m:
            s={"of":"spell"}
            if 'you' in m[1]: s["controller"]="you"
            elif 'opponent' in m[1]: s["controller"]="opponent"
            w=m[2]
            if w in COL: s["colors"]=[COL[w]]
            elif w=='historic': s["historic"]=True
            elif w=='': pass
            elif w in TYPES: s["types"]=[TYPES[w]]
            elif w.startswith('non') and w[3:] in TYPES: s["notTypes"]=[TYPES[w[3:]]]
            elif w.title() in M['v06']['subtypes']: s["subtypes"]=[w.title()]
            else: return None
            T={"on":"castSpell","source":s}
        else:
            m=re.match(r'^whenever (another |an? )(.*?) (enters|dies|attacks|blocks)( under your control)?$',l)
            if m:
                s=sel('target '+m[2])
                if not s: return None
                s.pop("mode"); 
                if 'another' in m[1]: s["other"]=True
                T={"on":{"enters":"entersBattlefield","dies":"dies","attacks":"attacks","blocks":"blocks"}[m[3]],"source":s}
    return T and {"kind":"triggered","trigger":T}
@functools.lru_cache(None)
def eff_compiled(e):
    E=e[0].upper()+e[1:]
    for text,ty,k in [(E+'.','Sorcery','spell'),(f"When Zzyx Probe enters, {e}.","Creature — Human",'triggered'),(f"{{T}}: {E}.","Creature — Human",'activated')]:
        c=mini(text,ty)
        if not c: continue
        if k=='spell' and c.get('spell') and not c.get('abilities') and 'modes' not in c['spell']: return c['spell']['effects']
        if k!='spell' and len(c.get('abilities',[]))==1 and c['abilities'][0]['kind']==k and 'modes' not in c['abilities'][0]: return c['abilities'][0]['effects']
    return None
def eff(e,prev):
    """one clause -> list of effects or None"""
    e=e.strip().rstrip('.')
    if e.startswith('zzyx probe'): e='~'+e[10:]
    pr=next((x['target'] for x in prev if isinstance(x.get('target'),dict) and x['target'].get('mode')=='target'),None)
    if pr:
        e2=re.sub(r'^(untap|tap|destroy|exile) (it|that creature|that permanent)$',r'\1 PREV',e)
        if e2!=e: return [{"node":e2.split()[0],"target":pr}] if e2.split()[0]!='exile' else [{"node":"moveZone","destination":"exile","target":pr}]
        m=re.match(r'^(?:it|that creature) gains ([a-z ,]+) until end of turn$',e)
        if m:
            ks=re.split(r', and |, | and ',m[1])
            if all(k in KWS for k in ks): return [{"node":"grantKeyword","keywords" if len(ks)>1 else "keyword":[kwid(k) for k in ks] if len(ks)>1 else kwid(ks[0]),"target":pr,**EOT}]
        m=re.match(r"^(?:its|that permanent's|that creature's) controller (gains|loses) (\w+) life$",e)
        if m and num(m[2]): return [{"node":"gainLife" if m[1]=='gains' else "loseLife","amount":num(m[2]),"target":{"of":"player","ref":"targetController"}}]
    if re.match(r'^(it|that|those|they|its|if|this|until|then|activate|for each|when)\b',e) and not re.match(r'^it deals',e): return None
    x=eff_compiled(e.replace('~','Zzyx Probe'))
    if x: return copy.deepcopy(x)
    m=re.match(r'^destroy (all|each) (.*)$',e)
    if m: s=sel('all '+m[2]); return s and [{"node":"destroyAll","target":s}]
    m=re.match(r'^(destroy|tap|untap) (.*)$',e)
    if m: s=sel(m[2]); return s and [{"node":m[1],"target":s}]
    m=re.match(r'^exile (.*)$',e)
    if m: s=sel(m[1]); return s and [{"node":"moveZone","destination":"exile","target":s}]
    m=re.match(r"^return (.*) to (?:its|their) owner'?s'? hands?$",e)
    if m: s=sel(m[1]); return s and [{"node":"moveZone","destination":"hand","target":s}]
    m=re.match(r"^return target (.*) card from your graveyard to (your hand|the battlefield)$",e)
    if m:
        s=sel('target '+m[1]); 
        if not s: return None
        s['of']='card'; s['zone']='graveyard'; s['controller']='you'
        return [{"node":"moveZone","destination":"hand" if 'hand' in m[2] else "battlefield","target":s}]
    m=re.match(r'^(?:~|it|this creature) deals (\w+) damage to (.*)$',e)
    if m and num(m[1]):
        if m[2]=='any target': t={"mode":"target","of":"any"}
        elif m[2]=='you': t=YOU
        else: t=sel(m[2])
        return t and [{"node":"damage","amount":num(m[1]),"target":t}]
    m=re.match(r'^(.*?) gets? ([+-]\d+)/([+-]\d+)(?: and gains? ([a-z ,]+))? until end of turn$',e)
    if m:
        s={"self":True} if m[1] in('~','it') else sel(m[1])
        if not s: return None
        r=[{"node":"pump","power":int(m[2]),"toughness":int(m[3]),"target":s,**EOT}]
        if m[4]:
            ks=re.split(r', and |, | and ',m[4])
            if not all(k in KWS for k in ks): return None
            r.append({"node":"grantKeyword","keywords" if len(ks)>1 else "keyword":[kwid(k) for k in ks] if len(ks)>1 else kwid(ks[0]),"target":s,**EOT})
        return r
    m=re.match(r"^(.*?) (gains?|can't) ([a-z ,]+) (until end of turn|this turn)$",e)
    if m:
        s={"self":True} if m[1] in('~','it') else sel(m[1])
        if not s: return None
        if m[2]=="can't":
            k={'block':'cant_block','be blocked':'cant_be_blocked','attack':'cant_attack'}.get(m[3])
            return k and [{"node":"grantKeyword","keyword":k,"target":s,**EOT}]
        ks=re.split(r', and |, | and ',m[3])
        if not all(k in KWS for k in ks): return None
        return [{"node":"grantKeyword","keywords" if len(ks)>1 else "keyword":[kwid(k) for k in ks] if len(ks)>1 else kwid(ks[0]),"target":s,**EOT}]
    m=re.match(r'^put (\w+) \+1/\+1 counters? on (.*)$',e)
    if m and num(m[1]):
        s={"self":True} if m[2] in('~','it') else sel(m[2]); return s and [{"node":"addCounters","kind":"p1p1","count":num(m[1]),"target":s}]
    m=re.match(r'^(you|target player|target opponent|each player|each opponent) (gains?|loses?|draws?|discards?) (\w+) (life|cards?)$',e)
    if m and num(m[3]):
        t=YOU if m[1]=='you' else {"mode":m[1].split()[0],"of":"player",**({"controller":"opponent"} if 'opponent' in m[1] else {})}
        n={'gain':'gainLife','lose':'loseLife','draw':'draw','discard':'discard'}[m[2].rstrip('s')]
        return [{"node":n,("amount" if 'Life' in n else "count"):num(m[3]),"target":t}]
    m=re.match(r'^counter target (.*?) ?spell$',e)
    if m:
        s=sel('target '+(m[1] or 'permanent')); 
        if not s: return None
        s['of']='spell'; return [{"node":"counter","target":s}]
    m=re.match(r'^create (\w+) (tapped )?(\d+)/(\d+) ([a-z ,]+?) (artifact creature|enchantment creature|creature) tokens?(?: with ([a-z ,]+))?$',e)
    if m and num(m[1]):
        ws=m[5].replace(',','').split(); cs=[COL[w] for w in ws if w in COL]; st=[w.title() for w in ws if w not in COL and w not in('and','colorless')]
        ks=re.split(r', and |, | and ',m[7]) if m[7] else []
        if not all(k in KWS for k in ks): return None
        d={"node":"createToken","name":' '.join(st),"types":(['Artifact'] if 'artifact' in m[6] else ['Enchantment'] if 'ench' in m[6] else [])+['Creature'],"subtypes":st,"power":int(m[3]),"toughness":int(m[4]),"target":YOU}
        if cs: d['colors']=cs
        if ks: d['keywords']=[kwid(k) for k in ks]
        if num(m[1])!=1: d['count']=num(m[1])
        if m[2]: d['tapped']=True
        return [d]
    m=re.match(r'^create (\w+) (tapped )?(food|clue|blood|map|powerstone|gold|lander) tokens?$',e)
    if m: return [{"node":"createToken","predefined":m[3].title(),"count":num(m[1]),"target":YOU}]
    return None
def effs(text):
    out=[]
    for sent in re.split(r'(?<=\.)\s+',text.strip()):
        for cl_ in re.split(r', then |; ',sent.rstrip('.')):
            opt=cl_.startswith('you may ')
            c=cl_[8:] if opt else cl_
            x=eff(c,out)
            if x is None:
                # "A and B"
                for m in re.finditer(r' and ',c):
                    a,b=c[:m.start()],c[m.end():]
                    if a.startswith('you ') and not b.startswith('you '): b2='you '+b
                    else: b2=b
                    xa=eff(a,out)
                    if xa is None: continue
                    xb=eff(b2,out+xa) or (eff(b,out+xa) if b2!=b else None)
                    if xb is not None: x=xa+xb; break
            if x is None: return None,cl_
            if opt: 
                for i in x: i['optional']=True
            out+=x
    return out,None
WORD={'targetCreature':lambda s:s.get('types')==['Creature']}
def spell_word(es):
    t=[x['target'] for x in es if isinstance(x.get('target'),dict) and x['target'].get('mode')=='target']
    if not t: return 'none'
    s=t[0]
    if s['of']=='any': return 'targetAny'
    if s['of']=='player': return 'targetOpponent' if s.get('controller') else 'targetPlayer'
    if s['of']=='spell': return 'targetSpell'
    if s['of']=='card': return 'targetCardInGraveyard'
    if s.get('types')==['Creature']: return {'you':'targetCreatureYouControl','opponent':'targetCreatureYouDontControl'}.get(s.get('controller'),'targetCreature')
    if s.get('types')==['Artifact']: return 'targetArtifact'
    if s.get('types')==['Enchantment']: return 'targetEnchantment'
    if s.get('anyTypes') and set(s['anyTypes'])=={'Artifact','Enchantment'}: return 'targetArtifactOrEnchantment'
    return 'targetPermanent'
def verdict(card):
    v=json.dumps(card)
    gaps=[k for k in('VKW','VNOTCOLORS') if k in v]
    if gaps: return 'ENGINE|Vocabulary|'+('spell' if 'spell' in card else card['abilities'][0]['kind'])+'|'+'filtered target words'
    doc={"schemaVersion":M["dsl"],"cards":[card]}
    try: ok,vs=schema_first_verdicts(oracle(),doc,S)
    except Exception as ex: return 'ERR '+type(ex).__name__
    x=vs[0]
    if ok and x.supported: return 'NOW|'+json.dumps(card)
    
    if 'spell' not in card and card['abilities'][-1]['kind']=='static': return 'ENGINE|'+x.cause+'|static|'+card['abilities'][-1]['static']+':'+','.join(sorted(card['abilities'][-1]['affected']))
    k,es,ab=('spell',card['spell']['effects'],None) if 'spell' in card else (card['abilities'][0]['kind'],card['abilities'][0]['effects'],card['abilities'][0])
    def tc(e):
        t=e.get('target') or e.get('to')
        if not isinstance(t,dict): return '-'
        if t.get('self'): return 'self'
        if t.get('ref'): return 'ref'
        w=t.get('mode','')+('' if t.get('of')=='permanent' else ' '+str(t.get('of')))
        plain=t.get('of')!='permanent' or set(t)<={'mode','of','types','controller'}
        return w+('' if plain else ' filtered')
    return 'ENGINE|'+x.cause+'|'+k+'|'+'+'.join(e['node']+':'+tc(e) for e in es)
W={"duration":"whileSourceRemains"}
HOST={"of":"permanent","relation":"host"}
MAN=r'((?:\{[^}]+\})+)'
def ab1(base,*abs_,aura=False):
    b={**base,"types":["Creature"],"power":2,"toughness":2} if not aura else {**base,"types":["Enchantment"],"subtypes":["Aura"]}
    if aura: abs_=({"kind":"keyword","keyword":"enchant","selector":{"of":"permanent","types":["Creature"]}},*abs_)
    return verdict({**b,"abilities":list(abs_)})
def kwstat(txt,aff):
    ks=re.split(r', and |, | and ',txt)
    if all(k in KWS for k in ks): return [{"kind":"static","static":"grantKeyword","keyword":kwid(k),"affected":aff,**W} for k in ks]
def static(low,base,aura):
    low=low.strip().rstrip('.')
    d={"kind":"activated","zone":"hand"}
    m=re.match(r'^([a-z ]*?)cycling '+MAN+'$',low,re.I)
    if m:
        cs=[{"cost":"mana","amount":m[2].upper()},{"cost":"discard","selector":{"self":True}}]; w=m[1].strip()
        if not w: e=[{"node":"draw","count":1,"target":YOU}]
        elif w=='basic land': e=[{"node":"search","filter":{"of":"card","supertypes":["Basic"],"types":["Land"]},"destination":"hand","reveal":True,"shuffle":"after"}]
        elif w.title() in M['v06']['subtypes']: e=[{"node":"search","filter":{"of":"card","subtypes":[w.title()]},"destination":"hand","reveal":True,"shuffle":"after"}]
        else: return None
        return ab1(base,{**d,"costs":cs,"effects":e}).replace('NOW','NOW:cycling')
    if low=='prowess': return ab1(base,{"kind":"triggered","trigger":{"on":"castSpell","source":{"of":"spell","controller":"you","notTypes":["Creature"]}},"effects":[{"node":"pump","power":1,"toughness":1,"target":{"self":True},**EOT}]}).replace('NOW','NOW:prowess')
    if low=='exalted': return ab1(base,{"kind":"triggered","trigger":{"on":"attacks","alone":True,"source":{"of":"permanent","controller":"you","types":["Creature"]}},"effects":[{"node":"pump","power":1,"toughness":1,"target":{"of":"permanent","ref":"triggerObject"},**EOT}]}).replace('NOW','NOW:exalted')
    m=re.match(r'^enchant (creature|artifact|land|permanent|enchantment|creature you control|artifact or creature)$',low)
    if m: return 'NOW:aura'
    m=re.match(r'^enchanted (creature|permanent|land|artifact) (?:gets ([+-]\d+)/([+-]\d+))?(?: ?(?:and )?has ([a-z ,]+))?$',low)
    if m and (m[2] or m[4]):
        a=[]
        if m[2]: a.append({"kind":"static","static":"modifyPT","power":int(m[2]),"toughness":int(m[3]),"affected":HOST,**W})
        if m[4]:
            k=kwstat(m[4],HOST)
            if not k: return None
            a+=k
        return ab1(base,*a,aura=True).replace('NOW','NOW:aura')
    m=re.match(r"^enchanted creature can't (attack or block|block|attack|be blocked)$",low)
    if m:
        a=[{"kind":"static","static":"grantKeyword","keyword":k,"affected":HOST,**W} for k in {'attack or block':['cant_attack','cant_block'],'block':['cant_block'],'attack':['cant_attack'],'be blocked':['cant_be_blocked']}[m[1]]]
        return ab1(base,*a,aura=True).replace('NOW','NOW:aura')
    m=re.match(r'^(.*?) (?:gets? ([+-]\d+)/([+-]\d+))?(?: ?(?:and )?ha(?:ve|s) ([a-z ,]+))?$',low)
    if m and (m[2] or m[4]) and not low.startswith(('as long','if','~','equipped')):
        s=sel(m[1])
        if s and s['mode']=='each':
            a=[]
            if m[2]: a.append({"kind":"static","static":"modifyPT","power":int(m[2]),"toughness":int(m[3]),"affected":s,**W})
            if m[4]:
                k=kwstat(m[4],s)
                if not k: return None
                a+=k
            return ab1(base,*a).replace('NOW','NOW:lord').replace('ENGINE|','ENGINE|static ')
    return None
def one(c):
    n=normalize_card(c)
    if len(n['faces'])!=1:
        lay=n.get('layout')
        if lay not in('split','modal_dfc','flip') or not c.get('card_faces'): return None
        out=['ENGINE|layout|layout|'+lay]
        for f in c['card_faces']:
            d={"name":f['name'],"type_line":f['type_line'],"mana_cost":f.get('mana_cost',''),"oracle_text":f['oracle_text'],"layout":"normal","oracle_id":"x","colors":[],"color_identity":[]}
            if 'power' in f: d['power']=f['power'];d['toughness']=f['toughness']
            try: ok,_=compile_card(d,M['dsl'],M)
            except Exception: ok=None
            if ok is None: out+=one(d) or ['NEW face|']
        return out
    f=n['faces'][0]; ty=c['type_line']; isspell='Instant' in ty or 'Sorcery' in ty
    base={"id":"p","oracleId":"p","name":"P","manaCost":"{2}","colorIdentity":[],"text":"x"}
    res=[]
    txt=f['oracle_text']
    lines=[l for l in txt.split('\n') if l.strip()]
    nm=c['name']; pend=[]
    skip=set()
    for i,ln in enumerate(lines):
        if i in skip: continue
        if not isspell and re.search(r'choose (one|two|one or both|up to one|one or more)( —|\. |\.)',ln.lower()) and i+1<len(lines) and lines[i+1].startswith('•'):
            j=i+1; bl=[]
            while j<len(lines) and lines[j].startswith('•'): bl.append(lines[j]); skip.add(j); j+=1
            d=dict(c); d['oracle_text']='\n'.join([ln]+bl)
            try: ok,_=compile_card(d,M['dsl'],M)
            except Exception: ok=None
            if ok is not None: continue
            hd=ln
            for a in (nm,nm.split(',')[0]): hd=hd.replace(a,'~')
            hd=re.sub(r'\bthis (creature|artifact|enchantment|land|vehicle|equipment)\b','~',hd).lower()
            m=re.match(r'^(when|whenever|at the beginning)([^,]*), (if [^,]*, )?choose (one|two|one or both|up to one|one or more) —$',hd)
            if not m: res.append('NEW modal header|'+hd[:80]); continue
            a=trigger((m[1]+m[2]).replace('~','Zzyx Probe').capitalize().replace('zzyx probe','Zzyx Probe'),(m[3] or '').rstrip(', ').replace('~','Zzyx Probe'))
            if a is None: res.append('NEW trigger|'+m[1]+m[2]+'|'+(m[3] or '')); 
            rs=[]
            for b in bl:
                t=re.sub(r'^•\s*(?:[A-Z][A-Za-z\' ’\-!]+ — )?','',b); t=t[0].lower()+t[1:]
                t=re.sub(r'(?<=\. )([A-Z])',lambda q:q[1].lower(),t)
                for q in (nm,nm.split(',')[0]): t=t.replace(q,'~')
                t=re.sub(r'\bthis (creature|artifact|enchantment|land|vehicle|equipment)\b','~',t)
                e,bad=effs(t)
                if e is None: rs.append('NEW effect|'+bad)
                else:
                    v=verdict({"id":"p","oracleId":"p","name":"P","manaCost":"{2}","colorIdentity":[],"text":"x","types":["Creature"],"power":2,"toughness":2,"abilities":[{**(a or {"kind":"triggered","trigger":{"on":"entersBattlefield","source":{"self":True}}}),"effects":e}]})
                    if not v.startswith('NOW'): rs.append(v)
            res+=rs+['ENGINE|modal|modal trigger|modal']; continue
        d=dict(c); d['oracle_text']=ln
        try: ok,_=compile_card(d,M['dsl'],M)
        except Exception: ok=None
        if ok is not None: 
            if isspell and ok.get('spell'): pend.append(('ok',ln))
            continue
        l=ln
        for a in (nm,nm.split(',')[0]): l=l.replace(a,'~')
        l=re.sub(r'\bthis (creature|artifact|enchantment|land|aura|equipment|vehicle|token|spell)\b','~',l)
        l=re.sub(r"^[A-Z][A-Za-z' ’\-]+ — ",'',l)
        low=l[0].lower()+l[1:]
        m=re.match(r'^((?:when|whenever|at the beginning)[^,]*(?:, (?:where|other than|and/or|or)[^,]*)*?), (.*)$',low)
        if m:
            t,rest,cond=m[1],m[2],''
            mm=re.match(r'^(if [^,]*), (.*)$',rest)
            if mm: cond,rest=mm[1],mm[2]
            a=trigger(t.replace('~','Zzyx Probe')[0].upper()+t.replace('~','Zzyx Probe')[1:],cond.replace('~','Zzyx Probe'))
            if a is None: res.append('NEW trigger|'+t+('|'+cond if cond else '')); continue
            e,bad=effs(rest.lower() if '{' not in rest else rest)
            if e is None: res.append('NEW effect|'+bad); continue
            ab={**a,"effects":e}; res.append(verdict({**base,"types":["Creature"],"power":2,"toughness":2,"abilities":[ab]})); continue
        m=re.match(r'^([^"]{1,110}?): (.*)$',l)
        if m and re.search(r'\{|sacrifice|discard|pay|exile|tap|remove|return',m[1].lower()):
            rest=m[2]; ex=''
            mm=re.search(r' (Activate [^.]*\.)( Activate[^.]*\.)?$',rest)
            tail=''
            if mm: tail=mm[0].strip(); rest=rest[:mm.start()]
            a=cost(m[1].replace('~','Zzyx Probe'))
            if a is None: res.append('NEW cost|'+m[1]); continue
            if tail and tail.lower()!='activate only as a sorcery.' and 'only once each turn' not in tail: res.append('NEW rider|'+tail); continue
            if tail.lower()=='activate only as a sorcery.': a={**a,'timing':'sorcery'}
            e,bad=effs(rest[0].lower()+rest[1:])
            if e is None: res.append('NEW effect|'+bad); continue
            res.append(verdict({**base,"types":["Creature"],"power":2,"toughness":2,"abilities":[{**a,"effects":e}]})); continue
        if isspell:
            pend.append(('no',l)); continue
        r=static(low,base,'Aura' in ty)
        res.append(r if r else 'NEW static|'+low)
    if isspell and any('•' in x for _,x in pend):
        P=[x for _,x in pend]; hd=[x for x in P if '•' not in x]; bl=[x for x in P if x.startswith('•')]
        if len(hd)==1 and re.match(r'^Choose (one|two|one or both) —$',hd[0]) and len(bl)+1==len(P):
            ml=[];ok=True
            for i,b in enumerate(bl):
                t=re.sub(r'^•\s*(?:[A-Z][A-Za-z\' ’\-!]+ — )?','',b); t=t[0].lower()+t[1:]
                t=re.sub(r'(?<=\. )([A-Z])',lambda m:m[1].lower(),t)
                for a in (nm,nm.split(',')[0]): t=t.replace(a,'~')
                e,bad=effs(t)
                if e is None: ok=False; res.append('NEW modal effect|'+bad); break
                vv=verdict({**base,"types":["Sorcery"],"spell":{"targets":spell_word(e),"effects":e}})
                if not vv.startswith('NOW'): ok=False; res.append(vv); break
                ml.append({"name":"m%d"%i,"targets":spell_word(e),"effects":e})
            if ok:
                q=hd[0]; res.append(verdict({**base,"types":["Sorcery"],"spell":{"modes":{"least":2 if 'two' in q else 1,"most":1 if q=='Choose one —' else 2,"list":ml}}}).replace('NOW','NOW:modal'))
        else: res.append('NEW modal|'+hd[0][:60] if hd else 'NEW modal')
        return res
    if isspell and any(k=='no' for k,_ in pend):
        t=' '.join(x for _,x in pend); t=t[0].lower()+t[1:]; t=re.sub(r'(?<=\. )([A-Z])',lambda m:m[1].lower(),t)
        for a in (nm,nm.split(',')[0]): t=t.replace(a,'~')
        e,bad=effs(t)
        if e is None: res.append('NEW effect|'+bad)
        else: res.append(verdict({**base,"types":["Sorcery"],"spell":{"targets":spell_word(e),"effects":e}}))
    return res or ['WHOLE CARD ONLY']
def work(c):
    try: return cl.nfc(c['name']),one(c)
    except Exception as ex: return cl.nfc(c['name']),['CRASH '+repr(ex)[:80]]
def cat(x):
    if x.startswith('NOW'): return None
    p=x.split('|')
    if p[0]=='ENGINE':
        if p[2]=='layout': return 'E layout '+p[3]
        if p[2]=='modal trigger': return 'E modal triggered abilities'
        if p[2].startswith('static'): return 'E statics on filtered groups'
        d=p[3]; n=len(d.split('+'))
        if d=='createToken: player' or 'attach:ref' in d: return 'E tokens (two types, tapped, attach)'
        if 'filtered' in d: return 'E targets with a description'
        if n>1: return 'E several effects in one ability'
        return 'E known effect in a new place'
    t=p[1] if len(p)>1 else ''
    if 'loyalty' in x: return 'planeswalker'
    KW=[('regenerate','regenerat'),('morph',r'\bmorph|megamorph|disguise|face[- ]down'),('crew',r'^crew|crews? '),('echo',r'^echo'),('cumulative upkeep','cumulative upkeep'),('surveil','surveil'),('mill',r'\bmills?\b'),('infect/toxic/wither/-1-1 counters',r'infect|toxic|wither|poison|-1/-1 counter'),('unearth','unearth'),('madness','madness'),('suspend','suspend'),('kicker','kick'),('evoke','evoke'),('dash/blitz/warp',r'^dash|^blitz|^warp'),('food/clue/blood','food token|clue token|investigate|blood token|map token|powerstone'),('explore',r'explores?'),('amass/populate/bolster','amass|populate|bolster'),('flashback','flashback|jump-start|harmonize'),('cascade/discover/storm','cascade|discover|storm'),('foretell/plot','foretell|plot'),('fear/shadow/horsemanship/intimidate/flanking',r'^(fear|shadow|horsemanship|intimidate|flanking|skulk)$'),('devoid','devoid'),('buyback/rebound/retrace','buyback|rebound|retrace|splice'),('undying/persist','undying|persist'),('saddle/mount','saddle'),('proliferate','proliferate'),('stun counters','stun counter'),('the ring','the ring'),('monarch/initiative','initiative|dungeon'),('explore','explore'),('discard','discard')]
    for n,rx in KW:
        if re.search(rx,t): return 'K '+n
    if p[0]=='NEW cost': return 'C other costs'
    if p[0]=='NEW trigger': return 'T other trigger conditions'
    if p[0]=='NEW rider': return 'R activation limits'
    if p[0].startswith('NEW modal'): return 'M modal forms'
    if p[0]=='NEW static': return 'S other statics'
    return 'X other effects'
if __name__=='__main__':
    from multiprocessing import Pool
    rows=csv.DictReader(open(ROOT+'/output/v06/card-status.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)
    st={r['name'] for r in rows if r['status']=='residue'}
    u=[c for c in cl.universe_of(cl.read_oracle(cl.ORACLE_FILE)) if cl.nfc(c['name']) in st]
    with Pool() as p: R=[x for x in p.imap(work,u,chunksize=50) if x[1]]
    if len(sys.argv)>3: json.dump(R,open(sys.argv[3],'w'))
    sets=[{cat(x) for x in r}-{None} for n,r in R if not all(x=='NOW:aura' for x in r)]
    one=collections.Counter(next(iter(s)) for s in sets if len(s)==1)
    E={'E targets with a description','E known effect in a new place','E statics on filtered groups','E several effects in one ability','E tokens (two types, tapped, attach)','E modal triggered abilities'}
    base=sum(bool(s) and s<=E for s in sets)
    print(f'NOW (engine as it is): {sum(not s for s in sets)}'); print(f'all E groups together: {base}')
    print('finished alone | with the E groups done | group')
    for k,v in one.most_common(): print(f'{v:6} {sum(bool(s) and s<=E|{k} for s in sets)-base:6}  {k}')
