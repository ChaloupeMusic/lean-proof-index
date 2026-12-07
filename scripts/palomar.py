"""Récolte du registre Palomar (API JSON publique, 25 fiches par page, 1 appel/s, en reprise par curseur).
Sortie : sources/palomar_tout.jsonl (une fiche résumée par ligne)."""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

H = Path(__file__).resolve().parent
S = H / "sources/palomar_tout.jsonl"
vus = {json.loads(l)["id"] for l in S.open()} if S.exists() else set()
out = S.open("a")
curseur, n, t0 = None, 0, time.time()
while True:
    url = "https://data.palomar-registry.org/api/v1/results" + (f"?cursor={urllib.parse.quote(curseur)}" if curseur else "")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "passerelle-preuves/1.0"}), timeout=60) as r:
        d = json.load(r)
    nouveaux = [e for e in d["entries"] if e["id"] not in vus]
    for e in nouveaux:
        out.write(json.dumps(e, ensure_ascii=False) + "\n")
        vus.add(e["id"])
    out.flush()
    n += 1
    print(f"page {n} : {len(d['entries'])} fiches, {len(nouveaux)} nouvelles, total {len(vus)}/{d['totals']['results']}, "
          f"{time.time() - t0:.0f} s", flush=True)
    curseur = d.get("next")
    if not curseur or not d["entries"] or (not nouveaux and "--tout" not in sys.argv):
        print("fin ; clés de la réponse :", [k for k in d if k != "entries"], flush=True)
        break
    time.sleep(1)
