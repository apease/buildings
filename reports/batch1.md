# Batch 1: engineered wood and dimensional lumber

Date: 2026-12-28. File: `BuildingMaterials.kif` (first batch).
Tests: `tests/Buildings/BLD001` to `BLD014`, 16 files.

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `BuildingMaterial` | class | `Object` | role-defined: `hasPurpose` rule (a `Human` uses it in `Constructing` a `StationaryArtifact`) plus a first-order snapshot, `(capability Constructing resource ?M)`; `Concrete`, `Brick` and `Lumber` are made subclasses |
| `thickness` | relation | `linearExtent` | single-valued (stated directly); thickness =< width in the same unit |
| `EngineeredWood` | class | `WoodProduct`, `BuildingMaterial` | result of `Manufacture`, two connected wood parts; disjoint from `Lumber` |
| `Plywood` | class | `EngineeredWood` | two distinct `Veneer` plies joined by `Glue`; used for walls, floors and roofs |
| `OrientedStrandBoard` | class | `EngineeredWood` | `LongAndThin` wood strands joined by `Glue`; same uses as plywood |
| `GluedLaminatedTimber` | class | `EngineeredWood` | two distinct `DimensionalLumber` parts joined by `Glue`; part of roofs and bridges |
| `DimensionalLumber` | class | `Lumber` | used as part of the walls, floors and roofs of buildings |
| `TwoByFour` | class | `DimensionalLumber` | green and rough: 2 by 4 in; dried and planed: 1.5 by 3.5 in; part of walls |

Sources: the Wikipedia articles Engineered wood (revision 1388901801),
Plywood (1389553067), Oriented strand board (1382211513), Glued laminated
timber (1391631756) and Lumber (1393136714, for the nominal and dressed
sizes of a 2x4).

Validation: `sumo validate` on the full KB (the 80 `config.xml`
constituents) reports no errors or warnings in `BuildingMaterials.kif`.
Every `&%` link resolves (`tools/check_links.py`), and the file is ASCII.
Documentation was checked claim by claim against the axioms; five claims
were narrowed to what is formalized.

WordNet (`WordNetMappings.patch`, against the sumo repo): plywood becomes
`&%Plywood=`, two-by-four `&%TwoByFour=`, building material
`&%BuildingMaterial+` (was `SelfConnectedObject+`), and fiberboard
`&%EngineeredWood+` (was `Artifact+`).

## Test results

All runs used the dedicated database `local/kb.lmdb`, which holds the 80
constituents plus this file.

| Test | Tier | Expected | SUPr (native) | Vampire via sigma-rs | Vampire, missing axioms added by hand |
|---|---|---|---|---|---|
| BLD001 plywood is a building material | taxonomy | Theorem | Theorem | Theorem | |
| BLD002 glulam is a wood product | taxonomy | Theorem | Theorem | Theorem | |
| BLD003 two-by-four is lumber and a building material | taxonomy | Theorem | Theorem | Theorem | |
| BLD003N lumber is engineered wood | negative | not proved | not proved | not proved | |
| BLD004 no plywood is OSB | disjointness | Theorem | Theorem | Timeout | Theorem |
| BLD005 no two-by-four is plywood | disjointness | Theorem | Theorem | Timeout | Theorem |
| BLD005N plywood is glulam | negative | not proved | not proved | not proved | |
| BLD006 plywood contains glue | structure | Theorem | Theorem | Theorem | |
| BLD006N OSB contains veneer | negative | not proved | not proved | not proved | |
| BLD007 glulam contains a building material | structure | Theorem | Timeout | Timeout | Theorem |
| BLD008 plywood was manufactured | structure | Theorem | Theorem | Theorem | |
| BLD009 two-by-four can be a resource of constructing | capability | Theorem | Theorem | Theorem | |
| BLD010 dressed 2x4 is 8.89 cm wide | units (TFF) | Theorem | not run | Timeout | Theorem (CASC mode only) |
| BLD010N unplaned 2x4 width | negative (TFF) | not proved | not run | not proved | |
| BLD011 green 2x4 is 5.08 cm thick | units (TFF) | Theorem | not run | Timeout | Timeout |
| BLD014 two-by-four inherits the purpose of dimensional lumber | purpose (THF) | Theorem | not run | not run | |

Every Theorem in the Vampire column was checked: the proof uses the
negated conjecture. No proof without it (ContradictoryAxioms) occurred.
The SUPr column comes from a first run on the configured default backend.
Its proofs were not recorded, so the conjecture-use check still has to be
made for that column.

## Findings

1. **sigma-rs axiom selection for the Vampire backend leaves out axioms the
   proof needs.** For BLD004 the general disjointness rule (Merge.kif line
   395) is translated, since it is in the full-KB TPTP, but it is never
   selected. Neither the `--scope` option nor `--autoscale false` changes
   the selection, which is always about 720 axioms. For BLD007 the selection
   omits `(subclass Lumber BuildingMaterial)`, although `BuildingMaterial`
   occurs in the conjecture. For BLD010 it omits the Inch-to-Meter equality
   but includes unrelated shipping-container axioms. Adding the missing
   axioms back by hand makes BLD004, BLD005, BLD007 and BLD010 provable, so
   the ontology content is right. This is worth reporting against
   sigma-rs's selection, which lives outside `prover/saturate/`.
2. **`Millimeter` has no conversion axiom in Merge.kif**; it is only
   documented. `Centimeter`, `Inch` and `FootLength` have one. BLD011 was
   changed to centimeters. Adding
   `(equal (MeasureFn ?N Millimeter) (MeasureFn (MultiplicationFn ?N 0.001) Meter))`
   to Merge.kif is a candidate core fix, outside this project.
3. **`contraryAttribute` is dropped by the translation.** It is a
   variable-arity relation, so `(contraryAttribute Dry Damp)` and its rule
   do not reach the prover. The planned test "a dried board is not damp"
   (BLD013) was removed, since it tests Merge rather than this ontology.
4. **Unit arithmetic over `MeasureFn` is fragile in TFF**, as AGENTS.md
   warns. BLD010 proved only in Vampire's CASC mode, on the full selected
   problem, and not on a minimal one. BLD011 did not prove even with every
   needed axiom present. Later batches should keep unit tests to a single
   conversion and use long timeouts. A unit test that does not prove is
   reported as a prover limitation only after its TPTP has been checked,
   as was done here.
5. The `sumo` default backend in this installation is `native` (SUPr). The
   plan's Vampire runs need `--backend subprocess`.

## Not done in this batch

- The THF test BLD014 and the Leo-III and E runs: these need a tq-batch run
  over `tests/Buildings` (decision D3).
- Time-based tests: free-standing `holdsDuring` facts cannot trigger the
  untimed size rules. Time-based tests start in batch 2, with concrete
  curing, which is time-based by nature.
- `TreatedLumber` moved to batch 2: SUMO has no wood-decay process, and the
  preservative treatment needs one.
