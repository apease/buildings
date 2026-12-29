# Batch 3: framing members, subfloors, stairs and building codes

Date: 2026-12-29. File: `BuildingComponents.kif` (first batch).
Tests: `tests/Buildings/BLD040` to `BLD052N`, 18 files (12 positive, 6
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `StructuralMember` | class | `Artifact`, `CorpuscularObject` | `LongAndThin`; `hasPurpose` rule (a `Human` builds it into a `StationaryArtifact`) plus the snapshot `(capability Constructing resource ?M)`; not under `EngineeringComponent`, which is a `Device` |
| `Beam` | class | `StructuralMember` | possibly wood, steel or stone; joists may rest on it; girder is a termFormat |
| `Joist` | class | `StructuralMember` | part of a `Floor` or `Ceiling`; in a floor it meets a `Subfloor`; possibly wood or steel |
| `Rafter` | class | `StructuralMember` | part of a `Roof`; in a `House`, likely wood |
| `WallStud` | class | `StructuralMember` | part of a `Wall`; likely wood, possibly steel |
| `Subfloor` | class | `StationaryArtifact` | part of a `Floor`; likely has a plywood or OSB part |
| `StairStep` | class | `StationaryArtifact` | part of a `Stairway`; has a `StairTread`; possibly no riser (open riser) |
| `StairTread` | class | `StationaryArtifact` | part of a step; purpose: a `Human` walking on it |
| `StairRiser` | class | `StationaryArtifact` | part of a step; meets a tread; its height is at most the step's rise |
| `stepRise` | relation | | `StairStep` to `LengthMeasure`, single-valued |
| `BuildingCode` | class | `Policy` | a code whose `policyOwner` is a `Government` has the property `Law` |
| `maximumStepRise` | relation | | `BuildingCode` to `LengthMeasure`; the owner confers a `Prohibition` on building a higher step (time-indexed), and a higher step does not `conforms` to the code (first-order snapshot) |

`Joist`, `Rafter` and `WallStud` are pairwise disjoint, as are `StairTread`
and `StairRiser`. Existing terms reused: `Wall`, `Floor`, `Ceiling`, `Roof`,
`Stairway`, `House`, `Truss`, `Policy`, `policyOwner`, `conforms`,
`confersNorm`, `Law`, `Prohibition`.

Sources: the Wikipedia articles Joist (revision 1359308920), Rafter
(1388139796), Wall stud (1378679622), Floor (1391412822), Staircase
(1393708188), Stairs (1393057680), Beam (structure) (1359179589) and
Building code (1384485444).

One change from the plan: codes limit the *rise* of a step (top of one
tread to the top of the next), not the height of the riser board (Stairs
article). The plan's riser test BLD088 became BLD049, phrased with
`maximumStepRise`, `stepRise` and `conforms`.

Validation: `sumo validate` on the full KB adds no errors; on a small KB of
the files the new one depends on (Merge, Mid-level, Economy,
Transportation, Weather, Geography, ElectricalEngineering,
BuildingMaterials) it reports nothing in `BuildingComponents.kif`. Every
`&%` link resolves and the file is ASCII. Documentation was checked claim
by claim against the axioms; seven claims were cut or narrowed (load paths
of beams, what studs hold in place, the purpose of building codes, and
others).

WordNet (`WordNetMappings.patch`, rebased on the current sumo file): beam
`&%Beam=`, girder `&%Beam+`, joist `&%Joist=`, rafter `&%Rafter=`, the
stud sense (synset scantling) `&%WallStud=`, step `&%StairStep=`, tread
`&%StairTread=`, riser `&%StairRiser=`, building code `&%BuildingCode=`
(was `Law+`) and structural member `&%StructuralMember=`.

## Test results

tq-batch run 20261229-111345 over all eight provers, Sigma-rs's SInE
selection, each test's KB built from its own `(file ...)` lines. BLD040,
BLD042 and BLD044 were rerun (run 20261229-125826) after the Joist fix in
finding 5, with the same results.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD040 a joist can be a resource of constructing | taxonomy | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD041 a rafter is part of a building | structure | Theorem | embedded, subprocess, iProver, THA |
| BLD041N a rafter is part of a wall | negative | not proved | none |
| BLD042 a floor joist meets a subfloor | structure | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD043 a subfloor is part of a room | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD044 no joist is a wall stud | disjointness | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD045 a tread is part of a stairway | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD046 a riser is no taller than its rise | units | Theorem | subprocess, cvc5, THA |
| BLD047 18 cm rise, riser at most 0.18 m | units | Theorem | THA |
| BLD048 a code a government adopts is law | norms | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD048N a code an organization adopts is law | negative | not proved | none |
| BLD049 21 cm rise breaks a 7.75 in limit | combined | Theorem | THA |
| BLD049N 19 cm rise breaks a 7.75 in limit | negative | not proved | none |
| BLD050 8 in rise breaks a 7.75 in limit | units | Theorem | subprocess, THA |
| BLD051 adoption makes a high step prohibited | time, modality | Theorem | none (finding 1) |
| BLD051N prohibited just before adoption | negative | not proved | none |
| BLD052 a wall stud is likely wood | modality | Theorem | subprocess, THA |
| BLD052N a wall stud is likely steel | negative | not proved | none |

11 of 12 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture (no KB or TQ contradiction). THA-Vampire agrees with the
expected answer on 17 of 18. Embedded Vampire also proves BLD052 but
prints no proof, so that one is unchecked.

## Findings

1. **BLD051: the modal THF translates `Prohibition` two ways.** In the
   conjecture, `(modalAttribute F Prohibition)` with the constant
   `Prohibition` becomes "in every `Obligation`-accessible world, not F".
   Merge's `confersNorm` rule has a variable `?NORM`, so its
   `(modalAttribute ?FORMULA ?NORM)` becomes the generic
   `modalHolds1 ?NORM` form. Instantiating `?NORM` with `Prohibition` never
   yields the special form, so the rule cannot reach the conjecture. With
   the conjecture rewritten by hand into the generic form, THA-Vampire still
   times out, both on the full problem and on a 17-axiom minimal one, so a
   second limit (matching the formula variable by higher-order unification)
   is also in play. Both are sigma-rs translation issues, outside this
   ontology; the test stays as written.
2. **SUPr reports CounterSatisfiable on BLD046**, a theorem the other
   provers prove, and on BLD051 and BLD051N. It is recorded here only:
   `prover/saturate/` is not changed by this project.
3. **Embedded Vampire hangs on the TFF unit tests** (BLD046, BLD047,
   BLD049, BLD049N, BLD050): it ignores its time limit and is killed.
4. **Unit comparisons across units prove only on THA-Vampire** (BLD047,
   BLD049), as in batches 1 and 2. Same-unit comparisons (BLD046, BLD050)
   also prove on subprocess Vampire.
5. **A possibility that was impossible.** A draft rule said a joist is
   possibly `DimensionalLumber`. In current SUMO, `WoodProduct` is an
   `OrganicCompound`, so lumber is a `Substance`, while a `StructuralMember`
   is a `CorpuscularObject`, and the two are disjoint. A possibility that
   fails in every world makes any problem with a joist inconsistent under
   the modal translation. This was found by reading the axioms, not by a
   prover. The rule now says a joist is possibly made of `Wood`
   (`material`), which is consistent. A stud or joist that is itself a
   piece of lumber needs sumo PR 808 (WoodProduct no longer a chemical
   compound) before it can be stated.
6. With the KB loaded, tq-batch sends the modal THF to cvc5, Leo-III and
   THA-Vampire for every test, because the selected axioms include modal
   operators even when the test does not.

The comparison run with each prover's own selection (`--full-kb`) covered
BLD040 to BLD045: the Sigma-rs selection did as well or better for every
prover (`local/tq-runs/20261229-111345/comparison.md`).

## Not done in this batch

- Sheathing, headers, sill plates, columns, purlins, I-beams and trim:
  later component batches.
- A positive test that a code-conforming step is permitted: the code gives
  only limits, so conformance cannot be proved from one limit.
