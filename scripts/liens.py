"""Point 1 : les liens explicites « ce problème est prouvé là », sans recherche.
- attributs `formal_proof using <kind> at "<url>"` de formal-conjectures (copie fraîche de main dans sources/fc-main) ;
- `formal_status.url` de teorth/erdosproblems (sources/problems.yaml) ;
- entrées de plby/lean-proofs (sources/plby_sources.yaml).
Croisé avec les énoncés de Left to Solve sans preuve fusionnée. Sortie : liens.json, liens.md."""
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

H = Path(__file__).resolve().parent
LTS = H.parent / "lts"


def formal_proofs(racine):
    """{nom complet : [(kind, url)]} ; l'attribut peut tenir sur plusieurs lignes et précéder le théorème."""
    out = defaultdict(list)
    for dossier, _, fichiers in os.walk(racine):
        for f in fichiers:
            if not f.endswith(".lean"):
                continue
            texte = (Path(dossier) / f).read_text(errors="replace")
            pile, attente, pos = [], [], 0
            for m in re.finditer(r"^namespace\s+(\S+)|^end\s+(\S+)\s*$|formal_proof\s+using\s+(\w+)\s+at\s+\"([^\"]+)\""
                                 r"|^\s*(?:protected\s+|private\s+)?(?:theorem|lemma)\s+(\S+)",
                                 texte, re.M):
                if m.group(1):
                    pile.append(m.group(1))
                elif m.group(2):
                    if pile and pile[-1] == m.group(2):
                        pile.pop()
                elif m.group(3):
                    attente.append((m.group(3), m.group(4)))
                elif m.group(5):
                    if attente:
                        out[".".join([*pile, m.group(5)])] += attente
                    attente = []
    return out


def erdos_yaml(p):
    out = {}
    for bloc in re.split(r"^- number:", p.read_text(), flags=re.M)[1:]:
        n = re.match(r'\s*"(\d+)"', bloc).group(1)
        fs = re.search(r"^  formal_status:\n((?:    .*\n|      .*\n)+)", bloc, re.M)
        st = re.search(r'^  status:\n    state: "([^"]*)"', bloc, re.M)
        url = re.search(r'url: "([^"]+)"', fs.group(1)) if fs else None
        etat = re.search(r'state: "([^"]*)"', fs.group(1)) if fs else None
        out[n] = {"statut": st.group(1) if st else None, "formel": etat.group(1) if etat else None,
                  "url": url.group(1) if url else None}
    return out


def plby(p):
    out = {}
    for bloc in re.split(r"^- key:", p.read_text(), flags=re.M)[1:]:
        cle = bloc.split("\n", 1)[0].strip()
        if m := re.match(r"ErdosProblems\.Erdos(\d+)(.*)", cle):
            urls = re.findall(r"^\s+- (https://github\.com/plby\S+)", bloc, re.M)
            v = re.search(r'version: "([^"]+)"', bloc)
            out.setdefault(m.group(1), []).append({"cle": cle, "url": urls[:1], "version": v.group(1) if v else None,
                                                   "enonce_fc": "Formal Conjectures authors" in bloc})
    return out


probs = json.loads((LTS / "data/catalog.json").read_text())["problems"]
prouves = {f[:-5] for f in os.listdir(LTS / "proofs")}
frontiere = {o["id"]: o for o in json.loads((H / "frontiere.json").read_text())}
fp = formal_proofs(H / "sources/fc-main/FormalConjectures")
ey = erdos_yaml(H / "sources/problems.yaml")
pl = plby(H / "sources/plby_sources.yaml")
print("formal_proof :", len(fp), "déclarations ;", Counter(k for v in fp.values() for k, _ in v))
print("erdosproblems :", len(ey), "problèmes,", sum(1 for e in ey.values() if e["url"]), "avec lien ;",
      Counter(e["formel"] for e in ey.values()).most_common(6))
print("plby :", sum(len(v) for v in pl.values()), "entrées Erdős sur", len(pl), "numéros")
out = []
for p in probs:
    if p["id"] in prouves:
        continue
    l = {"id": p["id"], "kind": p["kind"], "fc": fp.get(p["decl"], [])}
    if p.get("erdos"):
        e = ey.get(str(p["erdos"]))
        l["erdos"] = e
        l["plby"] = pl.get(str(p["erdos"]), [])
    if l["fc"] or (l.get("erdos") or {}).get("url") or l.get("plby"):
        l["frontiere"] = {k: frontiere[p["id"]][k] for k in ("ouverts", "feuilles")} if p["id"] in frontiere else None
        out.append(l)
json.dump(out, (H / "liens.json").open("w"), ensure_ascii=False, indent=1)
exact = [l for l in out if l["fc"]]
print(len(prouves), "preuves LtS ;", sum(1 for p in probs if p["id"] not in prouves), "énoncés sans preuve")
print("→ avec un lien formal_proof EXACT (même déclaration) :", len(exact), Counter(l["kind"] for l in exact),
      Counter(k for l in exact for k, _ in l["fc"]))
print("→ problème d'Erdős dont la base donne un lien de preuve :", sum(1 for l in out if (l.get("erdos") or {}).get("url")))
print("→ problème d'Erdős présent chez plby :", sum(1 for l in out if l.get("plby")))
hotes = Counter(re.sub(r"https://(github\.com/[^/]+/[^/]+|[^/]+).*", r"\1", u) for l in exact for _, u in l["fc"])
print("hôtes des liens exacts :", hotes.most_common(12))
with (H / "liens.md").open("w") as f:
    f.write("# Énoncés Left to Solve sans preuve fusionnée, avec un lien `formal_proof` exact dans formal-conjectures\n\n")
    for l in sorted(exact, key=lambda l: l["id"]):
        f.write(f"- `{l['id']}` ({l['kind']}) : " + " ; ".join(f"{k} {u}" for k, u in l["fc"]) + "\n")
