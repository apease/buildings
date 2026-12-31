# Batch 11: plumbing, ducts, HVAC, wiring and escalators

Date: 2026-12-30. Files: `BuildingComponents.kif` (systems) and
`BuildingMaterials.kif` (`GalvanizedSteel`). Tests:
`tests/Buildings/BLD132` to `BLD143`, 15 files (12 positive, 3 negative
controls). The tests also load engineering.kif (for `Faucet` and `Valve`)
and HouseholdAppliances.kif (for `CentralHeatingSystem`).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `GalvanizedSteel` | class | `Steel` | material `GalvanizedSteel` gives a `Zinc` superficial part and material `Steel` |
| `Pipe` | class | `Tube` | possibly copper, steel or plastic; a galvanized steel pipe's service life is 30 to 50 years (any unit); related to `Pipeline` (a `Transitway`) |
| `PlumbingSystem` | class | `PhysicalSystem` | located in a `Building`; a `Pipe` and a `PlumbingFixture` are system parts |
| `PlumbingFixture` | class | `Device` | a system part of a `PlumbingSystem`; connected to a drain `Pipe` with a `PlumbingTrap` part; `Toilet`, `Shower` and `BathTub` are now plumbing fixtures |
| `Sink` | class | `PlumbingFixture`, `Container` | a `Faucet` connected to it; likely in a `Kitchen` or `Bathroom`; `WashBasin` is now a `Sink` |
| `PlumbingTrap` | class | `Pipe` | likely contains water; purpose: no gas moves through it |
| `Duct` | class | `Tube` | purpose: air moves through it to or from a `Room`; likely galvanized steel |
| `HVACSystem` | class | `PhysicalSystem` | located in a `Building`; a heating device, central heating system or air conditioner is a system part; likely ducts |
| `ElectricalWiring` | class | `PhysicalSystem` | located in a `Building`; a `Wire` connected to an `ElectricalOutlet`, both system parts |
| `Escalator` | class | `TransportationDevice` | part of a `Building`; carries a `Human` between two `BuildingLevel`s; instrument of `MotionUpward` and `MotionDownward`; disjoint from `Elevator` |

Existing SUMO terms reused: `Tube`, `Toilet`, `Shower`, `BathTub`,
`WashBasin`, `Elevator`, `WaterHeater`, `AirConditioner`,
`ElectricalOutlet`, `Wire` (Mid-level-ontology.kif), `Faucet` and `Valve`
(engineering.kif), `CentralHeatingSystem` (HouseholdAppliances.kif),
`Pipeline` (Transportation.kif), and `systemPart` (Merge.kif).
`ElectricalCircuit` in engineering.kif is an `ElectricDevice`, so building
wiring is a `PhysicalSystem` instead.

**A duplicate caught before commit.** The first draft defined `Bathtub`.
SUMO already has `BathTub` (Mid-level-ontology.kif), which the earlier
existence check missed because it looked for exact names only. The draft
term was removed, `BathTub` was made a `PlumbingFixture`, and its rules
moved onto it; BLD135N was rerun with `BathTub` and stays unproved. A
case-insensitive check of every term in both files against all SUMO
files found no other duplicate; terms that share a name with a SUMO term
are the deliberate ones (subclass facts on `Concrete`, `Brick`, `Lumber`,
`Rug`, `Toilet`, `Shower`, and the legacy redefinitions of `Gypsum`,
`Rebar` and `compressiveStrength` under decision D1). The WordNet
mappings are now also checked for an existing `=` term before a new term
is added.

A second draft error: the trap rule said `(instance ?G Gas)`, but `Gas`
is a `PhysicalState` attribute in SUMO, not a class. The rule now says
`(attribute ?G Gas)`. The validator did not report the first form.

Sources: the Wikipedia articles Plumbing (revision 1393181768), Pipe
(fluid conveyance) (1393043494), Plumbing fixture (1382630371), Trap
(plumbing) (1374021542), Bathtub (1393451543), Duct (flow) (1394083301),
Electrical wiring (1392355105) and Escalator (1391054537).

Validation: on a small KB of the files the two depend on, `sumo validate`
reports nothing located in either file. Every `&%` link resolves and both
files are ASCII. Cut from the documentation, since no axiom states them:
that galvanizing keeps steel from rusting, the escalator's chain of steps
and its 30 or 35 degree slope (SUMO has no inclination relation for an
object), and cast-iron bathtubs.

WordNet (`WordNetMappings.patch`, 72 changes in all): duct `&%Duct=`,
escalator `&%Escalator=`, pipe (was `Pipeline+`) `&%Pipe=`, plumbing
`&%PlumbingSystem=`, plumbing fixture `&%PlumbingFixture=`, sink (was
`WashBasin+`) `&%Sink=`, trap (the drain) `&%PlumbingTrap=` and wiring
(was `ElectricalCircuit+`) `&%ElectricalWiring=`.

## Test results

Run 20261230-211300 over all eight provers, Sigma-rs's SInE selection;
BLD135N rerun (20261230-215455) after the `BathTub` change.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD132 a toilet is part of a plumbing system | taxonomy | Theorem | embedded, subprocess, E, iProver, THA |
| BLD133 a sink has a faucet | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD134 a shower drains through a trap | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD135 a plumbing system has a pipe | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD135N a bathtub is in a bathroom | negative | not proved | none |
| BLD136 a sink is likely in a kitchen or bathroom | modality | Theorem | THA |
| BLD137 a duct is likely made of steel | modality | Theorem | THA |
| BLD138 a galvanized pipe cannot have a 6-decade life | time, units | Theorem | THA |
| BLD138N a 4-decade life rules out a pipe | negative | not proved | none |
| BLD139 a 45-year-old galvanized pipe is likely removed | combined | Theorem | THA |
| BLD140 no escalator is an elevator | disjointness | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD141 an escalator is part of a building | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD142 an HVAC system has a heater or air conditioner | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD142N an HVAC system has a duct | negative | not proved | none |
| BLD143 building wiring has a wire connected to an outlet | structure | Theorem | embedded, subprocess, E, iProver, THA |

All 12 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 15.

## Findings

1. **`Likely` carries through a material rule.** BLD137 needs "likely
   galvanized steel" plus "galvanized steel material is steel material" to
   give "likely steel"; THA-Vampire proves it in 8 s, using the modal
   translation's closure of `Likely` under consequence.
2. **Batch 6's service-life rule works for pipes.** BLD138 and BLD139
   combine the galvanized-pipe bound with decades and with the removal
   rule.
3. **Loading two more SUMO files did not slow the structure tests**: all
   structure tests prove on five provers in under 13 s with engineering.kif
   and HouseholdAppliances.kif in the KB.

## Not done in this batch

- Drain slope, vents and sewer lines; water heaters, boilers and furnaces
  as building parts; registers and dampers.
- Wire gauge and circuit ampacity (14 AWG copper for a 15 A circuit).
- Escalator slope and speed (needs an inclination relation and a speed
  measure).
