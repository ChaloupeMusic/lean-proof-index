"""Construit l'index public (dossier index-public/) : une ligne par déclaration de formal-conjectures, et pour chaque
plateforme l'état et le lien de la preuve. Aucune plateforme n'est privilégiée. Aucun chemin local dans les sorties."""
import csv
import datetime
import json
import re
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
OUT = H / "index-public"
OUT.mkdir(exist_ok=True)
JOUR = datetime.date.today().isoformat()
LTS_REPO, LTS_SHA = "lefttosolve2/open-math-agents", (H / "sources/lts_sha.txt").read_text().strip()
inv = json.loads((H.parent / "inventaire.json").read_text())
atlas = {d: v for d, v in inv["atlas"].items()}
ns = {"__file__": str(H / "liens.py")}
exec(compile((H / "liens.py").read_text().split("probs = json.loads")[0], "liens", "exec"), ns)
fp = ns["formal_proofs"](H / "sources/fc-main/FormalConjectures")
sens = json.loads((H / "sources/sens_lts.json").read_text())
ids = {p["id"]: p["decl"] for p in json.loads((H.parent / "lts/data/catalog.json").read_text())["problems"]}

lts = {}
for n, v in sens.items():
    if v["sens"] in ("preuve", "refutation", "valeur"):
        lts[ids.get(n, n)] = ({"preuve": "proof", "refutation": "disproof", "valeur": "answer-supplied"}[v["sens"]],
                              f"https://github.com/{LTS_REPO}/blob/{LTS_SHA}/proofs/{urllib.parse.quote(n)}.lean")
# Prouvés par composition de réductions (tous les lemmes du découpage sont fusionnés) : Left to Solve les compte résolus.
zero = json.loads((H / "sources/zero_lemme.json").read_text())
front = {o["id"]: o for o in json.loads((H / "frontiere.json").read_text())}
import os
reds = sorted(os.listdir(H / "sources/lts-main/reductions"))
for n in zero:
    d = ids.get(n, n)
    if d not in lts:
        r = next((x for x in reds if x.startswith(n + ".R") and re.fullmatch(re.escape(n) + r"\.R\d+\.lean", x)), None)
        if r:
            lts[d] = ("via-reductions", f"https://github.com/{LTS_REPO}/blob/{LTS_SHA}/reductions/{urllib.parse.quote(r)}")
# Énoncés que Left to Solve range lui-même parmi les « réglés ailleurs » (data/settled_elsewhere/*.json).
ailleurs = {}
for f in ("registries.json", "libraries.json", "community_reports.json", "not_open.json"):
    e = json.loads((H / "sources/lts-main/data/settled_elsewhere" / f).read_text())
    for k, v in (e.get("entries") or {}).items():
        ailleurs.setdefault(ids.get(k, k), v.get("source", ""))
with urllib.request.urlopen(urllib.request.Request("https://isitsolved.com/api/lean",
                            headers={"User-Agent": "lean-proof-index/1.0"}), timeout=60) as r:
    iis = {x["conjecture"].split("#", 1)[1]: x.get("submission") for x in json.load(r).get("proved_here", [])}
p2m = {k: f"https://prove2.me/theorems/{v['id']}" for k, v in inv["p2m"].items() if v.get("statut") in ("Proved", "Disproved")}
pal = {}
for l in (H / "sources/palomar_tout.jsonl").open():
    e = json.loads(l)
    for n in (e.get("formalization") or {}).get("theorem_names") or []:
        pal.setdefault(n, f"https://palomar-registry.org/entry.html?id={e['id']}")
lp = {}
for f in (H / "sources/lean-pool/LeanPool/projects").glob("*.yaml"):
    for d in re.findall(r"^- declaration:\s*(\S+)", f.read_text(), re.M):
        lp.setdefault(d, f"https://github.com/LeanPool/lean-pool/blob/main/LeanPool/projects/{f.name}")

ey = ns["erdos_yaml"](H / "sources/problems.yaml")
pl = ns["plby"](H / "sources/plby_sources.yaml")
univers = sorted(set(atlas) | set(fp))
cols = ["declaration", "fc_category", "fc_file", "n_sources", "left_to_solve", "left_to_solve_url", "isitsolved_url",
        "palomar_url", "prove2me_url", "lean_pool_url", "fc_formal_proof_kind", "fc_formal_proof_url", "lts_settled_elsewhere_source",
        "erdos_number", "erdos_db_status", "erdos_db_formal_url", "plby_url"]
rows = []
for d in univers:
    a = atlas.get(d) or {}
    fichier = ("FormalConjectures/" + a["id"].split("#")[0] + ".lean") if a.get("id") else ""
    k, u = (fp[d][0] if d in fp else ("", ""))
    r = {"declaration": d, "fc_category": a.get("categorie", ""), "fc_file": fichier,
         "left_to_solve": lts.get(d, ("", ""))[0], "left_to_solve_url": lts.get(d, ("", ""))[1],
         "isitsolved_url": iis.get(d, ""), "palomar_url": pal.get(d, ""), "prove2me_url": p2m.get(d, ""),
         "lean_pool_url": lp.get(d, ""), "fc_formal_proof_kind": k, "fc_formal_proof_url": u,
         "lts_settled_elsewhere_source": ailleurs.get(d, "")}
    me = re.match(r"Erdos(\d+)\.", d)
    e = ey.get(me.group(1)) if me else None
    r.update({"erdos_number": me.group(1) if me else "", "erdos_db_status": (e or {}).get("statut") or "",
              "erdos_db_formal_url": (e or {}).get("url") or "",
              "plby_url": (((pl.get(me.group(1)) or [{}])[0].get("url") or [""])[0] if me else "")})
    r["n_sources"] = sum(bool(r[c]) for c in ("left_to_solve_url", "isitsolved_url", "palomar_url", "prove2me_url",
                                              "lean_pool_url", "fc_formal_proof_url"))
    rows.append(r)
with (OUT / "index.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
src = {"Left to Solve": "left_to_solve_url", "isitsolved": "isitsolved_url", "Palomar": "palomar_url",
       "Prove2Me": "prove2me_url", "Lean Pool": "lean_pool_url", "formal_proof link": "fc_formal_proof_url"}
stats = {"date": JOUR, "declarations": len(rows), "with_a_proof_somewhere": sum(r["n_sources"] > 0 for r in rows),
         "per_source": {s: {"proved": sum(bool(r[c]) for r in rows),
                            "only_here": sum(bool(r[c]) and r["n_sources"] == 1 for r in rows)} for s, c in src.items()},
         "gaps": {a: {b: sum(bool(r[ca]) and not r[cb] for r in rows) for b, cb in src.items() if b != a} for a, ca in src.items()},
         "left_to_solve_kinds": dict(Counter(r["left_to_solve"] for r in rows if r["left_to_solve"])),
         "by_count": dict(sorted(Counter(r["n_sources"] for r in rows).items())),
         "lts_settled_elsewhere": sum(bool(r["lts_settled_elsewhere_source"]) for r in rows),
         "lts_settled_elsewhere_without_any_proof_link": sum(bool(r["lts_settled_elsewhere_source"]) and r["n_sources"] == 0 for r in rows),
         "erdos_rows": sum(bool(r["erdos_number"]) for r in rows),
         "erdos_problems_with_formal_url": len({r["erdos_number"] for r in rows if r["erdos_db_formal_url"]}),
         "erdos_problems_in_plby": len({r["erdos_number"] for r in rows if r["plby_url"]}),
         "erdos_problems_proof_known_here_no_url_in_db": len({r["erdos_number"] for r in rows if r["erdos_number"]
             and not r["erdos_db_formal_url"] and r["declaration"] == f"Erdos{r['erdos_number']}.erdos_{r['erdos_number']}" and r["n_sources"]}),
         "formal_proof_link_hosts": dict(Counter("/".join(r["fc_formal_proof_url"].split("/")[2:5]) for r in rows if r["fc_formal_proof_url"]).most_common(25)),
         "lts_commit": LTS_SHA}
(OUT / "stats.json").write_text(json.dumps(stats, indent=1))
print(json.dumps(stats, indent=1))
