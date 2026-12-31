# Batch 12: hammers, saws, power tools, levels and scaffolds

Date: 2026-12-31. File: `ConstructionTools.kif` (new; the first tools
batch, phase 5). Tests: `tests/Buildings/BLD144` to `BLD161`, 22 files (18
positive, 4 negative controls). The tests also load Cars.kif, which
defines `HandTool` and `UnpoweredDevice`.

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Hammer` | class (extended) | `HandTool` | has a `HammerHead` connected to a `Handle`; the head is likely `Steel` |
| `HammerHead` | class | `EngineeringComponent`, `CorpuscularObject` | the pattern of `ShovelHead` (Objects.kif) |
| `ClawHammer` | class | `Hammer` | purpose: removing a `Nail` from wood; head `weight` 7 to 32 `OunceMass`, compared in any unit |
| `Mallet` | class | `HandTool` | purpose: impelling an object without changing its shape; head likely `Rubber` or `Wood`; related to `Hammer` |
| `Chisel` | class | `CuttingDevice`, `HandTool` | a `Blade`; purpose: cutting a `Rigid` object; possibly wood, stone or metal; possibly driven by a hammer or mallet |
| `HandSaw` | class | `Saw`, `HandTool` | purpose: cutting wood |
| `Hacksaw` | class | `Saw` | a `Blade`; purpose: cutting metal; not under `HandTool`, since power hacksaws exist |
| `PowerTool` | class | `SelfPoweredDevice` | disjoint from `UnpoweredDevice` and `AnimalPoweredDevice`; likely an `ElectricMotor`, possibly an `InternalCombustionEngine` |
| `CircularSaw` | class | `Saw`, `PowerTool` | a cut has a `Rotating` blade; possibly wood, masonry, plastic or metal |
| `Trowel` | class | `HandTool` | purpose: digging, putting or smoothing; in constructing, likely of `MasonryMortar`, `Plaster` or `Concrete` |
| `SpiritLevel` | class | `MeasuringDevice`, `HandTool` | a vial of `Liquid` with `Air`; purpose: the user knows whether a surface has `LevelShape` |
| `TapeMeasure` | class | `MeasuringDevice`, `HandTool` | `Pliable`, so not a `Ruler` (`Rigid`); purpose: measuring a `LengthMeasure`; likely fabric, plastic or metal, and metal ones likely steel |
| `Crowbar` | class | `HandTool` | `Metal`; purpose: `Separating`, in which it is the `lever` of a `Rotating`; possibly removes nails |
| `Wheelbarrow` | class | `LandVehicle`, `UnpoweredVehicle`, `CargoVehicle`, `Container` | two handles; likely exactly one `Wheel`; purpose: a `Human` transports what it contains |
| `Sawhorse` | class | `Holder` | purpose: supports a `Plank` during a cut with a `Saw`; two of them possibly make a scaffold |
| `Scaffold` | class | `StationaryArtifact` | purpose: supports a `Human` constructing, maintaining or repairing; not part of what it helps build; likely unconnected from it some time after |
| `ScaffoldStandard` | class | `StructuralMember` | the upright; purpose: part of a scaffold |
| `ScaffoldLedger` | class | `StructuralMember` | in a scaffold, connected to two distinct standards; disjoint from `ScaffoldStandard` |
| `maximumScaffoldBayLength` | relation | | `Policy`, `LengthMeasure`; a scaffold with two standards joined by a ledger farther apart than the maximum, compared in any unit, does not `conforms` |

Existing SUMO terms reused: `Hammer`, `Saw`, `Blade`, `Handle`, `Wheel`,
`Ruler`, `Nail`, `CuttingDevice`, `MeasuringDevice`, `Holder`, `Container`,
`ElectricMotor`, `SelfPoweredDevice`, `AnimalPoweredDevice`, `LevelShape`,
`OunceMass` (Mid-level-ontology.kif), `HandTool` and `UnpoweredDevice`
(Cars.kif), `UnpoweredVehicle` and `CargoVehicle` (Transportation.kif),
`Pliable`, `Rigid`, `supports` and `weight` (Merge.kif), and
`StructuralMember`, `Plank`, `MasonryMortar`, `Plaster` and `Concrete` from
this project. SUMO's `Ounce` is a unit of volume, so head weights use
`OunceMass`.

**Mallet is not a Hammer.** SUMO's `Hammer` has the purpose of driving
nails, which a rubber mallet does not have, so `Mallet` is a sibling
`HandTool` related to `Hammer` rather than a subclass of it.

**PowerTool is a SelfPoweredDevice.** The plan called for a sibling of
`UnpoweredDevice`; Mid-level's `SelfPoweredDevice` (a device with an
on-board power source) is that class, so `PowerTool` goes under it, with
the disjointness from `UnpoweredDevice` stated.

**`Likely` must not wrap a class membership of a fixed object.** The modal
translation treats `instance` as rigid (true in every world or in none),
while `material`, `part` and `powerComponent` take a world argument. A
first draft said a hacksaw is likely a `HandTool`; THA-Vampire then proved
the negative control that a hacksaw is a hand tool, because `Likely` of a
proposition false in every world is inconsistent with the rules for
`Likely`, so the rule collapsed to plain fact. A second draft said a
hacksaw likely has no `powerComponent`, and THA-Vampire proved that it has
none: Mid-level-ontology.kif makes any `Device` with a `powerComponent` a
`SelfPoweredDevice` (line 2493), which has a `powerComponent` in every
world (line 3592), so `powerComponent` on a device is rigid too. The rule
was dropped, with the claim in the documentation that most hacksaws are
hand tools. SUMO itself has four such rules (two in Mid-level-ontology.kif,
two in Objects.kif, among them the `Shovel` material rule), which collapse
the same way. The trowel rule had the same flaw (likely
an instance of mortar, plaster or concrete) and now uses `material`; it
also named SUMO's `Mortar`, a weapon, which batch 2 had already set apart
from `MasonryMortar`. A first draft also left out `CargoVehicle`, the
parent WordNet gives wheelbarrow.

**The scaffold bay limit is a Policy, not a BuildingCode.** The 2.1 m bay
in the Scaffolding article comes from a scaffolding guidance document, not
a building code, so the relation's first argument is any `Policy`.

Sources: the Wikipedia articles Hammer (revision 1394049415), Claw hammer
(1390005421), Mallet (1390076906), Chisel (1390781230), Hand saw
(1389865491), Hacksaw (1300376518), Power tool (1373855617), Circular saw
(1381143804), Trowel (1368361170), Spirit level (1383493815), Tape measure
(1391814074), Crowbar (1390919984), Wheelbarrow (1392096749), Sawhorse
(1377163706) and Scaffolding (1384653288).

Validation: on a small KB of the files the three depend on (now with
Cars.kif), `sumo validate` reports nothing located in any of them; adding
`ConstructionTools.kif` raises the warning total by one and the warning is
not printed, as in batches 9 and 10. Every `&%` link resolves and the files
are ASCII. Cut from the documentation, since no axiom states them: plumb
(SUMO's `Vertical` is relative position, not alignment with gravity), the
chisel's wedge-shaped edge, the hacksaw's C-shaped frame and tension, the
tape measure's markings (16 in stud spacing), the mallet's large head,
scaffolds carrying materials, and the standard bearing the load to the
ground. The `BuildingComponents.kif` header had one line over 80 columns
from batch 11; it is rewrapped.

WordNet (`WordNetMappings.patch`, 89 changes in all): carpenter's level
`&%SpiritLevel+`, chisel `&%Chisel=`, circular saw `&%CircularSaw=`, claw
hammer (was `Hammer+`) `&%ClawHammer=`, crowbar (was `Lever+`, which SUMO
does not define) `&%Crowbar=`, hacksaw `&%Hacksaw=`, hammerhead
`&%HammerHead=`, handsaw `&%HandSaw=`, level `&%SpiritLevel=`, mallet (was
`Hammer+`) `&%Mallet=`, power tool `&%PowerTool=`, sawhorse `&%Sawhorse=`,
scaffold and scaffolding `&%Scaffold=`, tape measure `&%TapeMeasure=`,
trowel `&%Trowel=` and wheelbarrow (was `CargoVehicle+`) `&%Wheelbarrow=`.

## Test results

Run 20261231-064652 over all eight provers, Sigma-rs's SInE selection,
after the fixes above (a first run, 20261231-054302, found them); BLD145N
rerun (20261231-075118) after the hacksaw rule was dropped.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD144 a claw hammer has no engine | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD145 no circular saw is a hand tool | disjointness | Theorem | none (SUPr, unchecked); see finding 1 |
| BLD145N a hacksaw is a power tool | negative | not proved | none |
| BLD146 a hammer has a head fixed to a handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD147 a claw hammer head is likely steel | modality | Theorem | subprocess, cvc5, THA |
| BLD148 a 1.2 kg head is not a claw hammer's | combined | Theorem | none; see finding 2 |
| BLD148N a 0.5 kg head rules out a claw hammer | negative | not proved | none |
| BLD149 a 2.5 lb head is not a claw hammer's | units | Theorem | subprocess (117 s), THA |
| BLD150 a tape measure is not a ruler | disjointness | Theorem | THA |
| BLD151 a wheelbarrow has two handles | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD152 a wheelbarrow likely has no two wheels | modality | Theorem | THA |
| BLD152N a wheelbarrow has no two wheels | negative | not proved | none |
| BLD153 a scaffold is not part of the house it builds | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD154 a scaffold is likely unattached later | time | Theorem | none (SUPr, unchecked); see finding 1 |
| BLD155 a 2.5 m bay breaks a 2.1 m maximum | norms | Theorem | THA |
| BLD156 a 9 ft bay breaks a 2.1 m maximum | combined | Theorem | THA |
| BLD156N a 6 ft bay breaks it | negative | not proved | none |
| BLD157 a scaffold ledger joins two standards | structure | Theorem | embedded, subprocess, cvc5, iProver, THA |
| BLD158 a circular saw likely has an electric motor | modality | Theorem | THA |
| BLD159 a chisel cut may be driven by a hand tool | modality | Theorem | cvc5, THA |
| BLD160 prying with a crowbar turns it as a lever | structure | Theorem | all eight (SUPr and Leo-III unchecked) |
| BLD161 a circular saw cut turns a blade | structure | Theorem | all eight (SUPr and Leo-III unchecked) |

15 of the 18 positive tests have a proof that uses the negated conjecture;
no negative control was proved in the final runs; tq-batch found no proof
without the conjecture. THA-Vampire agrees with the expected answer on 19
of 22. The first run's BLD152N asked whether a wheelbarrow has a wheel,
which every prover proved from Mid-level's rule that every `LandVehicle`
has one; the control now asks for exactly one wheel.

## Findings

1. **tq-batch's axiom selection drops facts that BLD145 and BLD154 need.**
   tq-batch runs `sumo` with `SIGMA_PINNED_OWNERSHIP_DISABLE=1`. With it,
   the SInE selection for BLD145 has 812 axioms and leaves out
   `(disjoint PowerTool UnpoweredDevice)`; without it, the selection has
   1394 axioms and subprocess Vampire proves BLD145 in 0.8 s. BLD154 proves
   on THA-Vampire in 22 s without the setting and times out with it. This
   is a Sigma-rs selection issue, not an ontology one.
2. **Two unit conversions in a row are too many.** BLD149 (pounds against
   ounces, one conversion) proves on subprocess Vampire and THA-Vampire;
   BLD148 (kilograms against ounces, through pounds and grams) times out
   on every prover, also without the selection setting (240 s on
   THA-Vampire). `OunceMass` converts only to `PoundMass`, so a metric
   weight needs the second step.
3. **Contrary attributes give class disjointness.** BLD150 derives that a
   tape measure is not a ruler from `Pliable` and `Rigid` being contrary,
   with no `disjoint` statement; it proves on THA-Vampire only.
4. **`Likely` must not wrap rigid facts** (see the terms section): the
   first draft's hacksaw rule made a negative control provable twice.
   Every `modalAttribute` in the three files was checked; none other wraps
   a class membership of a free variable.

## Not done in this batch

- Nail guns, paint brushes and rollers, sandpaper, caulking guns and caulk.
- Construction equipment: concrete mixers, excavators, bulldozers.
- Protective equipment: hard hats and safety goggles.
- Sledgehammers and ball-peen hammers; hacksaw blade lengths (10 to 12 in)
  and circular saw blade diameters; wheelbarrow capacity (up to 160 L dry);
  scaffold lift height (2 m) and board transom spacing.
