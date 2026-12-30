# Batch 4: gypsum, plaster, stucco and gypsum board

Date: 2026-12-29. Files: `BuildingMaterials.kif` (batch 4 section) and
`BuildingComponents.kif` (`Lath`). Tests: `tests/Buildings/BLD060` to
`BLD068N`, 14 files (9 positive, 5 negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Gypsum` | class | `Mineral` | redefined from legacy Cement.kif (was `CompoundSubstance`), as `Asbestos` is a `Mineral`; solid at room temperature; heated gypsum likely gives off water vapor |
| `Plaster` | class | `Mixture`, `BuildingMaterial` | `Fluid`, then `Solid`; likely has water as an ingredient; purpose: covering the walls and ceilings of rooms |
| `GypsumPlaster` | class | `Plaster` | ingredient `Gypsum`; plaster of Paris |
| `Stucco` | class | `Mixture`, `BuildingMaterial` | `Fluid`, then `Solid`; likely sand and water; purpose: covering the outside surface of a building, which is what sets it apart from `Plaster` |
| `GypsumBoard` | class | `BoardOrBlock`, `BuildingMaterial` | a `GypsumPlaster` core between two `Paper` sheets; purpose: part of a room's wall or ceiling; likely 1/2 or 5/8 in thick; a wet board is likely damaged and may grow a `Fungus` |
| `FireResistantGypsumBoard` | class | `GypsumBoard` | Type X: `Glass` fibers in the core; purpose: part of a wall with a fire-resistance rating |
| `fireResistanceRating` | relation | | `Object` to `TimeDuration`, single-valued; heating by a fire for less than the rating makes burning `Unlikely` |
| `Lath` | class | `Artifact`, `CorpuscularObject` | `LongAndThin`; made of `Wood` or `Steel`; purpose: fixed to a stud or joist, holding plaster (in `BuildingComponents.kif`) |

Reused: `Mineral`, `Mixture`, `WaterSolution`, `Sand`, `Paper`, `Glass`,
`BoardOrBlock`, `Covering`, `Heating`, `Damaging`, `Fungus`, `Fire`,
`Combustion`, `Wet`, `Fluid`, `Solid`, `Gas`, `Likely`, `Unlikely`.

Sources: the Wikipedia articles Plaster (revision 1391717984), Stucco
(1389993325), Drywall (1375278105), Gypsum (1388565530) and Lath and
plaster (1391426935).

Not formalized: the binder of stucco (lime or cement). SUMO's `Lime` is the
fruit, so lime plaster and the binder wait for a lime-substance term;
the documentation mentions a binder without an axiom behind it.

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing in either file (the total error count rose, but only in
sumo's ElectricalEngineering.kif, which changed upstream). Every `&%` link
resolves and both files are ASCII. Documentation claims about decorative
casting, lime and cement plasters, and how Type X board holds together in a
fire were cut, since no axiom states them.

WordNet (`WordNetMappings.patch`, 25 changes in all): gypsum
`&%Gypsum=`, plaster (the mixture) `&%Plaster=`, plaster of Paris
`&%GypsumPlaster=`, stucco `&%Stucco=`, plasterboard `&%GypsumBoard=`,
wallboard `&%GypsumBoard+` and lath `&%Lath=`.

## Test results

Run 20261229-143713 over all eight provers, Sigma-rs's SInE selection.
BLD066, BLD066N and BLD067 were rerun (run 20261229-163608) after
`Weather.kif` was taken out of the batch 4 tests' file lists (finding 1).

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD060 a Type X board can be a resource of constructing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD061 gypsum went into making part of a gypsum board | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD061N a plain gypsum board has glass | negative | not proved | none |
| BLD062 a Type X board contains glass | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD063 gypsum plaster is fluid before solid | time | Theorem | THA |
| BLD063N stucco is solid before fluid | negative | not proved | none |
| BLD064 wet drywall is likely damaged | modality | Theorem | cvc5, THA |
| BLD064N dry drywall is likely damaged | negative | not proved | none |
| BLD065 heated gypsum likely gives off vapor | modality | Theorem | cvc5, THA |
| BLD066 a 45-minute fire is unlikely to burn a one-hour wall | combined | Theorem | none (finding 2) |
| BLD066N a 90-minute fire is unlikely to burn it | negative | not proved | none (after the rerun) |
| BLD067 a 5/8 in board is 1.5875 cm thick | units | Theorem | none (finding 3) |
| BLD068 a lath that is not steel is wood | structure | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD068N a lath is wood | negative | not proved | none |

7 of 9 positive tests have a proof that uses the negated conjecture. No
negative control was proved in the final runs. SUPr (unchecked) also
proves BLD061 to BLD065.

## Findings

1. **SUMO's Weather.kif is inconsistent with any process, in THF.** The
   rules at Weather.kif lines 3204 and 3236 have the antecedent
   `(equal ?SPEED (Mean3MinutesWindSpeedFn ?PLACE ?TIME))` (and the 2-minute
   variant). It holds for any `?PLACE`, since `?SPEED` can be the function's
   own value, so the rules make every entity a `GeographicArea`, hence an
   `Object`, which is disjoint from `Process`. In the first run THA-Vampire
   found this contradiction on BLD066 and BLD066N from the `Heating` in the
   scenario, and Leo-III "proved" the negative control BLD066N. The fix is
   to guard both antecedents with `(instance ?PLACE GeographicArea)` and
   `(instance ?TIME TimeInterval)`, a sumo core change outside this
   project. (The 3-minute rule also says `2 MinuteDuration`.) The batch 4
   tests do not need `Weather.kif`, so it was taken out of their file
   lists; the batch 2 tests still load it, for `PressureMeasure`.
2. **BLD066: `Unlikely` is translated as `Likely` of the negation, through
   an existential formula variable.** On a 15-axiom THF problem with the
   rating rule, THA-Vampire proves that the rule's antecedent holds, with
   the hour to minute conversion, but cannot carry its conclusion over to
   the identically shaped conjecture. This is the same family as BLD051 in
   batch 3 (matching a formula variable) and is a sigma-rs modal
   translation or prover limit, not an ontology error.
3. **BLD067: selection and existential equality.** SInE leaves out Merge's
   Inch to Meter equality, as it did for BLD010 in batch 1 (the unmerged
   SInE fix, sigma-rs PR 316, is about this kind of loss). With that axiom
   added back, on a 6-axiom THF problem THA-Vampire proves
   `(equal Thick12 (MeasureFn 1.5875 Centimeter))` but times out on the
   test's form, an existential over a length equal to 1.5875 cm that is the
   board's thickness. The test is kept as written.
4. Embedded Vampire again ignores its time limit on a TFF unit test
   (BLD067).

## Not done in this batch

- Lime plaster, cement render and staff, pending a lime-substance term.
- Greenboard, blueboard and cement board (moisture-resistant boards).
- Tests of the `Covering` purposes of plaster and stucco.
