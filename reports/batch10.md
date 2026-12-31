# Batch 10: insulation, housewrap, vapor barriers and R-values

Date: 2026-12-30. File: `BuildingMaterials.kif`. Tests:
`tests/Buildings/BLD122` to `BLD131N`, 14 files (10 positive, 4 negative
controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `ThermalResistanceMeasure` | class | `FunctionQuantity` | the R-value, as `PressureMeasure` is a `FunctionQuantity` |
| `SquareMeterKelvinPerWatt` | unit | `CompositeUnitOfMeasure` | the SI R-value unit (RSI) |
| `SquareFootFahrenheitHourPerBTU` | unit | `CompositeUnitOfMeasure` | the US R-value unit; one is 0.176 RSI |
| `thermalResistance` | relation | | `Object` to `ThermalResistanceMeasure`, single-valued |
| `minimumThermalResistance` | relation | | `BuildingCode`, a class, a `ThermalResistanceMeasure`; an instance of the class with a lower R-value, compared in any unit, does not `conforms` to the code |
| `BuildingInsulation` | class | `BuildingMaterial` | purpose: part of a wall, roof, ceiling or floor of a building; has a `thermalResistance` |
| `MineralWool` | class | `BuildingInsulation`, `Mixture` | likely ingredient `Rock`; R-2.5 to R-4 per inch |
| `GlassWool` | class | `BuildingInsulation`, `Mixture` | ingredient `Glass`; R-2.5 to R-4 per inch |
| `ExpandedPolystyrene` | class | `BuildingInsulation`, `Polystyrene` | not a `VaporBarrier` |
| `SprayFoamInsulation` | class | `BuildingInsulation`, `Mixture` | `Fluid`, then `Solid`; R-3.4 to R-6.7 per inch |
| `Housewrap` | class | `BuildingMaterial`, `Artifact` | purpose: part of a `Wall` that no `Precipitation` wets; disjoint from `BuildingInsulation` |
| `VaporBarrier` | class | `BuildingMaterial`, `Artifact` | likely `Plastic`; purpose: part of an assembly with no `Condensing` in it; disjoint from `Housewrap` and `ExpandedPolystyrene` |

SUMO's `InsulatorSubstance` (engineering.kif) is about negligible
electrical conductivity, so building insulation is not put under it.
SUMO has no thermal-resistance measure or relation, so both are new; the
units follow the pattern of `PoundForcePerSquareInch` (batch 2): a
`CompositeUnitOfMeasure` with one conversion equality.

The per-inch rules take the thickness in inches and the R-value in US
units, the form in which the sources state them. Making them work in any
unit would need the prover to divide (to find the thickness in inches
from another unit), which earlier batches showed it does not do.

Sources: the Wikipedia articles Building insulation (revision
1393025522), R-value (insulation) (1386598768), Mineral wool
(1385640542), Glass wool (1386102193), Spray foam (1385746959), Housewrap
(1374127724) and Vapor barrier (1389730509).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing located in `BuildingMaterials.kif`; the warning total is
two higher than after batch 9 and the warnings are not printed. Every
`&%` link resolves and the file is ASCII. Not formalized: that housewrap
lets water vapor through (SUMO has no vapor-permeability term; the
disjointness from `VaporBarrier` is what states the difference), and that
the expanded polystyrene beads are pressed into boards. The air pockets
in glass wool were cut from its documentation.

WordNet (`WordNetMappings.patch`, 64 changes in all): mineral wool and
glass wool, both `InsulatorSubstance+` before, now `&%MineralWool=` and
`&%GlassWool=`.

## Test results

Run 20261230-201944 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD122 EPS can be a resource of constructing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD123 no housewrap is building insulation | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD123N glass wool is a vapor barrier | negative | not proved | none |
| BLD124 insulation has a thermal resistance | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD125 R-38 in US units is RSI 6.688 | units | Theorem | THA (78 s) |
| BLD126 a ceiling at RSI 5 breaks an R-38 minimum | combined | Theorem | THA |
| BLD126N a ceiling at RSI 7 breaks it | negative | not proved | none |
| BLD127 a ceiling at R-30 breaks an R-38 minimum | norms | Theorem | subprocess, THA |
| BLD128 a 6 in batt rated R-30 is not glass wool | units | Theorem | subprocess, THA |
| BLD128N a 6 in batt rated R-19 is not glass wool | negative | not proved | none |
| BLD129 a 2 in layer rated R-15 is not spray foam | units | Theorem | subprocess, THA |
| BLD130 spray foam is fluid before solid | time | Theorem | THA |
| BLD131 a vapor barrier is likely plastic | modality | Theorem | subprocess, THA |
| BLD131N housewrap is likely plastic | negative | not proved | none |

All 10 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 14.

## Findings

1. **A new composite unit and a code minimum work across units.** BLD126
   compares a ceiling R-value in RSI with a minimum in US units and
   proves on THA-Vampire in 13 s. The plain conversion BLD125 takes 78 s,
   longer than the norm test that contains it.
2. **Linear bounds with a product prove on subprocess Vampire too.**
   BLD128 and BLD129 (an R-value against 4 or 6.7 times the thickness)
   prove on subprocess Vampire as well as THA-Vampire, since thickness
   and R-value are both stated in the rule's own units.
3. SUPr reports CounterSatisfiable on the negative control BLD123N,
   which is the right verdict for an unprovable query. Embedded Vampire
   again ignores its time limit on TFF tests, and Leo-III did so three
   times.

## Not done in this batch

- Extruded polystyrene, polyisocyanurate, cellulose, cotton batts and
  straw-bale walls (R-values in the R-value article).
- Reflective insulation and radiant barriers.
- Vapor retarder classes by permeance (perms) and the US to SI perm
  conversion.
- R-values of whole assemblies (the sum of the layers), which the
  R-value article warns is not exact for compressed low-density layers.
