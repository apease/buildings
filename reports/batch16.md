# Batch 16: hatchets, picks, cutters, impact tools and squares

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-ontology`, ontologyportal/sumo PR 818), the fifth
tools batch of phase 5. Tests: `tests/Buildings/BLD226` to `BLD251` in
sumo, 30 files (26 positive, 4 negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Hatchet` | class | `Axe` | disjoint from `SplittingMaul`; a `Blade` and a `HammerHead` |
| `SplittingMaul` | class | `Axe` | a `Blade` and a `Flat` `HammerHead`; purpose: `Breaking` wood; handle likely `Straight`; related to `Sledgehammer` |
| `Pickaxe` | class | `HandTool` | disjoint from `Axe`; head `PerpendicularOrientation` to the handle, likely `Metal`; purposes: `Digging`, and `Breaking` `Rock` |
| `Mattock` | class | `CuttingDevice`, `HandTool` | disjoint from `Adze`; blade across the handle; purposes: `Digging`, and cutting a `PlantRoot`; related to `Pickaxe` |
| `CopingSaw` | class | `HandSaw` | disjoint from `Hacksaw`; a `Thin` `Blade` held by a frame fixed to a `Handle` |
| `HoleSaw` | class | `Saw`, `UnpoweredDevice` | so not a `PowerTool`; purpose: `Drilling` with a `Drill`; likely `Steel` |
| `BoltCutter` | class | `CuttingDevice`, `HandTool` | disjoint from `Snips`; two blades, two handles longer than the blades (`length`) and a `Hinge`; purpose: cutting a `Bolt`, `Chain`, `Lock`, `Rebar` or `Wire` |
| `GlassCutter` | class | `HandTool` | disjoint from `Knife`; purpose: a `SurfaceChange` of glass `earlier` than its `Breaking`; likely a `Steel` `Wheel` |
| `PuttyKnife` | class | `HandTool` | disjoint from `Knife`; a `Flat` blade; purposes: `Smoothing` against window glass, `Putting` `Plaster`, and `Removing`; blade likely `Metal`, possibly `Plastic` |
| `HammerDrill` | class | `Drill`, `PowerTool` | disjoint from `DrillPress`; drilling with it includes `Impacting` the work; purpose: drilling something `Hard`; possibly concrete, brick or stone |
| `ImpactWrench` | class | `Wrench`, `PowerTool` | purpose: turning a `Bolt` or `MechanicalNut`; turning with it includes a rotating part and `Impacting` by that part |
| `ColdChisel` | class | `Chisel` | `Steel` blade; purpose: cutting metal; cutting with it is likely struck by a `Hammer` |
| `HeatGun` | class | `PowerTool` | disjoint from `HairDryer`; a `Handle`; purpose: `Heating` an object with `Air` moved from the gun to it; possibly strips `Paint` |
| `LaserLevel` | class | `MeasuringDevice` | disjoint from `SpiritLevel`; purposes: `RadiatingLight`, and knowing whether an object is `LevelShape`; possibly on a `Tripod` |
| `TrySquare` | class | `MeasuringDevice`, `HandTool` | two `Straight` parts at `PerpendicularOrientation`, likely wood or steel; purpose: knowing whether two parts of a piece of wood are perpendicular |

Existing SUMO terms reused: `Blade`, `Handle`, `Wheel`, `Hinge`, `Lock`,
`Wire`, `Rock`, `PlantRoot`, `Glass`, `Window`, `Steel`, `Plastic`,
`Paint`, `Tripod`, `Drill`, `Drilling`, `Digging`, `Saw`, `Hammer`,
`Knife`, `Smoothing`, `HairDryer`, `Flat` and `LevelShape` (Mid-level-
ontology.kif), `Straight`, `Thin` and `Hard` (WinogradTerms.kif), `Wrench`,
`Bolt`, `MechanicalNut`, `Chain`, `HandTool`, `UnpoweredDevice` and
`PerpendicularOrientation` (Cars.kif), `Breaking`, `Cutting`, `Impacting`,
`Heating`, `Motion`, `Rotating`, `Removing`, `Putting`, `SurfaceChange`,
`Measuring`, `RadiatingLight`, `Air`, `Metal`, `earlier` and `length`
(Merge.kif), `Plaster`, `Rebar`, `Concrete` and `Brick`
(BuildingMaterials.kif), and from this project `Axe`, `Adze`, `HammerHead`,
`Sledgehammer`, `HandSaw`, `Hacksaw`, `Snips`, `Chisel`, `Trowel`,
`PowerTool`, `DrillPress`, `Jackhammer` and `SpiritLevel`. SUMO already had
`CaulkingGun` (batch 13), so it was not in this batch.

**Hatchets and splitting mauls are axes with a hammer side.** Both get a
`Blade` and a `HammerHead`; the maul's hammer face is `Flat`, like a
`Sledgehammer`'s, and its purpose is splitting (`Breaking`) wood. The two
are disjoint. Wikipedia separates hatchets from hand axes, so "hand axe" is
not a `termFormat` of `Hatchet`. Batch 15 gave `Sledgehammer` the
`termFormat` "maul"; the splitting maul has its own term.

**A pickaxe is not an axe, and a mattock is not an adze.** WordNet puts
mattock under pick, but Wikipedia describes it as a tool like a pickaxe
whose head has an adze blade. `Mattock` is related to `Pickaxe` and
disjoint from `Adze`; `Pickaxe` is disjoint from `Axe`.

**A hole saw has no power source of its own.** It is a `Saw` and an
`UnpoweredDevice` that a `Drill` turns, so it is not a `PowerTool`. It is
not a `HandTool` either.

**The cold chisel follows Wikipedia, not WordNet.** WordNet's gloss says a
cold chisel cuts stone or bricks; the Chisel article (the target of the
Cold chisel redirect) says it cuts metal. `ColdChisel` has the purpose of
cutting `Metal`, and the synset is mapped `ColdChisel=`, since both name
the same tool.

**A laser level is not a spirit level,** although both show whether a
surface is level. `LaserLevel` has the `SpiritLevel` purpose rule and a
`RadiatingLight` purpose; SUMO's `Laser` (engineering.kif) was not used, so
that the file does not depend on engineering.kif.

**Left out of the axioms, and so out of the documentation:** the one-handed
use and short handle of a hatchet, the maul's head mass (2.7 to 3.6 kg) and
levering, the curved or pointed pick head, the coping saw's curved cuts and
the tension in its blade, the ring shape and pilot bit of a hole saw, the
bolt cutter's compound hinges and cutting force, the 90 degree angle of a
try square as a number, the heat gun's temperatures, and the compressed air
that usually powers an impact wrench.

Sources: the Wikipedia articles Hatchet (revision 1393301278), Splitting
maul (1393676555), Pickaxe (1390290735), Mattock (1383639039), Coping saw
(1376247121), Hole saw (1381039296), Bolt cutter (1358665640), Glass cutter
(1346279506), Putty knife (1305555642), Hammer drill (1388745466), Impact
wrench (1389191861), Chisel (1390781230, section Cold chisel), Heat gun
(1327346358), Laser level (1379826539) and Try square (1376482623).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 16 (2282
errors and 5782 warnings in both; the messages differ only in their
timestamps). Batch 16 is the first to use `Hard`, `Thin` and `Straight`
from WinogradTerms.kif (already a dependency, for `Paintbrush`), so its
tests load that file. `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols or unresolved links,
`ruleaudit.py` finds no term without a rule (81 terms in the file), and
`tools/check_links.py` finds no dangling `&%` links.

WordNet: 12 noun synsets remapped in `WordNetMappings30-noun.txt`: hatchet,
pick, mattock, coping saw, bolt cutter, glass cutter, putty knife, cold
chisel and try square to the new terms with `=`, and broad hatchet, claw
hatchet and half hatchet to `Hatchet` with `+`. Splitting maul, hole saw,
hammer drill, impact wrench, heat gun and laser level have no synset in
WordNet 3.0.

## Test results

Run 20270101-131403 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 13:14 to 13:50, and run 20270101-140815,
14:08 to 14:21, for BLD231, BLD247 and BLD251 and their controls after the
fixes in findings 1 and 3.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD226 a hatchet is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD227 a hatchet has a hammer head | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD228 a hatchet is not a splitting maul | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD229 a splitting maul has a flat hammer face | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD230 a pickaxe is not an axe | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD231 a pickaxe head is across its handle | structure | Theorem | embedded, subprocess, E, iProver, THA; see finding 1 |
| BLD231N a pickaxe has a metal part | negative | not proved | none |
| BLD232 a mattock is not an adze | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD233 a mattock blade is across its handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD234 a coping saw is not a hacksaw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD235 a coping saw has a thin blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD236 a hole saw is not a power tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD237 a bolt cutter has a hinge | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD238 a bolt cutter is not snips | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD239 a glass cutter is not a knife | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD240 a putty knife has a flat blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD240N a putty knife has a metal blade | negative | not proved | none |
| BLD241 a hammer drill is a self-powered device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD242 drilling a brick with a hammer drill strikes it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD243 a hammer drill is not a drill press | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD244 turning a bolt with an impact wrench includes a blow | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD245 an impact wrench is not a hand tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD246 a cold chisel has a steel blade | structure | Theorem | THA; see finding 2 |
| BLD247 cutting with a cold chisel is likely hammered | modality | Theorem | cvc5, THA; see finding 3 |
| BLD247N cutting with a cold chisel is hammered | negative | not proved | none |
| BLD248 a heat gun is not a hair dryer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD249 a laser level is not a spirit level | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD250 a laser level can possibly be fixed to a tripod | modality | Theorem | THA |
| BLD251 the parts of a try square are at a right angle | structure | Theorem | embedded, subprocess, E, iProver, THA; see finding 1 |
| BLD251N a try square has a steel part | negative | not proved | none |

All 26 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 30. SUPr
also proved every positive test except BLD246, and Leo-III every one except
BLD246 and BLD247 (both unchecked, since they print no proof).

## Findings

1. **A rule with `modalAttribute` inside an `exists` is left out of the
   first-order problems**, like batch 15's rules with `holdsDuring` over a
   formula. The first drafts of the `Pickaxe` and `TrySquare` structure
   rules had the likely material of the head or blade inside the
   existential; with it, BLD231 and BLD251 were proved only by SUPr,
   Leo-III and THA-Vampire, and the FOF problem written with
   `sumo test -k` had no `Pickaxe` or `TrySquare` rule. Each likely
   material is now a rule of its own, conditioned on the parts, and both
   tests prove on the first-order provers. The batch 14 `AdjustableWrench`
   rule and the batch 15 `ChalkLine` rule have the same pattern and are
   still dropped from FOF; they were left as they are.
2. **BLD246 hits the guarded domain axiom issue**, as batch 15's BLD223
   did. In the FOF problem the `ColdChisel` blade rule gets the guard
   `(instance ?B CorpuscularObject)` from the domain of `material`, and a
   `Blade` is a `CuttingDevice`, which nothing makes a `CorpuscularObject`.
   E reports CounterSatisfiable; THA-Vampire proves it. The test is left as
   it is, so that it shows when sigma-rs `issue-guarded-domain-axioms.md` is
   fixed.
3. **THA-Vampire did not prove BLD247 while its query was weaker than the
   rule.** The first query dropped the `patient` conjunct of the
   `ColdChisel` rule's consequent, which under `Likely` needs the modal
   operator to be monotone; no prover proved it in 120 s. With the query
   matching the consequent, cvc5 proves it in 2 s and THA-Vampire in 20 s.
   BLD247N was changed the same way.
4. **`sumo test` run by hand resolves a test's `(file F)` lines against
   `~/.sigmakee/KBs`**, not the working sumo checkout, unless each file is
   given with `-f`; tq-batch passes them. A first look at BLD246 by hand
   used the batch 15 copy of `ConstructionTools.kif` there and seemed to
   show the `ColdChisel` axioms missing from the selection.

## Not done in this batch

- Spike mauls, hewing hatchets and the Pulaski.
- Reciprocating, scroll, back, bow, concrete and radial arm saws, and the
  miter box.
- Die grinders, concrete grinders and buffers; grinding wheels as a term.
- Pipe cutters and ceramic tile cutters (Wikipedia has a Ceramic tile
  cutter article, revision 1393148419), and taping knives.
- Combination, speed and carpenter's squares.
- Impact drivers, and the socket sizes of impact wrenches.
