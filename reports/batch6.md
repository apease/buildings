# Batch 6: roofing materials and service life

Date: 2026-12-29. Files: `BuildingMaterials.kif` (service life and
roofing) and `BuildingComponents.kif` (`MetalRoof`). Tests:
`tests/Buildings/BLD080` to `BLD089N`, 14 files (10 positive, 4 negative
controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `serviceLife` | relation | | `Object` to `TimeDuration`, single-valued; an object whose `age` is greater than its service life is likely the patient of a `Removing` (compared in any unit) |
| `RoofingMaterial` | class | `BuildingMaterial` | purpose: part of a `Roof`; on a building, purpose: no `Precipitation` causes a `Wetting` of a `Room` of the building |
| `Shingle` | class | `RoofingMaterial`, `CorpuscularObject` | on a roof, likely overlaps another shingle; a slate shingle's service life is at least 60 years |
| `AsphaltShingle` | class | `Shingle` | has an `Asphalt` part; service life between 12 and 30 years |
| `WoodShingle` | class | `Shingle` | material `Wood`; `Flammable` |
| `Shake` | class | `WoodShingle` | the result of a `Separating` (splitting) of something made of wood |
| `Slate` | class | `Rock` | solid at room temperature; purpose: part of a `Shingle` |
| `RoofTile` | class | `RoofingMaterial`, `CorpuscularObject` | possibly clay, slate or concrete; a clay or slate tile's service life is over 100 years |
| `Underlayment` | class | `RoofingMaterial` | on a roof, likely below a shingle or roof tile |
| `TarPaper` | class | `Underlayment`, `Paper` | has an `Asphalt` part; roofing felt, felt paper |
| `Straw` | class | `PlantSubstance` | `Dry`; was once part of a `CerealGrass` |
| `Thatch` | class | `RoofingMaterial`, `CorpuscularObject` | likely material `Straw` |
| `MetalRoof` | class | `Roof` | has a part made of steel, copper, aluminum, zinc or lead; service life at least 30 years (in `BuildingComponents.kif`) |

SUMO had no lifespan relation (only population life-expectancy functions
in People.kif), so `serviceLife` is new. The lifespans come from the
articles: asphalt shingle roofs 12 to 30 years (three-tab 15 to 18,
dimensional 24 to 30, typical 25), slate shingles 80 to 400 years and
slate roofs 60 to 125, clay and slate tiles over 100 years, and metal
roofs 30 to 100 years.

Sources: the Wikipedia articles Roof shingle (revision 1393899476),
Asphalt shingle (1372479857), Wood shingle (1389775108), Roof tiles
(1391274191), Slate (1386012228), Tar paper (1390900406), Straw
(1392366082), Thatching (1393606943), Metal roof (1391802792) and
Domestic roof construction (1392675569).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing located in either file; the warning total is one higher
than after batch 5, with no diagnostic printed for it. Every `&%` link
resolves and both files are ASCII. Documentation claims about straw as
bedding and fodder, thatch as insulation, slate floor tiles and glass or
plastic roof tiles were cut, since no axiom states them.

WordNet (`WordNetMappings.patch`, 39 changes in all): roofing (the
material) `&%RoofingMaterial=`, shingle and shake `&%Shingle=`, slate (the
rock) `&%Slate=`, slate (layers used for roofing) `&%Shingle+`, roof tile
`&%RoofTile=`, roofing paper `&%TarPaper=`, thatch (the plant stalks)
`&%Thatch=` and straw (the plant fiber, was `Hay=`) `&%Straw=`.

## Test results

Run 20261229-192818 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD080 a shake can be a resource of constructing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD081 a wood shingle can burn | modality | Theorem | THA |
| BLD081N an asphalt shingle can burn | negative | not proved | none |
| BLD082 a 40-year-old asphalt shingle is likely removed | time | Theorem | THA |
| BLD082N a 10-year-old one is likely removed | negative | not proved | none |
| BLD083 3 decades outlives a 25-year life | time, units | Theorem | THA (168 s) |
| BLD084 nothing with a 50-year life is an asphalt shingle | units | Theorem | subprocess, THA |
| BLD084N a 20-year life rules out asphalt | negative | not proved | none |
| BLD085 a slate shingle cannot have a 5-decade life | units | Theorem | THA |
| BLD086 a shake was split from wood | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD087 tar paper contains asphalt | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD088 straw was once part of a cereal grass | time | Theorem | THA |
| BLD089 a metal roof has a part of some metal | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD089N a metal roof has a copper part | negative | not proved | none |

All 10 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 14.

## Findings

1. **Time comparisons across units work with the any-unit pattern.**
   BLD083 (an age in decades against a life in years) and BLD085 (a life
   in decades against a minimum in years) both prove on THA-Vampire,
   through Merge's `DecadeDuration` to `YearDuration` equality. BLD083
   took 168 s of its 300 s limit.
2. **`Likely` conclusions prove; the earlier `Unlikely` one did not.** The
   service-life rule concludes `Likely` directly, and BLD082 and BLD083
   prove, where batch 4's `Unlikely` conclusion (BLD066) could not be
   matched. Rules in later batches should prefer `Likely` and
   `Possibility` conclusions.
3. Embedded Vampire again ignores its time limit on TFF unit tests
   (BLD084, BLD084N, BLD085), and Leo-III did so once (BLD089N).

## Not done in this batch

- Asphalt roll roofing, roofing membranes, liquid roofing, solar shingles
  and flat roofs.
- A general `Tile` class (ceramic, quarry and floor tiles); `RoofTile` is
  under `RoofingMaterial` until it exists.
- Wall shingles and siding.
