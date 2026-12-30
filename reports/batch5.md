# Batch 5: columns, headers, sill plates, purlins, I-beams and foundations

Date: 2026-12-29. Files: `BuildingComponents.kif` (framing and
foundations) and `BuildingMaterials.kif` (`Plank`, `StructuralSteel`).
Tests: `tests/Buildings/BLD070` to `BLD079`, 13 files (10 positive, 3
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `StructuralColumn` | class | `StructuralMember` | purpose: supports something; can support a `Beam`; possibly stone, concrete, steel or wood; disjoint from `Beam`; column, pillar, post |
| `Header` | class | `Beam` | part of a `Wall`, `Above` a `Window` or `Doorway` of that wall; purpose: supports the part of the wall above it; lintel |
| `SillPlate` | class | `StructuralMember` | part of a `Wall`; likely supported by a `BuildingFoundation`, likely supports a `WallStud`, likely the patient of a `WoodPreserving` |
| `Purlin` | class | `StructuralMember` | part of a `Roof`; can support a `Rafter` |
| `IBeam` | class | `Beam` | a web between two flanges, connected to both; likely `StructuralSteel` |
| `BuildingFoundation` | class | `StationaryArtifact` | part of a `Building`; supports a part of the building that is not part of it; likely meets a `LandArea` |
| `Plank` | class | `Lumber` | thicker than 1.5 in and wider than 2.5 in, compared in any unit |
| `StructuralSteel` | class | `Steel` | material `StructuralSteel` gives material `Steel`; purpose: part of a `StructuralMember` |

The batch uses SUMO's `supports` (Merge.kif): one object bears some of the
weight of another through direct contact, and `supports` implies
`connected`. `BuildingFoundation` is not named `Foundation`, which reads as
the organization (`KaiserFoundation`).

Sources: the Wikipedia articles Column (revision 1388665400), Lintel
(1389084129), Sill plate (1373704821), Foundation (engineering)
(1368412007), Purlin (1286431168), I-beam (1391865056), Plank (wood)
(1343698071) and Structural steel (1365653645).

Left out: `Sheathing`, since the Wikipedia article is a disambiguation
page; it needs a defining source first.

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing in either file. Every `&%` link resolves and both files are
ASCII. Documentation claims about boards (the thinner or narrower lumber),
the uses of planks, and studs being attached to the sill were cut, since
no axiom states them.

WordNet (`WordNetMappings.patch`, 31 changes in all): the architectural
column `&%StructuralColumn=`, foundation (lowest support of a structure)
`&%BuildingFoundation+`, header (the beam over a door or window)
`&%Header=`, sill `&%SillPlate=`, I-beam `&%IBeam=` and structural steel
`&%StructuralSteel=`.

## Test results

Run 20261229-184219 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD070 an I-beam can be a resource of constructing | taxonomy | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD071 a header is in a wall with a window or doorway | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD071N a header is over a window | negative | not proved | none |
| BLD072 a sill plate likely rests on a foundation | modality | Theorem | THA |
| BLD073 a foundation is connected to part of its building | structure | Theorem | embedded, subprocess, THA |
| BLD074 lumber 3 cm thick is not a plank | units | Theorem | THA |
| BLD074N lumber 4 cm thick is not a plank | negative | not proved | none |
| BLD075 lumber 1 in thick is not a plank | units | Theorem | subprocess, THA |
| BLD076 an I-beam is likely made of steel | modality | Theorem | THA |
| BLD076N a purlin is likely made of steel | negative | not proved | none |
| BLD077 a column can support a beam | modality | Theorem | THA |
| BLD078 no column is an I-beam | disjointness | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD079 an I-beam has a part between two others | structure | Theorem | embedded, subprocess, E, iProver, THA |

All 10 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 13.

## Findings

1. **Unit comparisons written for any unit work.** The `Plank` rules take
   the thickness and the 1.5 in limit in a common unit `?U`, as the
   `maximumStepRise` and `fireResistanceRating` rules do. BLD074 needs
   both the Centimeter and the Inch conversion to Meter and proves on
   THA-Vampire in 16 s; the same-unit BLD075 also proves on subprocess
   Vampire.
2. **Embedded Vampire again ignores its time limit on TFF unit tests**
   (BLD074, BLD074N, BLD075).
3. **Modal tests prove only on THA-Vampire** (BLD072, BLD076, BLD077, with
   SUPr and Leo-III unchecked on two of them), as in earlier batches.
4. **No time-based test in this batch.** None of these terms has a
   temporal axiom the sources support; later batches (for example the
   order of building a foundation and the walls on it) can add one.

## Not done in this batch

- Sheathing, top plates, rim joists and the header that carries joist
  ends (a different WordNet sense of header).
- Boards, as the lumber thinner or narrower than a plank.
