# Batch 14: axes, workbenches, vises, ladders, saws and wrenches

Date: 2026-12-31. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-ontology`, ontologyportal/sumo PR 818), the third
tools batch of phase 5 and the first written there after the move. Tests:
`tests/Buildings/BLD186` to `BLD203` in sumo, 22 files (18 positive, 4
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Axe` | class | `CuttingDevice`, `HandTool` | a `Blade` and a `Handle`; purpose: cutting `Wood`; possibly `Felling` |
| `Rasp` | class | `FileDevice`, `HandTool` | a `Steel` part; purpose: a `ShapeChange` of wood or metal; likely a `Handle` |
| `Workbench` | class | `Table` | purpose: a `Human` works on an object that is `On` it; likely has a `Vise` |
| `Vise` | class | `Clamp`, `Holder` | two jaws and a `Screw`; purpose: `Keeping` an object during work on it; turning the screw moves a jaw before it holds; likely fixed to a `Workbench` |
| `Tarpaulin` | class | `Artifact`, `CorpuscularObject` | `Pliable`; likely `Fabric` or `Plastic`; purpose: `covers` an object so that no `Precipitation` wets it; likely has a `HoleRegion` |
| `DumpTruck` | class | `Truck` | a `Container` bed with a `Hinge` at its back (`BackFn`); purposes: raising the bed so the load falls out, and carrying `Soil` or `Gravel` |
| `Forklift` | class | `LandVehicle`, `PoweredVehicle`, `MaterialHandlingEquipment` | disjoint from `Truck`; two forks at its front (`FrontFn`); purpose: raising a load that is on a fork and moving it |
| `Stepladder` | class | `Ladder` | two frames joined by a `Hinge`; possibly climbed with no `Wall` supporting it; possibly `Folding` |
| `TableSaw` | class | `CircularSaw` | an `ElectricMotor`; when it cuts, a part supports the work and a part of the blade is `Above` that part; likely cuts wood |
| `DrillPress` | class | `Drill`, `PowerTool` | likely fixed to a `Workbench` or `Floor`; drilling a hole moves a part down (`MotionDownward`) |
| `Sander` | class | `PowerTool` | purpose: `Smoothing`; smoothing with it moves `Sandpaper` that touches the surface |
| `Caliper` | class | `MeasuringDevice` | two jaws or points; purpose: knowing a `linearExtent`, `width` or `diameter`; related to `TapeMeasure` |
| `AdjustableWrench` | class | `Wrench`, `HandTool` | a jaw that can move; possibly turns `Bolt`s or `MechanicalNut`s of different widths |
| `HexKey` | class | `Wrench`, `HandTool` | `Steel`; disjoint from `AdjustableWrench`; purpose: turning a `Screw` or `Bolt` with an end in a hole in it |

Existing SUMO terms reused: `Drill`, `Clamp`, `Ladder`, `Table`, `Holder`,
`FileDevice`, `MaterialHandlingEquipment`, `Hinge`, `Screw`, `Blade`,
`Handle`, `Felling` (Economy.kif), `Folding`, `Smoothing`, `Soil`, `Wall`
and `Floor` (Mid-level-ontology.kif), `Wrench`, `Bolt`, `MechanicalNut`
and `HandTool` (Cars.kif), `Truck`, `LandVehicle` and `PoweredVehicle`
(Transportation.kif), `Gravel` (Geography.kif), `covers`, `Keeping`,
`MotionUpward`, `MotionDownward`, `Falling`, `Pliable`, `Precipitation`,
`Wetting`, `HoleRegion`, `hole`, `partiallyFills`, `Measuring`,
`linearExtent`, `width` and `diameter` (Merge.kif), and from this project
`PowerTool`, `CircularSaw`, `Sandpaper` and `TapeMeasure`. SUMO's
`MaterialHandlingEquipment` already names forklifts as an example, so it
is a parent of `Forklift`.

**Calipers are not hand tools here.** Cars.kif's `HandTool` is an
`UnpoweredDevice`, which "lacks a part that is a power source", and digital
calipers have a battery. `Caliper` is a `MeasuringDevice` only. The same
question applies to batch 12's `TapeMeasure` (a `HandTool`); laser
distance meters are not tape measures, so it was left as it is.

**A forklift is not a truck.** Wikipedia calls it an "industrial truck",
but SUMO's `Truck` is a `SelfPoweredRoadVehicle` meant to carry cargo on
roads, and WordNet's hypernym of forklift is self-propelled vehicle, not
truck. `Forklift` is disjoint from `Truck`.

**Monkey wrenches are adjustable wrenches.** Wikipedia says the name is
also used for any adjustable wrench, so "monkey wrench" is a `termFormat`
of `AdjustableWrench`, and the WordNet synsets for monkey wrench and pipe
wrench are mapped to it with `+`. Pipe wrenches have no term of their own
yet.

Sources: the Wikipedia articles Axe (revision 1394144099), Rasp
(1310441264), Workbench (1384238727), Vise (1367469649), Tarpaulin
(1389248620), Dump truck (1383682026), Forklift (1392470104), Ladder
(1391368843), Table saw (1393371275), Drill press (1379951570), Sander
(1382219791), Calipers (1386940311), Adjustable spanner (1389081607),
Monkey wrench (1382122939) and Hex key (1390646328).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 14 (2282
errors and 5782 warnings in both, all in other files; one, the
`Snow` in the batch 13 `Bulldozer` rule, is in this file and comes from
Weather.kif not being in that KB). `checkdupes.py` finds no
case-insensitive collisions, `checkdefs.py` finds no undefined symbols or
unresolved links, `ruleaudit.py` finds no term without a rule (51 terms in
the file), and `tools/check_links.py` finds no dangling `&%` links.

WordNet: 16 noun synsets remapped in `WordNetMappings30-noun.txt`: axe,
workbench, vise, tarpaulin, dump truck, forklift, stepladder, table saw,
drill press, sander, rasp, caliper, adjustable wrench and Allen wrench to
the new terms with `=`, and monkey wrench and pipe wrench to
`AdjustableWrench` with `+`.

## Test results

Run 20261231-151703 over all eight provers, Sigma-rs's SInE selection,
with tq-batch at commit `f7fd7a8` (see finding 1).

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD186 an axe is not a power tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD187 an axe has a blade and a handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD188 a hex key is not an adjustable wrench | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD189 a vise holding something had its screw turned first | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD190 a workbench is furniture | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD191 a vise is likely fixed to a workbench | modality | Theorem | THA |
| BLD191N a vise is fixed to a workbench | negative | not proved | none |
| BLD192 a tarpaulin is not rigid | disjointness | Theorem | embedded, subprocess, E, iProver, THA |
| BLD193 a dump truck is a cargo vehicle | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD194 a dump truck has a hinge at its back | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD195 a forklift is not a truck | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD196 a table saw has an electric motor | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD196N a sander has an electric motor | negative | not proved | none |
| BLD197 a board cut on a table saw rests on a part of it | combined | Theorem | THA (34 s); see finding 2 |
| BLD198 smoothing with a sander uses sandpaper | structure | Theorem | cvc5, THA; see finding 3 |
| BLD199 drilling with a drill press moves a part down | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD200 a stepladder has a hinge | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD201 a rasp has a steel part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD201N a rasp is made of steel | negative | not proved | none |
| BLD202 a forklift has a wheel | taxonomy | Theorem | embedded, subprocess, E, iProver, THA |
| BLD203 a tarpaulin likely has a hole | modality | Theorem | THA |
| BLD203N a tarpaulin has a hole | negative | not proved | none |

All 18 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 22. SUPr
also proved every positive test except BLD202 (unchecked, since it prints
no proof), and Leo-III proved 14 (unchecked).

## Findings

1. **The selection fix works.** BLD186 needs
   `(disjoint PowerTool UnpoweredDevice)`, the fact batch 12's BLD145 and
   batch 13's BLD163 could not get. With tq-batch no longer setting
   `SIGMA_PINNED_OWNERSHIP_DISABLE=1` (tq-batch commit `f7fd7a8`, now on
   its local `main`), it proves
   on all eight provers in under 30 s.
2. **A conjunction under `holdsDuring` is hard for the first-order
   provers.** BLD197's query is the consequent of the `TableSaw` cutting
   rule, with `(and ...)` as `holdsDuring`'s formula argument. Vampire and
   E give up; THA-Vampire proves it in 34 s.
3. **BLD198 times out on Vampire, E and iProver** although it only
   instantiates the `Sander` rule and drops two conjuncts; cvc5 and
   THA-Vampire prove it in about 15 s. The dropped conjuncts are under a
   `holdsDuring`, as in finding 2.
4. **Modal tests prove only on THA-Vampire**, as in earlier batches; the
   first-order Vampire runs get the modal THF translation and time out.

## Not done in this batch

- Pipe wrenches, bench grinders, chain saws, mitre saws, jigsaws, planes
  and spokeshaves, hatchets, splitting mauls and adzes.
- Ladder duty ratings and the OSHA rules on ladder angle (4 to 1) and the
  top step of a stepladder.
- Dump truck payloads and the forklift load-center and capacity plate.
- Socket and fastener sizes for wrenches and hex keys, and caliper
  resolution.
