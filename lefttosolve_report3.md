# Rapport du 09/12/2026 au soir — boucle swarm-memory (Prove2Me + formal-conjectures)

Publié en attendant les merges : les théorèmes ACCEPTED ci-dessous sont
déjà `Proved` sur la plateforme Prove2Me, et les 8 PR sont publiques sur
GitHub. Il ne manque que la signature du CLA Google (check `cla/google`
en échec sur les 8 PR) et la revue des mainteneurs pour les merges.

Fork créé : https://github.com/ChaloupeMusic/formal-conjectures

## Prove2Me — ACCEPTED de ce soir (boucle coordinateur)

| Théorème | Voie | Soumission |
|---|---|---|
| `MindUpload.ClosedWalkWidth.exactReturnProbeWidth` | V1 aux-unique | `10895328…` |
| `MindUpload.BoundaryRuns.exactBoundaryRunCompatibility` | V1 aux-unique | `d1e9250b…` |
| `MindUpload.MatchRepair.exactSingleSwapRepair` | V2 Def-import (`exactSingleSwapRepairV2`) | `656b4067…` |
| `MindUpload.FilterCommute.exactProjectionOrderDiagnostics` | V1 aux-unique étendu | `927cc20f…` |
| `MindUpload.RecallRebound.exactReboundCount` | V2 Def-import (`exactReboundCountV2`, Def `MindUpload_RecallRebound_History`) | `8eed67cf…` |
| `Noba2021.Bridges.smoothedLedgerPassesToOriginal` | V1 normal (Mathlib direct) | `1507c560…` |
| `Noba2021.Bridges.independentExponentialClockNoTie` | V1 normal (Mathlib direct) | `dcc00015…` |

Le pattern V2 Def-import est porté à 6/6 sur les V1 à structure ou
définitions récursives en ligne (Engram, prefix_gated, OneLostAudit,
TandemTotals, MatchRepair, RecallRebound). Les V1 correspondantes
restent `Open` sur la plateforme, bloquées par le checker, leurs
contenus mathématiques étant `Proved` en V2.

En cours à l'écriture : `Noba2021.Bridges.finiteNegativeJumpTimeLaplaceLaw`
(worker en itération, statut `Open` relu à 23:36).

## GitHub — PR ouvertes sur google-deepmind/formal-conjectures (base `main`)

| PR | Contenu | État vérifié |
|---|---|---|
| [#9961](https://github.com/google-deepmind/formal-conjectures/pull/9961) | Vendoring de la preuve de Sendov par Tao (76 fichiers, conversion `module`) + pont `fc_of_tao`, 3 `sorry` remplacés | Ouverte, tête `5b34902d` |
| [#9962](https://github.com/google-deepmind/formal-conjectures/pull/9962) | Erdős 548 prouvé (port tadamcz, 0 sorry) | Ouverte, tête `a7a604c7` |
| [#9963](https://github.com/google-deepmind/formal-conjectures/pull/9963) | Erdős 1 prouvé (3 sorry préexistants de variantes signalés) | Ouverte, tête `b0ae51fc` |
| [#9964](https://github.com/google-deepmind/formal-conjectures/pull/9964) | Erdős 74 prouvé (1 sorry préexistant de variante signalé) | Ouverte, tête `11da5339` |
| [#9965](https://github.com/google-deepmind/formal-conjectures/pull/9965) | Erdős 126 prouvé (2 sorry préexistants de variantes signalés) | Ouverte, tête `ad8de241` |
| [#9966](https://github.com/google-deepmind/formal-conjectures/pull/9966) | Erdős 1196 prouvé (0 sorry, source Math Inc) | Ouverte, tête `02363e2e` |
| [#9967](https://github.com/google-deepmind/formal-conjectures/pull/9967) | Erdős 571 prouvé (0 sorry) | Ouverte, tête `24abdd32` |
| [#9968](https://github.com/google-deepmind/formal-conjectures/pull/9968) | Erdős 1207 prouvé (0 sorry, correctifs `module` documentés) | Ouverte, tête `e735c3a5` |

Chaque intégration compile en EXIT 0 sous Lean 4.33.1 (8987 jobs) avec
des axiomes propres (`propext`, `Classical.choice`, `Quot.sound`),
recoupée par grep/commits côté coordinateur. Réserves écrites dans
chaque corps de PR : warnings `--wfail` (attributs AMS/catégorie des
lemmes auxiliaires, `conditional_formal_proof`), `sorry` préexistants
de variantes pour 1/74/126, en-têtes copyright des 76 fichiers Sendov
vendorés.

Checks visibles à 23:40 : `cla/google` en échec sur les 8 PR
(signature de l'utilisateur requise), `check-changes` et `zizmor-*`
en passent.

## Reste

- Signature du CLA Google par l'utilisateur (débloque les 8 PR).
- Revue et arbitrages mainteneurs (attributs, copyright Sendov,
  `sorry` de variantes 1/74/126).
- Boucle swarm-memory : prochain tour coordinateur le 10/12 à 00:21:58,
  matching à 00:53:00 ; candidats suivants : nouveau MindUpload
  éventuel, fin du worker LaplaceLaw, puis les 2 Noba2021 durs restants.
