# Batch 9: trim, railings and handrail height limits

Date: 2026-12-30. File: `BuildingComponents.kif`. Tests:
`tests/Buildings/BLD111` to `BLD121N`, 14 files (11 positive, 3 negative
controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Molding` | class | `Artifact`, `CorpuscularObject` | `LongAndThin`; possibly wood, stone, plaster or plastic; purpose: meets two surfaces that meet each other (covers their joint) |
| `Baseboard` | class | `Molding` | meets a `Wall` and a `Floor`; likely wood or plastic |
| `ChairRail` | class | `Molding` | connected to a wall of a `Room`; purpose: no `Chair` meets that wall |
| `DoorCasing` | class | `Molding` | meets a `Doorway` or `Window` and the `Wall` it is part of |
| `Railing` | class | `StationaryArtifact` | one part supports another (the rail) |
| `Handrail` | class | `Railing` | purpose: a `Human` grabs it; on a `Stairway`, purpose: no `Human` falls there; likely held by a `Baluster` or connected to a `Wall` |
| `Guardrail` | class | `Railing` | purpose: no `Human` falls along a path through it |
| `Baluster` | class | `StructuralMember` | purpose: supports a `Railing`; possibly wood or stone |
| `Balustrade` | class | `Railing` | two distinct balusters that support its rail |
| `handrailHeightLimits` | relation | | `BuildingCode`, minimum and maximum `LengthMeasure`; a handrail whose `distance` to a `StairTread` is outside the limits, compared in any unit, does not `conforms` to the code |

`Baseboard`, `ChairRail` and `DoorCasing` are pairwise disjoint. The
height relation follows the batch 3 pattern of `maximumStepRise`: a code
limit and the first-order `conforms` consequence. The Handrail article
gives the limits the tests use: 34 to 38 in in United States codes and
0.9 to 1 m in British standards, measured to the stair nosing.

Sources: the Wikipedia articles Molding (decorative) (revision
1383847660), Baseboard (1378571158), Dado rail (1391371408), Handrail
(1375862066), Baluster (1380791327) and Guard rail (1366107633).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing located in `BuildingComponents.kif`; the warning total is
one higher than after batch 8 and the warning is not printed, even with
`-W all`. Every `&%` link resolves and the file is ASCII. Cut from the
documentation, since no axiom states them: that molding decorates, that
baseboards protect walls from kicks, the 36 in height of chair rails, that
guardrails let light through, metal balusters, and the specific United
States and British limits (they are test scenarios, not facts about every
code). A draft rule had a railing's part support the whole railing; it
now supports the rail, another part.

WordNet (`WordNetMappings.patch`, 62 changes in all): baluster
`&%Baluster=`, bannister `&%Handrail=`, baseboard (was `ArtWork+`)
`&%Baseboard=`, casing `&%DoorCasing=`, molding (the strip) `&%Molding=`,
railing `&%Railing=` and safety rail `&%Guardrail=`.

## Test results

Run 20261230-182046 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD111 a baluster can be a resource of constructing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD112 a baseboard meets a wall and a floor | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD113 no baseboard is a chair rail | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD114 a balustrade's baluster is connected to its rail | structure | Theorem | subprocess, E, THA |
| BLD114N a handrail rests on a baluster | negative | not proved | none |
| BLD115 a handrail is likely held by a baluster or wall | modality | Theorem | THA |
| BLD116 a handrail 1 m up breaks a 34 to 38 in limit | combined | Theorem | THA (97 s) |
| BLD116N a handrail 0.9 m up breaks it | negative | not proved | none |
| BLD117 a handrail 30 in up breaks a 34 to 38 in limit | norms | Theorem | THA |
| BLD118 a handrail 32 in up breaks a 0.9 to 1 m limit | combined | Theorem | THA |
| BLD119 a chair rail is fixed to a wall of a room | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD120 a casing meets a wall with a doorway or window | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD121 a baseboard is likely wood or plastic | modality | Theorem | subprocess, THA |
| BLD121N a molding is likely wood | negative | not proved | none |

All 11 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 14.

## Findings

1. **Code limits with a minimum and a maximum work in any unit.** BLD116
   and BLD118 compare a measured distance with limits stated in another
   unit (meters against inches, and inches against meters) and prove on
   THA-Vampire; BLD116 took 97 s of its 300 s limit.
2. **The same-unit norm test BLD117 proves only on THA-Vampire.** The
   rule's disjunction (below the minimum or above the maximum) seems to
   be harder for the FOF and TFF provers than the single bound of
   batch 3's `maximumStepRise`.
3. Embedded Vampire again ignores its time limit on TFF tests (BLD116,
   BLD116N, BLD117, BLD118), and Leo-III did so several times.
4. **No time-based test in this batch**: none of these terms has a
   temporal fact the sources support.

## Not done in this batch

- Crown molding, picture rail, wainscot and other molding types.
- Newel posts and the guardrail height and drop rule (required at a drop
  of 30 in or more in United States codes).
- Handrail grip size and clearance from the wall.
