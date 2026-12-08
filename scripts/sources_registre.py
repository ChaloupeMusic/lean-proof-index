"""Écrit index-public/sources.csv : registre des plateformes et dépôts de preuves formelles (recensements du 07 et du 08/12/2026).
Les faits viennent des pages ouvertes ces jours-là (rapports plateformes.md et plateformes-2/). Le registre est manuel : relire avant d'ajouter."""
import csv, datetime, json, urllib.request
from pathlib import Path
JOUR = datetime.date.today().isoformat()


def lire(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lean-proof-index/1.0"}), timeout=40) as r:
        return json.load(r)


def vivant():
    """Chiffres relus en direct (échec = on garde le texte écrit à la main). Renvoie {nom: (contenu, date)}."""
    out = {}
    try:
        t = lire("https://data.palomar-registry.org/api/v1/results")["totals"]
        out["Palomar"] = (f"{t['results']} verified results, {t['projects']} projects (API)", JOUR)
    except Exception:
        pass
    try:
        n = lire("https://google-deepmind.github.io/formal-papers/data/overview.json")["meta"]["paper_count"]
        out["google-deepmind/formal-papers"] = (f"{n} formalized arXiv papers (site overview), 3579 megatheorems (axiomatised results) as read on 2026-12-08; created 2026-12-04", JOUR)
    except Exception:
        pass
    return out

OUT = Path(__file__).resolve().parent / "index-public" / "sources.csv"
COLS = ["name", "url", "category", "content_as_read", "lean_or_system", "accepts_submissions", "relation_to_this_index", "checked"]
R = [
# name, url, category, content, system, submissions, relation
("Palomar", "https://palomar-registry.org", "registry", "2357 verified results, 1779 projects (API, 2026-12-08)", "Lean 4, pinned Mathlib per entry", "yes (form or agent protocol)", "indexed (palomar_url)"),
("Erdős problems database (teorth)", "https://github.com/teorth/erdosproblems", "statement/status database", "1221 problems, links to external Lean proofs", "links only", "pull request", "indexed (erdos_db_*)"),
("plby/lean-proofs", "https://github.com/plby/lean-proofs", "proof repository", "574 Erdős entries plus 12 others", "Lean 4.33.0", "not documented", "indexed (plby_url)"),
("openai/math and openai/ten-proofs", "https://github.com/openai/math", "proof repository", "736 manuscripts, 187 with a formalized main result", "Lean 4.34.1 / 4.32.0", "no", "not indexed yet"),
("conjectures.io", "https://conjectures.io", "platform", "277 open primes, 64 proofs accepted by Lean", "Lean 4.35.0-rc2", "yes (account, paid)", "not indexed yet"),
("AlphaProof Nexus results", "https://github.com/google-deepmind/alphaproof-nexus-results", "proof repository", "71 Lean files (9 Erdős, 38 OEIS, 11 Stacks)", "Lean 4.27.0", "no", "not indexed yet"),
("Epoch AI LeanOpenProblems", "https://github.com/epoch-research/LeanOpenProblems", "benchmark", "68 Erdős problems, 492 OEIS conjectures", "Lean 4", "no", "not indexed yet"),
("The Justin Sun Prize", "https://github.com/TheJustinSunPrize/awards", "prize / catalogue", "1072 problems; 104 entries with a pinned Lean proof (2026-12-08)", "Lean (external repos)", "pull request, forms, MathDB route", "partly (via formal_proof links and plby)"),
("LeanEval", "https://lean-lang.org/eval/", "benchmark", "357 problems, 2062 solutions", "Lean 4.37.0-rc1", "yes", "not indexed"),
("AxiomMath", "https://github.com/AxiomMath", "organisation", "79 repositories; erdos-public holds 7 Erdős solutions", "Lean 4.27 to 4.36", "no", "not indexed yet"),
("Math Inc. (Gauss)", "https://github.com/math-inc", "organisation", "8 repositories, no push since 2026-04-16", "Lean 4.21 to 4.30", "no", "not indexed yet"),
("Delegate Rooms", "https://dlgt.io/rooms", "platform", "one room per problem, proofs checked in Lean", "Lean", "yes (account)", "not indexed"),
("SorryDB", "https://github.com/SorryDB/SorryDB", "task list", "1000 tasks (snapshot 2601), sorries of public repositories", "Lean 4", "leaderboard", "not indexed"),
("100 / 1000+ theorems lists", "https://leanprover-community.github.io/100.html", "list", "100/100 and 244 in Lean; other systems tracked", "Lean, Isabelle, Rocq, HOL Light, Metamath, Mizar", "pull request (mathlib)", "not indexed"),
("Lean Reservoir", "https://reservoir.lean-lang.org/", "package registry", "all public Lean packages", "Lean 4", "automatic", "not indexed"),
("Archive of Formal Proofs", "https://www.isa-afp.org/", "library", "1064 entries", "Isabelle", "form", "not indexed"),
("Lean Pool", "https://github.com/LeanPool/lean-pool", "registry", "project descriptions with declarations", "Lean 4", "pull request", "indexed (lean_pool_url)"),
("google-deepmind/formal-papers", "https://github.com/google-deepmind/formal-papers", "paper formalizations", "25024 formalized arXiv papers, 3579 megatheorems (axiomatised results); created 2026-12-04", "Lean 4.36.0 + Mathlib + TauCeti + PaperLib", "pull request (Google CLA; no AI Co-Authored-By trailers)", "checked against formal-conjectures: see external_proofs.csv"),
("anthropics/formal-math", "https://github.com/anthropics/formal-math", "proof repository", "6 Lean projects (zeta, 3SUM/APSP, ETH, VP != VNP, lattices, invariant subspace), repository claims, no external evaluation read", "Lean 4.33.0-rc2 to 4.34.1", "no", "not indexed yet"),
("Hexagon", "https://hexagonmath.org/", "research text registry", "2848 texts, 331 declare Lean; API and MCP", "text; Lean by link", "yes (ORCID account)", "not indexed; names Palomar, prove2.me, TauCeti, mathlib as link targets"),
("facebookresearch/atlas-lean (ATLAS)", "https://github.com/facebookresearch/atlas-lean", "statement and proof repository", "6261 statement files (417 Erdős), 155 proved Erdős files", "Lean 4.36.0", "pull request", "read and link only: licence forbids training or evaluating models on it"),
("TauCeti", "https://github.com/TauCetiProject/TauCeti", "library", "AI-written library, human roadmaps", "Lean 4.37.0-rc1", "pull request", "dependency of formal-papers"),
("Optimization Constants in Mathematics", "https://github.com/teorth/optimizationproblems", "constants database", "about 98 constant families; some bounds certified in Lean through Palomar", "links only", "pull request", "5 formal-conjectures files out of ~98 families"),
("OpenFrontiers", "https://huggingface.co/datasets/FlippyDora/OpenFrontiers-Bench", "statement benchmark", "12151 open problems; 200 Lean statements (not compiled at export, 1562 with a placeholder); no Lean proofs", "Lean 4", "no", "statements overlap formal-conjectures: not indexed"),
("Kourovka Lean repository", "https://github.com/pitmonticone/Kourovka", "proof repository", "9 proved results; problem 19.25 also in formal-conjectures", "Lean 4", "pull request", "checked: see external_proofs.csv"),
("TheoremDB", "https://theoremdb.org/", "reviewed problem database", "2851 reviewed problems, a Lean verification field, public read API", "Lean", "yes (account, MCP)", "not indexed"),
("MathDB", "https://mathdb.com/", "submission desk of the Justin Sun Prize", "50 pilot problems; pages contradict each other on whether the pilot is live", "Lean", "yes", "not indexed"),
("MathArena ArXivLean", "https://matharena.ai/arxivlean/", "benchmark", "140 research statements from arXiv in three editions (only the April post was read)", "Lean", "no", "not indexed"),
("ICMConjectures (FrenzyMath)", "https://icmconjectures.com/", "conjecture list", "announced 2026-08-28", "Lean", "not read", "not indexed"),
("Open Conjecture Formalizations (S. Schlesinger)", "https://github.com/SamuelSchlesinger/open-conjecture-formalizations", "statement repository", "formalized open conjectures", "Lean 4", "pull request", "not indexed"),
("bbchallenge / Coq-BB5", "https://github.com/ccz181078/Coq-BB5", "proof repository", "BB(5) proof; BB(6) leaves 608 machines undecided", "Rocq (Coq)", "no", "reachable only through formal_proof other_system links"),
("Sequencelib / OEISLib", "https://github.com/provables/sequencelib", "statement library", "OEIS sequences in Lean, no proofs of conjectures", "Lean 4.30 / 4.34", "pull request", "domain of provables.org expired on 2026-12-08"),
("Lean Zulip: Formal conjectures", "https://leanprover-community.github.io/archive/stream/524981-Formal-conjectures/", "discussion archive", "threads on optimization constants, Green's list, MathWorld unsolved problems", "Lean", "discussion", "not indexed"),
("Open Problem Garden", "http://www.openproblemgarden.org/", "problem list", "informal problems, no field to link a formal proof", "none", "no", "not indexed"),
("Epoch FrontierMath Open Problems", "https://epoch.ai/frontiermath/open-problems", "benchmark", "open problems used as a model benchmark", "Lean (comparator)", "no", "not indexed"),
("google-deepmind/superhuman (FutureMath)", "https://github.com/google-deepmind/superhuman", "proof repository", "Erdos-Hajnal for all paths P_k (Erdős 61): 60290 lines of Lean with a comparator.json; formal-conjectures only has the P5 and C5 cases", "Lean 4.27.0", "no", "not indexed yet; needs a port to the formal-conjectures pin"),
("openai/cdc-lean and openai/LongGapsBetweenPrimes", "https://github.com/openai/LongGapsBetweenPrimes", "proof repositories", "cdc-lean: cycle double cover claimed, 0 sorry, no licence; LongGapsBetweenPrimes implies Erdős 4", "Lean 4.31.0 (cdc-lean)", "no", "not indexed yet"),
("anthropics/fermats-last-theorem", "https://github.com/anthropics/fermats-last-theorem", "proof repository", "a full proof of Fermat's last theorem in 29511 files P2M/Sol/S_*.lean, one statement file per proof file; the meaning of P2M was not verified", "Lean 4", "no", "not indexed"),
("project-numina/kakeya-3d", "https://github.com/project-numina/kakeya-3d", "proof repository", "Kakeya in dimension 3, 413538 lines, no sorry; the unconditional result depends on M32026/3d-sticky-kakeya, which declares no licence", "Lean 4.32.0-rc1", "no", "kakeya_3d is still a sorry in formal-conjectures; the Numina statement adds IsCompact"),
("ByteDance-Seed/Seed-Prover", "https://github.com/ByteDance-Seed/Seed-Prover", "proof repository", "SeedProver-1.5/erdos_1051.lean: 2990 lines without sorry for a special case of Erdős 1051", "Lean 4", "no", "statement differs from formal-conjectures (real liminf against EReal, N against Z)"),
("MoonshotAI/TCSExam", "https://github.com/MoonshotAI/TCSExam", "statement benchmark", "30 open theoretical computer science conjectures as Lean statements (the conjecture and its negation, both sorry) plus 20 research theorems; asks to keep a canary string if the statements are republished", "Lean 4", "no", "Tuza and total coloring already in formal-conjectures"),
("teorth/sendov", "https://github.com/teorth/sendov", "proof repository", "Sendov and Phelps-Rodriguez conjectures proved in Lean, Palomar format", "Lean 4.34.0-rc1", "no", "formal-conjectures has Sendov.sendov_conjecture as solved with a sorry; statement form differs"),
("tadamcz Erdős repositories", "https://github.com/tadamcz", "proof repositories", "erdos1, erdos74, erdos126, erdos548, erdos571, erdos1207, koethe, mean-value-problem; each with comparator.json and formalization.yaml; pushed 2026-12-01; announced as found by an AI", "Lean 4.27 to 4.28", "no", "five of them are the Justin Sun Prize ports listed in external_proofs.csv"),
("tadamcz/fc-review-results", "https://github.com/tadamcz/fc-review-results", "audit of formal-conjectures", "review results keyed by declaration name", "Lean", "no", "not indexed yet"),
("1337isnot1337/solved-conjectures", "https://github.com/1337isnot1337/solved-conjectures", "inventory", "integrations/prove2me/inventory.json with 252 results (101 lean_complete); about 120 MB", "Lean 4", "no", "an existing Prove2Me bridge on the author side; not read in detail"),
("eth-sri/leanlean-october", "https://github.com/eth-sri/leanlean-october", "inventory", "for 32 Palomar projects: identifier, repository, commit, licence and protected theorems", "Lean 4", "no", "not indexed yet"),
("cmu-l3/reuF2F", "https://github.com/cmu-l3/reuF2F", "statement list", "244 open conjectures from research internships, with Lean declaration names", "Lean 4", "no", "not indexed yet"),
("icyklop/ai-math-catalogue", "https://github.com/icyklop/ai-math-catalogue", "catalogue", "386 AI results, 171 marked Lean (JSON and CSV, CC BY 4.0)", "Lean", "no", "an index to join with formal-conjectures, not a proof source"),
("lean-dojo/BlowupZoo", "https://github.com/lean-dojo/BlowupZoo", "statement repository", "Navier-Stokes and Euler statements adapted from formal-conjectures, with a Bridge folder; some levels are conditional", "Lean 4", "no", "not indexed"),
("AxiomMath/RamanujanPetersson", "https://github.com/AxiomMath/RamanujanPetersson", "proof repository", "Deligne's theorem including the case of Delta; pushed 2026-12-08", "Lean 4.36.0", "no", "RamanujanTau.ramanujan_petersson in formal-conjectures has no proof link; the definition of tau is to be compared"),
]
with OUT.open("w", newline="") as f:
    w = csv.writer(f); w.writerow(COLS)
    live = vivant()
    for r in R:
        r = list(r)
        d = "2026-12-08"
        if r[0] in live:
            r[3], d = live[r[0]]
        w.writerow(r + [d])
print(len(live), "lignes relues en direct")
print(len(R), "sources écrites")
