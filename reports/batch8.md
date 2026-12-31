# Batch 8: windows, doors and door hardware

Date: 2026-12-30. File: `BuildingComponents.kif`. Tests:
`tests/Buildings/BLD100` to `BLD110`, 14 files (11 positive, 3 negative
controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `WindowSash` | class | `Artifact`, `CorpuscularObject` | part of a `Window`; has a `Glass` part; possibly material `Plastic` (vinyl) |
| `CasementWindow` | class | `Window` | a sash joined to another part of the window by a `Hinge`; its sashes can be the patient of `Rotating` |
| `DoubleHungWindow` | class | `Window` | two sashes, one `Above` the other; its sashes can be the patient of `Translocation`; disjoint from `CasementWindow` |
| `BayWindow` | class | `Window` | a window between two other windows, all three parts of it |
| `Dormer` | class | `StationaryArtifact` | part of a `Roof`; likely has a `Window` part |
| `SlidingGlassDoor` | class | `Door` | two distinct glass parts, one of which can be the patient of `Translocation` |
| `FoldingDoor` | class | `Door` | a `Hinge` part connecting two other parts |
| `GarageDoor` | class | `Door` | part of a `Garage`; purpose: a `Human` drives an `Automobile` through it; possibly wood, steel or aluminum |
| `DoorHardware` | class | `EngineeringComponent` | connected to a `Door` |
| `Doorknob` | class | `Handle`, `DoorHardware` | purpose: a `Human` turns it (`Rotating`), which causes the `Opening` of a door it is connected to |

The terms build on SUMO's `Window`, `Door`, `Doorway`, `Hinge`, `Handle`
and `Garage` (Mid-level-ontology.kif). `Hinge` and `Lock` are not made
subclasses of `DoorHardware`: a hinge or a lock is not always on a door.

Sources: the Wikipedia articles Window (revision 1391202873), Sash window
(1362697499), Casement window (1389722021), Bay window (1362694866),
Dormer (1368997632), Door (1390267847), Sliding glass door (1393351209),
Folding door (1391709742), Garage door (1386065362), Door furniture
(1370139677) and Door handle (1391896968).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing in `BuildingComponents.kif`. Every `&%` link resolves (a
plural link `&%WindowSashes` did not and was reworded) and the file is
ASCII. Cut from the documentation, since no axiom states them: that bay
window side windows are usually casements or double-hung, that dormers
add usable space, that sliding glass doors light a room and open onto a
patio, and the US share of vinyl sashes, which supports only a
possibility, not likelihood, in general.

WordNet (`WordNetMappings.patch`, 55 changes in all): bay window
`&%BayWindow=`, casement (the sash) `&%WindowSash+`, casement window
`&%CasementWindow=`, doorknob `&%Doorknob=`, dormer `&%Dormer=`,
double-hung window and sash window `&%DoubleHungWindow=`, folding door
`&%FoldingDoor=` and sash `&%WindowSash=`.

## Test results

Run 20261230-170938 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD100 a doorknob is connected to a door | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD101 a casement window has a sash that can rotate | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD101N a double-hung sash can rotate | negative | not proved | none |
| BLD102 a double-hung window has one sash above another | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD103 no casement window is double-hung | disjointness | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD104 a bay window has a window between two others | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD105 a casement window contains glass | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD106 a dormer likely has a window | modality | Theorem | THA |
| BLD106N a dormer has a window | negative | not proved | none |
| BLD107 a garage door is in a doorway and a garage | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD108 a folding door has a hinge joining its parts | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD109 a 25 mm tile is not a quarry tile | units | Theorem | THA |
| BLD109N 15 mm does not rule out a quarry tile | negative | not proved | none |
| BLD110 a garage door can be made of steel | modality | Theorem | THA |

All 11 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 14.

## Findings

1. **The Millimeter conversion is now in Merge.kif**, from sumo PR 808,
   which also stopped making every `WoodProduct` a chemical compound.
   BLD109 converts millimeters and inches to meters and proves on
   THA-Vampire in 27 s. Since lumber is no longer a `Substance`, a
   framing member that is itself a piece of lumber (batch 3, finding 5)
   can now be stated.
2. **No time-based test in this batch**: none of these terms has a
   temporal fact the sources support.
3. Embedded Vampire again ignores its time limit on TFF unit tests
   (BLD109, BLD109N), and Leo-III did so once (BLD106).

## Not done in this batch

- Awning, hopper, fixed and sliding windows; transoms and sidelights.
- Panel (stile and rail) doors, pocket doors and revolving doors.
- Hinges counted per door ("about three"), latches, strike plates and
  deadbolts.
- Trim: molding, baseboard, door casing and chair rail.
