"""Écrit index-public/README.md à partir de index-public/stats.json."""
import json
from pathlib import Path

O = Path(__file__).resolve().parent / "index-public"
s = json.loads((O / "stats.json").read_text())
src = list(s["per_source"])
hosts = "\n".join(f"| `{h}` | {n} |" for h, n in list(s.get("formal_proof_link_hosts", {}).items())[:15])
t1 = "\n".join(f"| {a} | {v['proved']} | {v['only_here']} |" for a, v in s["per_source"].items())
t2 = ("| proved on ↓ / missing from → | " + " | ".join(src) + " |\n|" + "---|" * (len(src) + 1) + "\n"
      + "\n".join(f"| **{a}** | " + " | ".join(str(s["gaps"][a].get(b, "–")) for b in src) + " |" for a in src))
k = s["left_to_solve_kinds"]
compte = ", ".join(f"{c} source{'s' if int(c) != 1 else ''}: {v}" for c, v in s["by_count"].items())
(O / "README.md").write_text(f"""# Lean proof index

Where does each [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) statement already have a
machine-checked Lean proof?

Several platforms now collect Lean proofs of the same research statements. This index puts them side by side, one row
per declaration, so that nobody spends time re-proving something that is already proved elsewhere. No platform is
treated as the destination: gaps are counted in every direction.

Snapshot of **{s['date']}**, built from public data only.

## What is in it

`index.csv` has one row per formal-conjectures declaration ({s['declarations']} rows) and, for each source, a link to
the proof when one exists. {s['with_a_proof_somewhere']} declarations have a proof in at least one source.

| Source | Declarations with a proof | Found nowhere else |
|---|---|---|
{t1}

Number of sources per declaration: {compte}.

### Gaps, in every direction

Each cell counts declarations that have a proof in the row source and none in the column source.

{t2}

## Columns

| Column | Meaning |
|---|---|
| `declaration` | Full Lean name in formal-conjectures. This is the join key. |
| `fc_category`, `fc_file` | Category attribute and file, read at formal-conjectures commit `9097e2f9` (the commit pinned by Left to Solve and isitsolved). Empty for declarations that only exist on a later `main`. |
| `n_sources` | Number of sources below that have a proof. |
| `left_to_solve`, `left_to_solve_url` | Kind of result on [Left to Solve](https://github.com/lefttosolve2/open-math-agents) (`proof`, `disproof`, `answer-supplied`, `via-reductions`) and a permalink at commit `{s['lts_commit'][:10]}`. |
| `isitsolved_url` | Accepted submission on [isitsolved](https://isitsolved.com/lean). |
| `palomar_url` | Entry of the [Palomar registry](https://palomar-registry.org) that lists a theorem with this name. |
| `prove2me_url` | Theorem with this exact name on [Prove2Me](https://prove2.me/formalpedia), status Proved or Disproved. |
| `lean_pool_url` | Project file of [Lean Pool](https://github.com/LeanPool/lean-pool) that lists this declaration. |
| `fc_formal_proof_kind`, `fc_formal_proof_url` | The `@[formal_proof using <kind> at "<url>"]` attribute on formal-conjectures `main`. |
| `lts_settled_elsewhere_source` | Source recorded by Left to Solve itself in `data/settled_elsewhere/*.json` when it lists the statement as already settled elsewhere ({s['lts_settled_elsewhere']} declarations; {s['lts_settled_elsewhere_without_any_proof_link']} of them have no proof link in the other columns). Not counted in `n_sources`. |
| `erdos_number`, `erdos_db_status`, `erdos_db_formal_url` | For declarations of an Erdős problem file: problem number, and the status and formal-proof link recorded in the [Erdős problems database](https://github.com/teorth/erdosproblems) ({s['erdos_problems_with_formal_url']} problems have a link there). Not counted in `n_sources`. |
| `plby_url` | Entry of [plby/lean-proofs](https://github.com/plby/lean-proofs) for the same Erdős problem number ({s['erdos_problems_in_plby']} problems). Matched by problem number only. Not counted in `n_sources`. |

## Read this before relying on a row

- **The key is the declaration name, not the statement.** For Left to Solve and isitsolved the name is exact: both
  check proofs against the pinned formal-conjectures statement. For Palomar, Prove2Me and Lean Pool, a project can
  reuse a formal-conjectures name with its own copy of the statement and of the definitions; that copy was not
  compared here. Check the statement before reusing a proof.
- **`answer-supplied` is not a solution of the problem.** {k.get('answer-supplied', 0)} Left to Solve files prove a statement of the form
  `answer(sorry)` for an answer chosen by the submitter. {k.get('disproof', 0)} files are disproofs of the statement as formalized.
- **`via-reductions`** ({k.get('via-reductions', 0)} declarations): there is no single proof file, but a merged reduction of the statement
  into lemmas whose proofs are all merged. The link points to the reduction.
- **A proof of a statement tagged `research open` does not mean the underlying problem is solved.** It can also mean
  that the formal statement is weaker than, or different from, the intended problem.
- **A `formal_proof` link is a declaration made in formal-conjectures.** It was not re-verified here.
- **Coverage is uneven.** Only declarations that carry a formal-conjectures name are visible. Prove2Me holds over a
  million proved theorems and appears here for {s['per_source']['Prove2Me']['proved']} of them; it was queried by exact name on 2026-12-05.
  isitsolved is read from the `proved_here` list of its public API, which returned 100 entries.
- Nothing here was compiled again. The index reports what each source publishes.

## Where the `formal_proof` links point

The `formal_proof` attributes of formal-conjectures link to proofs kept in many repositories. The 15 most linked:

| Repository | Declarations |
|---|---|
{hosts}

## Sources

| Source | How it was read | Date |
|---|---|---|
| formal-conjectures | declarations at commit `9097e2f9`; `formal_proof` attributes on `main` | {s['date']} |
| Left to Solve | file list of `proofs/` through the GitHub API, file headers, `reductions/`, `data/settled_elsewhere/` | {s['date']} |
| isitsolved | `https://isitsolved.com/api/lean` | {s['date']} |
| Palomar | `https://data.palomar-registry.org/api/v1/results`, all 2,223 entries | {s['date']} |
| Prove2Me | theorem search by exact name | 2026-12-05 |
| Lean Pool | `LeanPool/projects/*.yaml` on `main` | {s['date']} |
| Erdős problems database | `data/problems.yaml` | {s['date']} |
| plby/lean-proofs | `data/sources.yaml` | {s['date']} |

## Other sources and external proofs

Two hand-maintained files sit next to `index.csv`. They are read, not computed, and they are not part of the counts above.

- `sources.csv` lists {sum(1 for _ in open(O / "sources.csv")) - 1} platforms, repositories, benchmarks and statement databases found in two surveys (2026-12-07 and 2026-12-08), with what each holds as read on its own pages, the Lean version, whether it takes submissions, and its relation to this index. Several are not indexed yet.
- `external_proofs.csv` lists Lean proofs found outside the indexed sources and how their statement compares with the formal-conjectures one (identical, equivalent, different, or not a proof of it). Nothing in it was compiled again here. Check the statement and the licence before reusing a file.

## Planned

- More sources (openai/math, PrimeNumberTheoremAnd and others).
- Statement comparison instead of name comparison.
- Keys beyond formal-conjectures names (Erdős, OEIS, arXiv and MathOverflow identifiers), so that libraries with their
  own naming become visible.

## Scripts

`scripts/` holds the scripts that built this snapshot, as they were run (comments are in French). They expect the
source files in a local `sources/` folder and are published for reference, not as a packaged tool.

Corrections are welcome: open an issue.

## License

The index is released under the Apache License 2.0. Each linked proof remains under the license of its own source.
""")
print("README écrit")
