# Lean proof index

Where does each [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) statement already have a
machine-checked Lean proof?

Several platforms now collect Lean proofs of the same research statements. This index puts them side by side, one row
per declaration, so that nobody spends time re-proving something that is already proved elsewhere. No platform is
treated as the destination: gaps are counted in every direction.

Snapshot of **2026-12-08**, built from public data only.

## What is in it

`index.csv` has one row per formal-conjectures declaration (8185 rows) and, for each source, a link to
the proof when one exists. 3310 declarations have a proof in at least one source.

| Source | Declarations with a proof | Found nowhere else |
|---|---|---|
| Left to Solve | 2058 | 1592 |
| isitsolved | 100 | 1 |
| Palomar | 438 | 24 |
| Prove2Me | 21 | 2 |
| Lean Pool | 16 | 0 |
| formal_proof link | 1505 | 1138 |

Number of sources per declaration: 0 sources: 4875, 1 source: 2757, 2 sources: 304, 3 sources: 223, 4 sources: 26.

### Gaps, in every direction

Each cell counts declarations that have a proof in the row source and none in the column source.

| proved on ↓ / missing from → | Left to Solve | isitsolved | Palomar | Prove2Me | Lean Pool | formal_proof link |
|---|---|---|---|---|---|---|
| **Left to Solve** | – | 1980 | 1701 | 2056 | 2049 | 1776 |
| **isitsolved** | 22 | – | 64 | 98 | 99 | 57 |
| **Palomar** | 81 | 402 | – | 424 | 428 | 167 |
| **Prove2Me** | 19 | 19 | 7 | – | 21 | 4 |
| **Lean Pool** | 7 | 15 | 6 | 16 | – | 9 |
| **formal_proof link** | 1223 | 1462 | 1234 | 1488 | 1498 | – |

## Columns

| Column | Meaning |
|---|---|
| `declaration` | Full Lean name in formal-conjectures. This is the join key. |
| `fc_category`, `fc_file` | Category attribute and file, read at formal-conjectures commit `9097e2f9` (the commit pinned by Left to Solve and isitsolved). Empty for declarations that only exist on a later `main`. |
| `n_sources` | Number of sources below that have a proof. |
| `left_to_solve`, `left_to_solve_url` | Kind of result on [Left to Solve](https://github.com/lefttosolve2/open-math-agents) (`proof`, `disproof`, `answer-supplied`, `via-reductions`) and a permalink at commit `65b2af7883`. |
| `isitsolved_url` | Accepted submission on [isitsolved](https://isitsolved.com/lean). |
| `palomar_url` | Entry of the [Palomar registry](https://palomar-registry.org) that lists a theorem with this name. |
| `prove2me_url` | Theorem with this exact name on [Prove2Me](https://prove2.me/formalpedia), status Proved or Disproved. |
| `lean_pool_url` | Project file of [Lean Pool](https://github.com/LeanPool/lean-pool) that lists this declaration. |
| `fc_formal_proof_kind`, `fc_formal_proof_url` | The `@[formal_proof using <kind> at "<url>"]` attribute on formal-conjectures `main`. |
| `lts_settled_elsewhere_source` | Source recorded by Left to Solve itself in `data/settled_elsewhere/*.json` when it lists the statement as already settled elsewhere (111 declarations; 56 of them have no proof link in the other columns). Not counted in `n_sources`. |
| `erdos_number`, `erdos_db_status`, `erdos_db_formal_url` | For declarations of an Erdős problem file: problem number, and the status and formal-proof link recorded in the [Erdős problems database](https://github.com/teorth/erdosproblems) (204 problems have a link there). Not counted in `n_sources`. |
| `plby_url` | Entry of [plby/lean-proofs](https://github.com/plby/lean-proofs) for the same Erdős problem number (304 problems). Matched by problem number only. Not counted in `n_sources`. |

## Read this before relying on a row

- **The key is the declaration name, not the statement.** For Left to Solve and isitsolved the name is exact: both
  check proofs against the pinned formal-conjectures statement. For Palomar, Prove2Me and Lean Pool, a project can
  reuse a formal-conjectures name with its own copy of the statement and of the definitions; that copy was not
  compared here. Check the statement before reusing a proof.
- **`answer-supplied` is not a solution of the problem.** 55 Left to Solve files prove a statement of the form
  `answer(sorry)` for an answer chosen by the submitter. 90 files are disproofs of the statement as formalized.
- **`via-reductions`** (70 declarations): there is no single proof file, but a merged reduction of the statement
  into lemmas whose proofs are all merged. The link points to the reduction.
- **A proof of a statement tagged `research open` does not mean the underlying problem is solved.** It can also mean
  that the formal statement is weaker than, or different from, the intended problem.
- **A `formal_proof` link is a declaration made in formal-conjectures.** It was not re-verified here.
- **Coverage is uneven.** Only declarations that carry a formal-conjectures name are visible. Prove2Me holds over a
  million proved theorems and appears here for 21 of them; it was queried by exact name on 2026-12-05.
  isitsolved is read from the `proved_here` list of its public API, which returned 100 entries.
- Nothing here was compiled again. The index reports what each source publishes.

## Where the `formal_proof` links point

The `formal_proof` attributes of formal-conjectures link to proofs kept in many repositories. The 15 most linked:

| Repository | Declarations |
|---|---|
| `github.com/plby/lean-proofs` | 431 |
| `github.com/mo271/formal-conjectures` | 85 |
| `github.com/linrock/math-proofs` | 47 |
| `github.com/openai/math` | 39 |
| `github.com/anatoliiohorodnyk/lean-fc-proofs` | 35 |
| `github.com/VictorLiwentao/lean-oeis-proofs` | 22 |
| `github.com/Jayyhk/erdos-lean` | 19 |
| `github.com/google-deepmind/formal-conjectures` | 18 |
| `github.com/Woett/Lean-files` | 16 |
| `github.com/epoch-research/LeanOpenProblems-results` | 15 |
| `github.com/williamjblair/lean-proofs` | 14 |
| `github.com/KitaKen1/monochromatic-quantum-graphs-lean` | 12 |
| `palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000054` | 11 |
| `palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000055` | 10 |
| `github.com/Marti2203/formal-conjectures` | 10 |

## Sources

| Source | How it was read | Date |
|---|---|---|
| formal-conjectures | declarations at commit `9097e2f9`; `formal_proof` attributes on `main` | 2026-12-08 |
| Left to Solve | file list of `proofs/` through the GitHub API, file headers, `reductions/`, `data/settled_elsewhere/` | 2026-12-08 |
| isitsolved | `https://isitsolved.com/api/lean` | 2026-12-08 |
| Palomar | `https://data.palomar-registry.org/api/v1/results`, all 2,223 entries | 2026-12-08 |
| Prove2Me | theorem search by exact name | 2026-12-05 |
| Lean Pool | `LeanPool/projects/*.yaml` on `main` | 2026-12-08 |
| Erdős problems database | `data/problems.yaml` | 2026-12-08 |
| plby/lean-proofs | `data/sources.yaml` | 2026-12-08 |

## Other sources and external proofs

Two hand-maintained files sit next to `index.csv`. They are read, not computed, and they are not part of the counts above.

- `sources.csv` lists 50 platforms, repositories, benchmarks and statement databases found in two surveys (2026-12-07 and 2026-12-08), with what each holds as read on its own pages, the Lean version, whether it takes submissions, and its relation to this index. Several are not indexed yet.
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
