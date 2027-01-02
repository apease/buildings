# Batch 20: cranes, loaders, road machines and compressors

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, with
batches 17 to 19), the ninth tools batch of phase 5. Tests:
`tests/Buildings/BLD339` to `BLD369` in sumo, 34 files (31 positive, 3
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `TowerCrane` | class | `Crane`, `StationaryArtifact` | a `Steel` tower and a jib perpendicular to it, with a `Rope` connected to the jib; purpose: `Lifting` a `BuildingMaterial`; likely a `Concrete` counterweight |
| `MobileCrane` | class | `Crane`, `LandVehicle`, `PoweredVehicle` | disjoint from `TowerCrane`; a `Wheel` or `ContinuousTrack`; lifting with it uses a `Rope` |
| `Winch` | class | `HoistingDevice` | a `Rope` connected to a drum; purpose: `Pulling` a rope; pulling turns (`Rotating`) the drum; possibly an `ElectricMotor`; a `Crane` likely has one |
| `AerialWorkPlatform` | class | `MaterialHandlingEquipment` | disjoint from `Crane` and `Elevator`; a `Flat` part; purpose: `Lifting` a `Human` standing `On` it |
| `Telehandler` | class | `LandVehicle`, `PoweredVehicle` | disjoint from `Forklift`; a `Wheel`; purpose: `Lifting` a load; possibly a bucket or a `Winch` |
| `WheelLoader` | class | `LandVehicle`, `PoweredVehicle` | disjoint from `Excavator` and `Bulldozer`; a `Container` at its front (`FrontFn`); purpose: `Putting` `Soil`, `Sand` or `Gravel` into another vehicle; likely wheels |
| `BackhoeLoader` | class | `Backhoe` | a container at its front as well as the back one it inherits; related to `WheelLoader` |
| `SkidSteerLoader` | class | `LandVehicle`, `PoweredVehicle` | disjoint from `WheelLoader`, `Excavator` and `Bulldozer`; two arms connected to a tool; two wheels |
| `RoadRoller` | class | `LandVehicle`, `PoweredVehicle` | a `Wheel`; purpose: `Compressing` soil, gravel, concrete or `Asphalt`; compressing uses a wheel, which touches the material |
| `MotorGrader` | class | `LandVehicle`, `PoweredVehicle` | disjoint from `Bulldozer`; a `Metal` blade between its front and back wheels; purpose: making soil or gravel `Flat` |
| `AsphaltPaver` | class | `LandVehicle`, `PoweredVehicle` | purpose: `Putting` asphalt or concrete on a `Road`; laying includes `Compressing` it; likely rolled by a `RoadRoller` afterwards |
| `Trencher` | class | `Machine` | a wheel or `Chain`; purpose: `Digging` a `HoleRegion` in soil; likely for a `Pipe` or `Wire`; possibly on tracks |
| `PileDriver` | class | `Machine` | purpose: `Impacting` a pile of a `BuildingFoundation` into soil; a part is lifted and falls (`Falling`) before each blow; piles likely wood, steel or concrete |
| `ConcretePump` | class | `Machine` | purpose: `Transfer` of concrete along a part (`path`); possibly a `Hose`; likely on a `Truck`; related to `Pump` and `ConcreteMixer` |
| `AirCompressor` | class | `GasCompressor` | an `ElectricMotor` or `Engine`; purpose: `Compressing` `Air` into a `Container` part; possibly feeds a `NailGun` or `Jackhammer` |

Existing SUMO terms reused: `Crane`, `HoistingDevice`, `Rope`, `Wheel`,
`Steel`, `Soil`, `Pulling`, `Rotating`, `Digging`, `Compressing`,
`Engine`, `ElectricMotor`, `powerComponent`, `Flat`, `Road`, `Pump`,
`BuildingFoundation` and `Container` (Mid-level-ontology.kif),
`MaterialHandlingEquipment`, `Elevator`, `StationaryArtifact`, `Machine`,
`Human`, `On`, `Air`, `Metal`, `Putting`, `Transfer`, `Falling`,
`Impacting`, `ShapeChange`, `HoleRegion`, `Wire`, `path`, `result`,
`located`, `partlyLocated`, `meetsSpatially` and `earlier` (Merge.kif),
`Lifting` (WinogradTerms.kif), `Sand` and `Gravel` (Geography.kif),
`LandVehicle`, `PoweredVehicle` and `Truck` (Transportation.kif),
`GasCompressor`, `Hose` and `PerpendicularOrientation` (Cars.kif),
`ContinuousTrack` (Military.kif), `Asphalt` (Economy.kif),
`BuildingMaterial` and `Concrete` (BuildingMaterials.kif), `Pipe`
(BuildingComponents.kif), and from this project `Backhoe`, `Excavator`,
`Bulldozer`, `Forklift`, `DumpTruck`, `ConcreteMixer`, `NailGun` and
`Jackhammer`.

**`Paver` was taken.** BuildingMaterials.kif's `Paver` is a paving stone,
so the road machine is `AsphaltPaver`, with "paver" and "road paver" as
`termFormat`s.

**A concrete pump is not a `Pump`.** MILO's `Pump` moves fluids, and
fresh concrete is a mixture with stones in it, so `ConcretePump` is a
`Machine` related to `Pump`, not a subclass of it.

**A backhoe loader is a backhoe.** Batch 13's `Backhoe` already says its
bucket is on the back of "a tractor or loader", so `BackhoeLoader` is a
`Backhoe` with a second bucket at its front.

**The inventory's "grader" and "loader" rows were `skip-abstract`,**
because their WordNet senses are a judge and a gun loader. They now point
to `MotorGrader` and `WheelLoader`, and the pneumatic-tire and vibratory
compactor rows to `RoadRoller`, as kinds of it.

**Left out of the axioms, and so out of the documentation:** the slewing
unit, cab and trolley of a tower crane and its assembly by a mobile crane,
the outriggers and telescoping booms of mobile cranes, the capstans and
brakes of winches, the safe working loads of aerial work platforms, the
extending boom of a telehandler, the two booms of a loader, the skid
steering of a skid-steer loader, the vibration and smooth drums of road
rollers, the adjustable blade angle of a grader, the screed of a paver,
the walk-behind trenchers, the steam, diesel and hydraulic hammers of pile
drivers, the boom and line pumps, and the pressure limits and storage
tank cycle of air compressors.

Sources: the Wikipedia articles Crane (machine) (revision 1391581157,
section on tower cranes, the target of Tower crane), Mobile crane
(1310607194), Winch (1386322140), Aerial work platform (1385261501),
Telescopic handler (1394372453), Loader (equipment) (1361997893), Backhoe
loader (1341942271), Skid-steer loader (1383854027), Road roller
(1381173150), Grader (1390982992), Paver (vehicle) (1306919693), Trencher
(machine) (1386210271), Pile driver (1340586135), Concrete pump
(1387636326) and Air compressor (1385116956).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 20 (2286
errors and 5782 warnings in both; the messages differ only in their
timestamps). `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols or unresolved links,
`ruleaudit.py` finds no term without a rule (140 terms in the file), and
`tools/check_links.py` finds no dangling `&%` links.

WordNet: 5 noun synsets remapped in `WordNetMappings30-noun.txt`: air
compressor, pile driver, steamroller, winch and paving machine to the new
terms with `=`. Tower crane, mobile crane, aerial work platform,
telehandler, wheel loader, backhoe loader, skid-steer loader, motor
grader, trencher (the machine) and concrete pump have no synset in
WordNet 3.0.

## Test results

Run 20270101-201441 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 20:14 to 21:08, and run
20270101-210848, 21:08 to 21:12, for BLD367 and BLD367N after the fix in
finding 1.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD339 a tower crane is not a mobile crane | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD340 a tower crane has a rope joined to its jib | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD341 a tower crane is material handling equipment | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD342 a mobile crane is a land vehicle | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD343 lifting with a mobile crane uses a rope | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD344 a mobile crane has a wheel or a track | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD345 pulling with a winch turns a part of it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD346 a winch has a rope joined to a part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD347 a tower crane likely has a winch | modality | Theorem | THA |
| BLD347N a tower crane has a winch | negative | not proved | none |
| BLD348 an aerial work platform is not a crane | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD349 an aerial work platform has a flat part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD350 a telehandler is not a forklift | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD351 a telehandler has a wheel | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD352 a wheel loader has a bucket at its front | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD353 a wheel loader is not an excavator | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD354 a backhoe loader has buckets at its front and back | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD355 a backhoe loader is an excavator | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD356 a skid-steer loader is not a bulldozer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD357 a skid-steer loader has two wheels | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD358 a road roller presses gravel with a wheel | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD359 a road roller is a powered vehicle | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD360 a motor grader has a metal part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD361 a motor grader is not a bulldozer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD362 paving with an asphalt paver presses the asphalt | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD363 asphalt laid by a paver is likely rolled afterwards | modality | Theorem | cvc5; see finding 2 |
| BLD363N asphalt laid by a paver is rolled afterwards | negative | not proved | none |
| BLD364 a trencher has a wheel or a chain | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD365 a pile driver lifts and drops a weight before striking a pile | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD366 a pile driver is a device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD367 pumping concrete moves it along a part of the pump | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA; see finding 1 |
| BLD367N a concrete pump has a hose | negative | not proved | none |
| BLD368 an air compressor has a motor or an engine | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD369 an air compressor is a machine | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |

All 31 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on 33 of the 34;
it timed out on BLD363 (finding 2). SUPr also proved 28 positive tests and
Leo-III 25 (unchecked, since they print no proof).

## Findings

1. **An antecedent with `material` on a scenario object hits the guarded
   domain axiom issue** (batches 16 and 18). The first `ConcretePump` path
   rule had `(material Concrete ?C)` on the pumped object; in the FOF
   problem that gets the guard `(instance ?C CorpuscularObject)`, which
   nothing proves for the scenario's concrete, and E reported BLD367
   CounterSatisfiable. The condition was not needed (the pump's purpose
   already says what it moves), so it was dropped, and BLD367 proves on
   all eight provers.
2. **BLD363 is the first modal test that THA-Vampire did not prove.** Its
   query, that the asphalt a paver lays is likely pressed by a
   `RoadRoller` afterwards, matches the rule's consequent, with an
   `earlier` between the two processes; cvc5 proves it in 6 s and SUPr in
   15 s, and THA-Vampire times out at 120 s. The other two modal tests,
   BLD347 (a crane likely has a winch, through `TowerCrane`) and the
   negative controls, behave as in earlier batches.
3. **Splitting the `RoadRoller` rule kept BLD358 first-order.** The
   wheel touching the material is under a `holdsDuring`, so it is a rule
   of its own (batch 17, finding 1); BLD358, which asks only for the
   wheel as instrument, proves on all the first-order provers.

## Not done in this batch

- Gantry, overhead, container, level-luffing and crawler cranes as terms
  of their own, and crane parts (jib, mast, slewing unit, outrigger).
- Plate compactors and rammers; track loaders and skidders.
- Slipform pavers, cold planers and asphalt plants.
- Generators and lighting towers for building sites.
- Hydraulic jacks, chain hoists and come-alongs.
