#!/usr/bin/env python3
"""Play every kind of target and group that a set of new cards uses, on the compiler's pinned engine (2026-12-31).

    python3 tools/play_shapes.py <mtg-compiler checkout> <base checkout>     # the cards supported in the first and not in the second

Why: the engine's checker never activates a creature's or a land's own ability and accepts the card all the same, so a shape
can pass it and be dead in a game (compiler PR 40: 21 cards, "target creature with power 2 or less" in an activated ability).
One made-up free card per (place, effect, target description) carries that effect of the first new card that has it. It is
aimed at creatures that fit the description (must work) and at creatures that don't (must be refused); a group effect is
checked on every creature of a small board. The expected results come from `fits` below, never from the engine. It proves
the target and group descriptions, not the trigger, the cost or the amounts: read the cards for those.
Writes only to a scratch copy of the checkout's card player. Exit 1 when a shape is broken or too wide.
"""
import collections, copy, csv, json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT, BASE = (Path(x).resolve() for x in sys.argv[1:3])
def status(root):
    with open(root / "output/v06/card-status.tsv", encoding="utf8", newline="") as f:
        return {r["name"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if r["pass"] == "1"}
new = sorted(status(ROOT) - status(BASE))
sys.path[:0] = [str(ROOT / "tools"), str(ROOT)]
import corpus_line as cl  # noqa: E402
ctx = cl.load_context()
pool = {cl.nfc(c["name"]): c for c in cl.universe_of(cl.read_oracle(cl.ORACLE_FILE))}
CARDS = {n: cl.judge_card(n, pool[n], ctx["oracle"], ctx["schema"], cl.ORACLE_STAMP, False, ctx["manifest"])["card"] for n in new}
WORDS = {w: json.loads(x) for group in ctx["manifest"]["v06"]["selector"]["shorthands"].values() if isinstance(group, dict)
         for w, x in group.items() if isinstance(x, str) and x.startswith("{")}

def body(ctl, p, t, sub, types=("Creature",), sup=(), kw=(), mv=0, col=()):
    return dict(ctl=ctl, p=p, t=t, sub=[sub], types=list(types), sup=list(sup), kw=list(kw), mv=mv, col=list(col))
BOARD = {"bear": body("you", 2, 2, "Bear"), "ogre": body("you", 5, 5, "Ogre"), "gull": body("you", 2, 2, "Bird", kw=["flying"]),
         "null_chief": body("you", 2, 2, "Golem", ("Artifact", "Creature"), ("Legendary",)), "shape_mv3": body("you", 1, 1, "Dwarf", mv=3),
         "ox": body("opponent", 3, 3, "Beast")}
MORE = {"shape_gem": body("you", 0, 0, "Equipment", ("Artifact",)), "shape_rite": body("you", 0, 0, "Saga", ("Enchantment",)),
        "shape_field": body("you", 0, 0, "Gate", ("Land",))}          # for effects that move any permanent
def fits(s, o):
    have = {"types": o["types"], "subtypes": o["sub"], "supertypes": o["sup"], "keywords": o["kw"], "colors": o.get("col", [])}
    if s.get("controller", o["ctl"]) != o["ctl"] or "anyOf" in s and not any(fits(x, o) for x in s["anyOf"]): return False
    for k, v in have.items():
        cap = k[0].upper() + k[1:]
        if not set(s.get(k, [])) <= set(v) or set(s.get("not" + cap, [])) & set(v) or "any" + cap in s and not set(s["any" + cap]) & set(v): return False
    for x in s.get("stats", []):
        v = {"power": o["p"], "toughness": o["t"], "manaValue": o["mv"]}[x["stat"]]
        if not (v <= x["value"] if x["op"] == "<=" else v >= x["value"]): return False
    return True

helpers, scripts, shapes, skipped = {}, {}, collections.defaultdict(list), collections.Counter()
def helper(id_, **dsl): helpers[id_] = {"dsl": {"id": id_, "oracleId": "helper-" + id_, "name": id_, "manaCost": "{0}", **dsl}}
helper("shape_mv3", types=["Creature"], subtypes=["Dwarf"], manaCost="{3}", power=1, toughness=1)
helper("shape_gem", types=["Artifact"]); helper("shape_rite", types=["Enchantment"]); helper("shape_field", types=["Land"], subtypes=["Gate"])
KNOWN = {"of", "mode", "controller", "other", "types", "notTypes", "anyTypes", "subtypes", "notSubtypes", "anySubtypes", "supertypes", "anyKeywords", "notKeywords", "stats", "anyOf", "colors", "notColors"}
def result(e, key, o, hit):
    """What the board shows for one creature after the effect, or None when it shows nothing."""
    node = e["node"]
    if node == "moveZone":                                   # to its owner's hand, or to exile
        return ["check", {"seat": 0 if o["ctl"] == "you" else 1, {"hand": "inHand"}.get(e["destination"], e["destination"]): [key, 1 if hit else 0], "battlefield": [key, 0 if hit else 1]}]
    if node in ("destroy", "destroyAll") or node == "damage" and hit and e["amount"] >= o["t"]:
        return ["check", {"seat": 0 if o["ctl"] == "you" else 1, "graveyard": [key, 1 if hit else 0]}]
    word = e.get("keyword") or (e.get("keywords") or [""])[0]
    show = {"pump": {"power": o["p"] + (e.get("power", 0) if hit else 0)}, "addCounters": {"counters": e.get("count", 1) if hit else 0},
            "damage": {"damage": e.get("amount") if hit else 0}, "tap": {"tapped": hit},
            "grantKeyword": {"keyword" if hit else "noKeyword": word} if word not in o["kw"] + ["protection"] else None}.get(node)
    return show and ["check", {"perm": key, **show}]

def probe(name, place, e, t):
    e_ = e
    n = len(shapes); hid = f"shape_{n}"; e = copy.deepcopy(e)
    for k in ("optional", "ifYouDid"): e.pop(k, None)
    for k in ("amount", "count"):
        if k in e: e[k] = 1
    if e["node"] == "pump": e["power"], e["toughness"] = 1, 1
    move = e["node"] == "moveZone"; board = {**BOARD, **(MORE if move else {})}; seen_of = None if move else 2
    for s in t.get("subtypes", []) + t.get("anySubtypes", []):
        key = "shape_" + re.sub(r"\W", "", s).lower(); board[key] = body("you", 1, 1, s)
        helper(key, types=["Creature"], subtypes=[s], power=1, toughness=1)
    for s in t.get("colors", []) + t.get("notColors", []):
        key = "shape_color_" + s.lower(); board[key] = body("you", 1, 1, "Scout", col=[s])
        helper(key, types=["Creature"], subtypes=["Scout"], colors=[s], power=1, toughness=1)
    if place == "activated": helper(hid, types=["Artifact"], abilities=[{"kind": place, "costs": [{"cost": "tap"}], "effects": [e]}])
    elif place == "triggered": helper(hid, types=["Creature"], power=1, toughness=7, abilities=[{"kind": place, "trigger": {"on": "entersBattlefield", "source": {"self": True}}, "effects": [e]}])
    else: helper(hid, types=["Instant"], spell={"targets": "none" if t["mode"] == "each" else next(s["targets"] for s in (CARDS[name].get("spell"), (CARDS[name].get("adventure") or {}).get("spell")) if s and e_ in s["effects"]), "effects": [e]})
    def script(label, aim, seen):
        mine = [k for k in dict.fromkeys(seen + ["bear"]) if board[k]["ctl"] == "you"]; w3 = "shape_mv3" in mine; steps = [["play", 0, "font_r"]] if w3 else []
        for k in mine: steps += ([["ability", 0, "font_r", 0]] if k == "shape_mv3" else []) + ([["play", 0, k]] if "Land" in board[k]["types"] else [["cast", 0, k], ["resolve"]])
        steps += ([["cast", 0, hid], ["resolve"]] if place == "activated" else []) + [["to", 1, "Main1"], ["cast", 1, "ox"], ["resolve"], ["to", 0, "Main1"]]
        aims = [{"card": aim}] if aim else []
        if place == "triggered": steps += ([["answer", {"targets": aims}]] if aim else []) + [["cast", 0, hid], ["resolve"]]
        else: steps += [(["ability", 0, hid, 0] if place == "activated" else ["cast", 0, hid]) + ([aims] if aim else []), ["resolve"]]
        for k in seen: steps += [x for x in [result(e, k, board[k], k == aim if aim else fits(t, board[k]))] if x]
        return {"name": label, "seats": [{"hand": (["font_r"] if w3 else []) + mine + [hid]}, {"hand": ["ox"]}], "steps": steps}
    what = f"{name}: {place} {e['node']} {json.dumps(t)}"
    if t["mode"] == "each":
        seen = [k for k in board if k != "shape_mv3"]       # a hand holds seven: with many subtypes, two games
        scripts[what] = [script("WORKS", None, seen)] if len(seen) < 9 else [script("WORKS", None, seen[:5]), script("WORKS", None, seen[5:])]; return
    good, bad = [k for k in board if fits(t, board[k])], [k for k in board if not fits(t, board[k])]
    scripts[what] = [script("WORKS", k, [k]) for k in good[:seen_of]] + [script("REFUSED", k, [k]) for k in bad[:seen_of]]

for name, c in CARDS.items():
    spells = [x["spell"] for x in (c, c.get("adventure") or {}) if x.get("spell")]
    for place, effects in [(a["kind"], a.get("effects", [])) for a in c.get("abilities", [])] + [("spell", s.get("effects", [])) for s in spells]:
        for e in effects if place in ("activated", "triggered", "spell") else []:
            t = e.get("target"); t = WORDS.get(t, t) if isinstance(t, str) else t
            if not isinstance(t, dict) or t.get("of") != "permanent" or t.get("mode") not in ("target", "each"): continue
            if any(set(x) - KNOWN for x in (t, *t.get("anyOf", []))) or e["node"] not in ("pump", "grantKeyword", "damage", "addCounters", "tap", "destroy", "destroyAll", "moveZone"): skipped[f"{place} {e['node']} {sorted(t)}"] += 1; continue
            key = place, e["node"], json.dumps({k: [x["stat"] + x["op"] for x in v] if k == "stats" else 1 if "ubtypes" in k else v for k, v in t.items()}, sort_keys=True)
            shapes[key].append(name)
            if len(shapes[key]) == 1: probe(name, place, e, t)

with tempfile.TemporaryDirectory() as tmp:
    copy_ = Path(tmp) / "compiler"; shutil.copytree(ROOT, copy_, ignore=shutil.ignore_patterns(".git", "reports", "tests"))
    path = copy_ / "tools/card-play/scripts.json"; data = json.loads(path.read_text(encoding="utf8"))
    alias = dict(zip(CARDS, scripts.items()))            # the player wants a real card's name for each script
    data["helpers"] += helpers.values(); data["cards"] = {n: s for n, (_, s) in alias.items()}
    path.write_text(json.dumps(data), encoding="utf8"); names = list(alias)
    run = lambda part: subprocess.run([sys.executable, "tools/play_cards.py", *part], cwd=copy_, capture_output=True, text=True).stdout
    with ThreadPoolExecutor(4) as ex: lines = "".join(ex.map(run, [p for p in (names[i::4] for i in range(4)) if p])).splitlines()
of = {n: what for n, (what, _) in alias.items()}; wrong, ok, alone = [], 0, set()
for line in lines:
    m = re.match(r"(PASS|FAIL) (.+?): (WORKS|REFUSED)(.*)", line)
    if not m: continue
    if "is not supported by engine" in line: alone.add(of[m[2]]); ok += 1; continue      # a shape only inside a longer effect list
    good = (m[1] == "PASS") == (m[3] == "WORKS"); ok += good
    if not good: wrong.append(("BROKEN   " if m[3] == "WORKS" else "TOO WIDE ") + of[m[2]] + (m[4][:160] if m[3] == "WORKS" else ""))
total = sum(len(s) for s in scripts.values())
print(f"{len(CARDS)} new cards, {len(scripts)} shapes, {ok} of {total} checks right")
for w in sorted(set(wrong)): print(w)
by = {f"{v[0]}: {k[0]} {k[1]}": v for k, v in shapes.items()}
for w in sorted({x.split(" {")[0][9:] for x in wrong}): print("  cards:", ", ".join(next(v for k, v in by.items() if k == w)))
for w in sorted(alone): print("only inside a longer list, play its card:", w)
for s, n in skipped.most_common(): print("not played:", n, s)
sys.exit(1 if wrong or ok != total else 0)
