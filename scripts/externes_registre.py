"""Écrit index-public/external_proofs.csv : preuves Lean repérées hors des sources indexées, avec la relation entre leur énoncé et celui de
formal-conjectures (commit 9097e2f9). Lecture des 08/12/2026 ; aucune de ces preuves n'a été recompilée ici."""
import csv
from pathlib import Path
OUT = Path(__file__).resolve().parent / "index-public" / "external_proofs.csv"
COLS = ["declaration", "source", "proof_location", "statement_vs_formal_conjectures", "lean_version", "licence", "note", "checked"]
FP = "https://github.com/google-deepmind/formal-papers-{y}/tree/main/arxiv/{a}"
R = [
("Erdos1.erdos_1", "tadamcz/erdos1 (Justin Sun Prize JSP-043)", "https://github.com/tadamcz/erdos1/blob/0e39515/Erdos1/Resolutions/Erdos1_219usd_38h.lean", "same text; supporting definition copied in the repository (not compared by rfl)", "4.28.0", "Apache-2.0", "formal-conjectures already links this file; a new proof is only a re-check on isitsolved", ""),
("Erdos74.erdos_74", "tadamcz/erdos74 (JSP-091)", "https://github.com/tadamcz/erdos74/tree/e127ee5", "same text modulo namespace of a copied definition", "4.28.0", "Apache-2.0", "", ""),
("Erdos126.erdos_126", "tadamcz/erdos126 (JSP-133)", "https://github.com/tadamcz/erdos126/tree/2516785", "same text (3 lines); one definition to compare", "4.28.0", "Apache-2.0", "", ""),
("Erdos548.erdos_548", "tadamcz/erdos548 (JSP-439)", "https://github.com/tadamcz/erdos548/tree/82ffb75", "same binders; forms differ, probably equal up to rfl", "4.28.0", "Apache-2.0", "formal-conjectures links another proof (Jayyhk)", ""),
("Erdos571.erdos_571", "tadamcz/erdos571 (JSP-461)", "https://github.com/tadamcz/erdos571/tree/62d1aa9", "same text (6 lines)", "4.28.0", "Apache-2.0", "10390 lines", ""),
("Erdos457.erdos_457", "Woett/Lean-files (JSP-371)", "https://github.com/Woett/Lean-files/blob/17d88dc/ErdosProblem457.lean", "same text (the file says it is copied from formal-conjectures)", "4.24.0", "none stated (404 on LICENSE)", "do not reuse without the author's agreement", ""),
("Erdos1196.erdos_1196", "math-inc/Erdos1196 (JSP-1001)", "https://github.com/math-inc/Erdos1196/tree/02fba13", "same text (whitespace aside)", "4.30.0-rc1", "Apache-2.0", "multi-module repository", ""),
("Erdos125.erdos_125", "google-deepmind/formal-conjectures@300bf77", "https://github.com/google-deepmind/formal-conjectures/blob/300bf77/FormalConjectures/ErdosProblems/125.lean", "different form: `answer(False) <-> P` against `not P`", "4.22.0", "Apache-2.0", "trivial gap", ""),
("Erdos306.erdos_306", "formal-papers 2609.32140", FP.format(y=2026, a="2609.32140"), "equivalent, not identical: finite set of semiprimes against an ordered sequence; bridge lemma needed", "4.36.0", "paper licence per formalization.yaml", "5342 lines, Mathlib only", ""),
("Erdos728.erdos_728", "formal-papers 2601.07421", FP.format(y=2026, a="2601.07421"), "different: fixed epsilon < 1/2 against `eventually small epsilon`", "4.36.0", "paper licence per formalization.yaml", "write-up of Aristotle's Lean proof", ""),
("Erdos648.erdos_648", "formal-papers 2503.22691", FP.format(y=2025, a="2503.22691"), "same Theta form, different definition of g; not compared term by term", "4.36.0", "paper licence per formalization.yaml", "", ""),
("Erdos196.erdos_196", "formal-papers 2609.12780", FP.format(y=2026, a="2609.12780"), "probably equivalent; bridge between IsFourAPFreeNat and HasMonotoneAP", "4.36.0", "paper licence per formalization.yaml", "2869 lines, Mathlib only", ""),
("Erdos193.erdos_193", "formal-papers 2609.01766", FP.format(y=2026, a="2609.01766"), "different; short bridge (image of the steps)", "4.36.0", "paper licence per formalization.yaml", "1582 lines, Mathlib only", ""),
("Erdos426.erdos_426", "formal-papers 2410.16233", FP.format(y=2024, a="2410.16233"), "different quantifiers and definitions", "4.36.0", "paper licence per formalization.yaml", "", ""),
("KomlosConjecture.komlos_conjecture", "formal-papers 2609.20979", FP.format(y=2026, a="2609.20979"), "probably equivalent; uses PaperLib discrepancy definitions", "4.36.0", "paper licence per formalization.yaml", "depends on PaperLib", ""),
("Erdos707.erdos_707", "formal-papers 2510.19804", FP.format(y=2025, a="2510.19804"), "different definition of perfect difference set", "4.36.0", "paper licence per formalization.yaml", "", ""),
("Erdos647.erdos_647", "formal-papers 2608.17880", FP.format(y=2026, a="2608.17880"), "does not prove the statement: bounded certificates up to 10^9", "4.36.0", "paper licence per formalization.yaml", "", ""),
("Erdos414.erdos_414", "formal-papers 2609.22298", FP.format(y=2026, a="2609.22298"), "does not prove the statement: the conjecture is only defined", "4.36.0", "paper licence per formalization.yaml", "", ""),
("Erdos190.erdos_190", "formal-papers 2604.20588", FP.format(y=2026, a="2604.20588"), "relies on 6 megatheorems (axiomatised results)", "4.36.0", "paper licence per formalization.yaml", "formal-conjectures already links a Palomar entry", ""),
("Kourovka 19.25", "pitmonticone/Kourovka", "https://github.com/pitmonticone/Kourovka", "almost identical to the formal-conjectures statement", "", "Apache-2.0", "already proved on Left to Solve", ""),
("Kourovka 21.149", "pitmonticone/Kourovka", "https://github.com/pitmonticone/Kourovka", "different Lean statement; formal-conjectures links it anyway", "", "Apache-2.0", "", ""),
("Erdos61 (all paths P_k)", "google-deepmind/superhuman FutureMath/Erdos-Hajnal", "https://github.com/google-deepmind/superhuman", "formal-conjectures only has the P5 and C5 cases; the general statement is not in ErdosProblems/61.lean as such", "4.27.0", "not read", "60290 lines with a comparator.json; port to 4.33.1 needed", ""),
("Erdos4.erdos_4", "openai/LongGapsBetweenPrimes", "https://github.com/openai/LongGapsBetweenPrimes", "the repository is said to imply the statement; not compared", "", "not read", "formal-conjectures marks erdos_4 as solved without a formal proof link", ""),
("Kakeya.kakeya_3d", "project-numina/kakeya-3d", "https://github.com/project-numina/kakeya-3d", "weaker: adds IsCompact S; an equivalence lemma is needed", "4.32.0-rc1", "Apache-2.0 (the dependency M32026/3d-sticky-kakeya declares none)", "413538 lines, no sorry", ""),
("RamanujanTau.ramanujan_petersson", "AxiomMath/RamanujanPetersson", "https://github.com/AxiomMath/RamanujanPetersson", "not compared: the definition of tau in formal-conjectures is to be checked", "4.36.0", "not read", "proves Deligne's theorem including the case of Delta", ""),
("Erdos1207.erdos_1207", "tadamcz/erdos1207", "https://github.com/tadamcz/erdos1207", "same text; the auxiliary definitions P and IsIsoscelesFree are not compared", "4.27.0", "not read", "", ""),
("Sendov.sendov_conjecture", "teorth/sendov", "https://github.com/teorth/sendov", "different form: an equivalence has to be proved", "4.34.0-rc1", "Apache-2.0", "formal-conjectures marks it solved with a sorry", ""),
("Erdos1051.erdos_1051", "ByteDance-Seed/Seed-Prover SeedProver-1.5/erdos_1051.lean", "https://github.com/ByteDance-Seed/Seed-Prover", "different: real liminf against EReal, N against Z; a special case", "", "Apache-2.0", "2990 lines, no sorry", ""),
("borwein_sine_series", "AxiomMath/gdm-formal-conjectures (linked from formal-conjectures)", "https://github.com/AxiomMath/gdm-formal-conjectures", "the linked theorem is conditional (borwein_sine_series (hpi : PiIrrBound)); the formal-conjectures statement is unconditional", "", "not read", "the formal_proof link looks wrong", ""),
]
with OUT.open("w", newline="") as f:
    w = csv.writer(f); w.writerow(COLS)
    for r in R: w.writerow(list(r[:-1]) + ["2026-12-08"])
print(len(R), "lignes")
