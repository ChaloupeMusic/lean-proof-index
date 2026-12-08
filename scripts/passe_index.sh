#!/bin/bash
# Passe incrémentale de l'index (ne publie rien) : ne relit que ce qui a changé depuis la dernière passe.
#   - preuves de Left to Solve : liste par l'API d'arbre de GitHub (9 s) ; seuls les fichiers nouveaux sont lus
#   - Palomar : s'arrête à la première page sans fiche nouvelle
#   - formal-conjectures, Left to Solve (reductions/, data/), Lean Pool : git pull sur des clones partiels
#   - base Erdős, plby : un fichier chacun
# Puis reconstruit frontière, index, README et base SQLite. Pour publier : git -C index-public commit / push.
set -uo pipefail
cd "$(dirname "$0")"
R=lefttosolve2/open-math-agents
S=$(gh api repos/$R/git/trees/main --jq '.tree[]|select(.path=="proofs")|.sha') &&
  gh api repos/$R/git/trees/$S --jq '.tree[].path' | sed 's/\.lean$//' > sources/proofs_main.txt.nouveau &&
  [ "$(wc -l < sources/proofs_main.txt.nouveau)" -gt 40000 ] && mv sources/proofs_main.txt.nouveau sources/proofs_main.txt
echo "preuves Left to Solve : $(wc -l < sources/proofs_main.txt)"
for d in fc-main lts-main lean-pool; do git -C sources/$d fetch -q --depth 1 origin 2>&1 | tail -1; git -C sources/$d checkout -q --detach FETCH_HEAD 2>&1 | tail -1; echo "$d : $(git -C sources/$d log -1 --format='%h %cd')"; done
git -C sources/lts-main rev-parse HEAD > sources/lts_sha.txt
curl -sfL -o sources/problems.yaml.nouveau https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml && mv sources/problems.yaml.nouveau sources/problems.yaml
curl -sfL -o sources/plby.nouveau https://raw.githubusercontent.com/plby/lean-proofs/main/data/sources.yaml && mv sources/plby.nouveau sources/plby_sources.yaml
python3 -I palomar.py | tail -1
python3 -I sens.py | tail -2
python3 -I frontiere.py | head -2
python3 -I -c "
import json
json.dump([o['id'] for o in json.load(open('frontiere.json')) if o['ouverts']==0], open('sources/zero_lemme.json','w'))"
python3 -I index.py > /dev/null && python3 -I sources_registre.py && python3 -I externes_registre.py && python3 -I readme.py && python3 -I base.py | head -4
git -C index-public status --short | head -5
