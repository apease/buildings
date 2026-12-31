# Batch 7: tiles, grout, terrazzo, pavers and floor coverings

Date: 2026-12-30. Files: `BuildingMaterials.kif` (tiles, grout, terrazzo,
pavers) and `BuildingComponents.kif` (floor coverings). Tests:
`tests/Buildings/BLD090` to `BLD099`, 14 files (10 positive, 4 negative
controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Tile` | class | `BoardOrBlock`, `BuildingMaterial` | purpose: part of a `Roof`, `Floor` or `Wall`; `RoofTile` (batch 6) is now a `Tile` |
| `CeramicTile` | class | `Tile` | material `Clay`; the patient of a `Heating` (fired) |
| `QuarryTile` | class | `CeramicTile` | 1/2 to 3/4 in thick, compared in any unit; purpose: part of a `Kitchen` floor |
| `Grout` | class | `Mixture`, `BuildingMaterial` | `Fluid`, then `Solid`; likely cement, sand and water; purpose: between two tiles, or meeting `Rebar` |
| `Terrazzo` | class | `Mixture`, `BuildingMaterial` | `Fluid`, then `Solid`; likely marble and cement; purpose: part of a floor or wall |
| `Paver` | class | `BoardOrBlock`, `BuildingMaterial` | purpose: part of a `Sidewalk`, `Patio` or `Driveway`; likely supported by `Sand` |
| `FloorCovering` | class | `Artifact` | purpose: part of a `Floor` that a `Human` walks on; above the floor's `Subfloor`; SUMO's `Rug` is now a `FloorCovering` |
| `Carpet` | class | `FloorCovering`, `Fabric` | possibly a `Wool` part, possibly material `Plastic`; likely fixed to the floor of a `Room` |
| `Linoleum` | class | `FloorCovering`, `BuildingMaterial` | a `Fabric` part (the backing); service life at least 20 years |

Sources: the Wikipedia articles Tile (revision 1392541342), Quarry tile
(1365954082), Grout (1391887022), Terrazzo (1391887200), Pavers
(flooring) (1383905523), Flooring (1393883206), Carpet (1389791332) and
Linoleum (1387285035).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing in either file. The first draft said carpet is possibly
made of `Wool` (`material`); `Wool` is a `Fabric` object in SUMO, not a
substance, so the axiom now says a carpet possibly has a `Wool` part.
Every `&%` link resolves and both files are ASCII. Claims about grout's
water-resistant seal, polishing terrazzo, the sand between pavers, and a
20 to 30 year life for machine-woven carpet were cut, since no axiom
states them. Linoleum's ingredients (linseed oil, pine resin, cork) are
described but not formalized: SUMO has no terms for them.

WordNet (`WordNetMappings.patch`, 46 changes in all): floor cover
`&%FloorCovering=`, flooring `&%FloorCovering+`, the rug, carpet and
carpeting synset (was `Clothing+`) `&%FloorCovering+`, tile `&%Tile=`,
paving stone `&%Paver=`, grout `&%Grout=` and linoleum `&%Linoleum=`.

## Test results

Run 20261230-154453 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD090 a quarry tile can be a resource of constructing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD091 a ceramic tile has been heated | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD091N a paver has been heated | negative | not proved | none |
| BLD092 a 3 cm tile is not a quarry tile | units | Theorem | THA |
| BLD092N a 1.5 cm tile is not a quarry tile | negative | not proved | none |
| BLD093 a 1 in tile is not a quarry tile | units | Theorem | subprocess, THA |
| BLD094 grout is fluid before solid | time | Theorem | THA |
| BLD095 grout likely contains cement | modality | Theorem | subprocess, THA |
| BLD095N terrazzo likely contains sand | negative | not proved | none |
| BLD096 a carpet lies above the subfloor | structure | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD097 a roof tile is a board or block | taxonomy | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD098 a 1.5-decade life rules out linoleum | time, units | Theorem | THA |
| BLD098N a 3-decade life rules out linoleum | negative | not proved | none |
| BLD099 a 30-year-old linoleum floor is likely removed | combined | Theorem | THA |

All 10 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 14.

## Findings

1. **Merge.kif's temperature conversions were wrong**, found while
   checking units for quarry tile firing: Celsius to Kelvin subtracted
   273.15, Celsius to Fahrenheit applied the Fahrenheit-to-Celsius
   formula, and Rankine to Kelvin multiplied by 1.8 instead of dividing.
   The sumo fix (commit 969506ea, with six THA tests) is in sumo PR 811,
   branch `fix/temperature-conversions`, not yet merged. No batch 7 test
   uses temperature.
2. **Batch 6's service-life rule carries over**: BLD099 combines the
   `Linoleum` lower bound with the `serviceLife` removal rule and proves on
   THA-Vampire in 20 s.
3. Embedded Vampire again ignores its time limit on TFF unit tests
   (BLD092, BLD092N, BLD093, BLD098, BLD098N), and Leo-III did so twice
   (BLD095, BLD095N).

## Not done in this batch

- Vinyl flooring, laminate, hardwood flooring, cork and porcelain tile
  (water absorption at most 0.5 percent).
- Wall tiles, mosaics and wall coverings.
- The firing temperature of quarry tile (about 2000 F), until the
  temperature fix lands.
