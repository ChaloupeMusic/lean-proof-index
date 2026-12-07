"""Croise les fiches de Lean Pool (sources/lean-pool/LeanPool/projects/*.yaml, clone partiel) avec les énoncés de
Left to Solve sans preuve sur main : par nom de déclaration exact, puis par identifiant (Erdős, OEIS, arXiv, MO).
Sortie : liens_leanpool.json."""
import json
import re
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
probs = json.loads((H.parent / "lts/data/catalog.json").read_text())["problems"]
main = {l.strip() for l in (H / "sources/proofs_main.txt").open()}
ouverts = [p for p in probs if p["id"] not in main]
fiches = []
for f in sorted((H / "sources/lean-pool/LeanPool/projects").glob("*.yaml")):
    t = f.read_text()
    champ = lambda k: (re.search(rf"^{k}:\s*(.+)$", t, re.M) or [None, None])[1]
    decls = re.findall(r"^- declaration:\s*(\S+)", t, re.M) + re.findall(r"^main_declarations:\n((?:- .+\n)+)", t, re.M)
    decls = [d for x in decls for d in re.findall(r"[A-Za-z_«][\w.'«»]*", x) if "." in d or len(d) > 6]
    fiches.append({"slug": champ("slug"), "titre": champ("title"), "licence": champ("license"), "statut": champ("status"),
                   "decls": sorted(set(decls)), "erdos": sorted(set(re.findall(r"erdosproblems\.com/(\d+)", t) +
                                                                    re.findall(r"^erdos(?:_number|_problem)?:\s*['\"]?(\d+)", t, re.M))),
                   "oeis": sorted(set(re.findall(r"\bA\d{6}\b", t))), "arxiv": sorted(set(re.findall(r"arxiv\.org/abs/([\w./-]+?)(?:v\d+)?[\s'\"]", t))),
                   "mo": sorted(set(re.findall(r"mathoverflow\.net/q(?:uestions)?/(\d+)", t)))})
print(len(fiches), "fiches ;", Counter(f["statut"] for f in fiches), Counter(f["licence"] for f in fiches).most_common(4))
print("avec numéro Erdős :", sum(bool(f["erdos"]) for f in fiches), "· OEIS :", sum(bool(f["oeis"]) for f in fiches),
      "· arXiv :", sum(bool(f["arxiv"]) for f in fiches), "· MO :", sum(bool(f["mo"]) for f in fiches))
par_decl = {d: f for f in fiches for d in f["decls"]}
tous = {p["decl"]: p for p in probs}
print("déclarations Lean Pool qui sont dans le catalogue LtS :", sum(d in tous for d in par_decl),
      "; dont sans preuve sur main :", [d for d in par_decl if d in tous and tous[d]["id"] not in main])
out = []
for p in ouverts:
    cles = []
    if p.get("erdos"):
        cles += [("erdos", f) for f in fiches if str(p["erdos"]) in f["erdos"]]
    if m := re.match(r"Oeis(A\d+)", p["decl"]):
        cles += [("oeis", f) for f in fiches if m.group(1) in f["oeis"]]
    if m := re.match(r"Arxiv\.«?([\w.]+?)»?\.", p["decl"]):
        cles += [("arxiv", f) for f in fiches if m.group(1) in f["arxiv"]]
    if m := re.match(r"[Mm]athoverflow(\d+)", p["decl"]):
        cles += [("mo", f) for f in fiches if m.group(1) in f["mo"]]
    for k, f in cles:
        out.append({"lts": p["id"], "kind": p["kind"], "cle": k, "slug": f["slug"], "titre": f["titre"], "decls": f["decls"][:6]})
json.dump(out, (H / "liens_leanpool.json").open("w"), ensure_ascii=False, indent=1)
print(len(out), "croisements par identifiant sur", len({o["lts"] for o in out}), "énoncés sans preuve :")
for o in out:
    print(f"  {o['cle']} · {o['lts']} ({o['kind']}) ← {o['slug']} : {o['titre'][:90]}")
