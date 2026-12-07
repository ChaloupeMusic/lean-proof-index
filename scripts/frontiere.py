"""Frontière des réductions de Left to Solve : pour chaque énoncé sans preuve, le plus petit nombre de pas (Hi)
encore ouverts qu'il suffirait de prouver, en suivant les réductions fusionnées. Sortie : frontiere.json."""
import json
import os
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

H = Path(__file__).resolve().parent
LTS = H / "sources/lts-main"
sys.setrecursionlimit(10000)
prouves = {l.strip() for l in (H / "sources/proofs_main.txt").open()}
reds = defaultdict(dict)                      # noeud -> {Rk : [H1..Hn]}
for f in os.listdir(LTS / "reductions"):
    nom = f[:-5]
    m = re.fullmatch(r"(.+)\.(R\d+)", nom)
    if not m:
        continue
    hs = sorted(set(re.findall(r"^def (H\d+)\b", (LTS / "reductions" / f).read_text(errors="replace"), re.M)),
                key=lambda h: int(h[1:]))
    reds[m.group(1)][m.group(2)] = hs


@lru_cache(None)
def manque(noeud):
    """(nombre minimal de feuilles ouvertes, total de feuilles de cet arbre, liste des feuilles ouvertes)"""
    if noeud in prouves:
        return 0, 1, ()
    best = (1, 1, (noeud,))
    for r, hs in reds.get(noeud, {}).items():
        if not hs:
            continue
        sub = [manque(f"{noeud}.{r}.{h}") for h in hs]
        cand = (sum(s[0] for s in sub), sum(s[1] for s in sub), tuple(x for s in sub for x in s[2]))
        if cand[0] < best[0] or (cand[0] == best[0] and cand[1] > best[1] and best[1] == 1 and False):
            best = cand
        elif best[2] == (noeud,) and cand[0] == 1 and cand[1] > 1:
            best = cand                        # à égalité (1 ouvert), préférer la réduction : le pas est plus précis
    return best


probs = json.loads((LTS / "data/catalog.json").read_text())["problems"]
out = []
for p in probs:
    if p["id"] in prouves:
        continue
    m, tot, feuilles = manque(p["id"])
    if reds.get(p["id"]) and m:               # à la racine : la meilleure réduction, pas l'énoncé lui-même
        c = []
        for r, hs in reds[p["id"]].items():
            sub = [manque(f"{p['id']}.{r}.{h}") for h in hs]
            if sub:
                c.append((sum(x[0] for x in sub), -sum(x[1] for x in sub), tuple(y for x in sub for y in x[2])))
        if c:
            m, tot, feuilles = min(c)
            tot = -tot
    out.append({"id": p["id"], "kind": p["kind"], "reduit": bool(reds.get(p["id"])), "ouverts": m, "feuilles": tot,
                "restent": list(feuilles)})
json.dump(out, (H / "frontiere.json").open("w"), ensure_ascii=False, indent=0)
print(len(out), "sans preuve ;", sum(o["reduit"] for o in out), "ont une réduction")
print("pas ouverts restants (énoncés réduits) :", sorted(Counter(o["ouverts"] for o in out if o["reduit"]).items()))
print("résolus par leurs réductions sans preuve directe :", len([o for o in out if o["ouverts"] == 0]))
print("part prouvée :", sorted(Counter(min(9, int(10 * (o["feuilles"] - o["ouverts"]) / o["feuilles"])) for o in out if o["reduit"] and o["ouverts"]).items()))
for o in sorted((o for o in out if o["reduit"] and o["ouverts"] == 1 and o["feuilles"] > 1), key=lambda o: (o["kind"] != "known", -o["feuilles"]))[:25]:
    print(f"  {o['feuilles']-1}/{o['feuilles']} prouvés · {o['id']} ({o['kind']})")
