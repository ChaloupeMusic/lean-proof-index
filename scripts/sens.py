"""Nature de chaque preuve « de problème entier » de Left to Solve sur main : preuve, réfutation, ou « valeur »
(énoncé à `answer(sorry)` prouvé avec une réponse choisie par le soumetteur : ne dit pas que le problème est résolu).
Lit la copie locale, complète par raw.githubusercontent pour les fichiers plus récents. Sortie : sources/sens_lts.json."""
import concurrent.futures as cf
import json
import re
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
LOCAL = H.parent / "lts/proofs"
S = H / "sources/sens_lts.json"
noms = [l.strip() for l in (H / "sources/proofs_main.txt").open() if l.strip() and not re.search(r"\.R\d+", l)]
cat = {p["id"] for p in json.loads((H.parent / "lts/data/catalog.json").read_text())["problems"]}
atlas = set(json.loads((H.parent / "inventaire.json").read_text())["atlas"])
noms = [n for n in noms if n in cat or n in atlas]      # le reste (arxiv-…, oeis-…, mo-…) n'a pas de nom commun aux plateformes
vus = json.loads(S.read_text()) if S.exists() else {}


def classer(t):
    auteur = re.search(r"Credit:\s*@?([\w-]+)", t)
    port = re.search(r"(?i)\bport(?:ed)?\b[^\n]{0,80}?(github\.com/[\w.-]+/[\w.-]+|palomar[\w.-]*|prove2\.?me)", t)
    sens = ("refutation" if re.search(r"^theorem OMA\.disproof", t, re.M)
            else "valeur" if re.search(r"OMA\.answer", t) else "preuve" if re.search(r"^theorem OMA\.solution", t, re.M) else "?")
    return {"sens": sens, "auteur": auteur.group(1) if auteur else None, "porte_de": port.group(1) if port else None,
            "lignes": t.count("\n")}


def un(n):
    f = LOCAL / f"{n}.lean"
    if f.exists():
        return n, classer(f.read_text(errors="replace"))
    url = "https://raw.githubusercontent.com/GuillaumeBAUD-coder/open-math-agents/main/proofs/" + urllib.parse.quote(n) + ".lean"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return n, classer(r.read().decode(errors="replace"))
    except Exception as e:                       # noqa: BLE001
        return n, {"sens": "illisible", "erreur": str(e)[:80]}


todo = [n for n in noms if n not in vus or vus[n]["sens"] == "illisible"]
print(len(noms), "preuves de problèmes entiers sur main ;", len(todo), "à lire, dont",
      sum(not (LOCAL / f"{n}.lean").exists() for n in todo), "par le réseau", flush=True)
with cf.ThreadPoolExecutor(8) as ex:
    for i, (n, c) in enumerate(ex.map(un, todo)):
        vus[n] = c
        if i % 200 == 0:
            print(i, "/", len(todo), flush=True)
S.write_text(json.dumps(vus, ensure_ascii=False))
print(Counter(v["sens"] for v in vus.values()))
print("portages déclarés :", Counter(v.get("porte_de") for v in vus.values() if v.get("porte_de")).most_common(8))
