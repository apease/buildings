# Batch 17: power and hand saws, cutters, squares, drivers and torches

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, from
`master` after PR 818 was merged), the sixth tools batch of phase 5. Tests:
`tests/Buildings/BLD252` to `BLD282` in sumo, 35 files (31 positive, 4
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `ReciprocatingSaw` | class | `Saw`, `PowerTool` | disjoint from `Jigsaw`, `Chainsaw`, `CircularSaw` and `BandSaw`; cutting moves the blade from one place to another and back; held (`grasps`) while cutting; possibly cuts wood, metal or a `Pipe` |
| `ScrollSaw` | class | `Saw` | disjoint from `BandSaw` and `Jigsaw`; a `Thin` blade moved up and down; a part that is not the blade `supports` the work; likely an `ElectricMotor`; blade possibly taken out |
| `BackSaw` | class | `HandSaw` | disjoint from `CopingSaw` and `Hacksaw`; a `Rigid` part connected to the blade; purpose: cutting wood |
| `Bucksaw` | class | `HandSaw` | disjoint from `BackSaw`, `CopingSaw` and `Hacksaw`; blade connected to a frame, likely `Metal`; purpose: cutting wood |
| `MiterBox` | class | `Holder`, `HandTool` | slots (`hole`) in two walls; purpose: cutting with a `HandSaw` `partlyLocated` in a slot; likely wood, possibly plastic or `Aluminum` |
| `PipeCutter` | class | `CuttingDevice`, `HandTool` | purpose: cutting a `Pipe`; likely a `Wheel`; cutting a pipe with the wheel turns (`Rotating`) the cutter |
| `TileCutter` | class | `CuttingDevice`, `HandTool` | a `Hard` `Wheel`; purpose: a `SurfaceChange` of a `CeramicTile` `earlier` than its `Breaking`; related to `GlassCutter` |
| `SteelSquare` | class | `MeasuringDevice`, `HandTool` | disjoint from `TrySquare`; two `Straight` perpendicular arms of different `length`; purpose: `Measuring` a `Rafter` or `Stairway`; likely steel, possibly aluminum or plastic |
| `CombinationSquare` | class | `MeasuringDevice`, `HandTool` | disjoint from `SteelSquare` and `TrySquare`; a `Steel` `Ruler` and a head connected to it that can possibly move along it (`path`); possibly a `SpiritLevel` |
| `ImpactDriver` | class | `Device` | disjoint from `ImpactWrench`; purpose: turning a `Screw` or `Bolt`; turning includes `Impacting`; possibly a `PowerTool`; a manual one is likely struck by a `Hammer` |
| `RotaryTool` | class | `PowerTool` | "die grinder" is a `termFormat`; disjoint from `AngleGrinder` and `BenchGrinder`; cutting or smoothing turns a part; held while used; likely metal, possibly plastic or wood |
| `BeltSander` | class | `Sander` | an `ElectricMotor`, two wheels and `Sandpaper` touching both; smoothing turns a wheel; likely wood; possibly strips `Paint` |
| `Pulaski` | class | `CuttingDevice`, `HandTool` | disjoint from `Pickaxe`; two blades, one perpendicular to the `Handle` and one not; purposes: `Digging` `Soil`, cutting wood, and digging that `prevents` `Fire` |
| `Blowtorch` | class | `Device` | disjoint from `HeatGun`; a `Container`, likely holding `Fuel`; purpose: `Combustion` that `causes` `Heating`; burning in it uses fuel (`resource`); likely heats metal |
| `Tongs` | class | `HandTool` | two connected parts, likely a `Hinge`; purpose: `Keeping` and moving an object; possibly `Coal` |

Existing SUMO terms reused: `Blade`, `Handle`, `Wheel`, `Hinge`, `Ruler`,
`Container`, `Fuel`, `Fire`, `Soil`, `Stairway`, `Aluminum`, `Steel`,
`Plastic`, `Paint`, `Wood`, `Saw`, `Hammer`, `Screw`, `Digging`,
`Smoothing`, `ElectricMotor` and `powerComponent` (Mid-level-ontology.kif),
`Coal` (Geography.kif), `Straight`, `Thin` and `Hard` (WinogradTerms.kif),
`Bolt`, `HandTool` and `PerpendicularOrientation` (Cars.kif), `Rigid`,
`Keeping`, `Combustion`, `Heating`, `Cutting`, `Impacting`, `Breaking`,
`Motion`, `MotionUpward`, `MotionDownward`, `Rotating`, `Removing`,
`SurfaceChange`, `Measuring`, `Metal`, `hole`, `partlyLocated`, `path`,
`prevents`, `causes`, `resource`, `grasps`, `supports` and `length`
(Merge.kif), `CeramicTile` (BuildingMaterials.kif), `Pipe` and `Rafter`
(BuildingComponents.kif), and from this project `HandSaw`, `CopingSaw`,
`Hacksaw`, `Jigsaw`, `Chainsaw`, `CircularSaw`, `BandSaw`, `MiterSaw`,
`GlassCutter`, `TrySquare`, `SpiritLevel`, `ImpactWrench`, `AngleGrinder`,
`BenchGrinder`, `Sander`, `Sandpaper`, `Axe`, `Adze`, `Mattock`, `Pickaxe`,
`HeatGun` and `PowerTool`. `Coal` is in Geography.kif, already a
dependency of the file, which the tests now load.

**A scroll saw and an impact driver are not always power tools.**
Wikipedia describes pedal-worked scroll saws and manual impact drivers
struck with a hammer, so `ScrollSaw` is a `Saw` that likely has an
`ElectricMotor`, and `ImpactDriver` is a `Device` that is possibly a
`PowerTool`. A `Blowtorch` burns its own fuel and has no motor; it is a
`Device`, not a `PowerTool` or a `HandTool`.

**The die grinder has no article of its own.** Wikipedia's Die grinder
redirects to Rotary tool, which says there is no clear line between the
two names; `RotaryTool` has both as `termFormat`s.

**A Pulaski is not an axe here.** It is also called a fire axe, but its
head has an adze blade as well, as a cutter mattock's does. `Pulaski` is a
`CuttingDevice` and `HandTool` related to `Axe`, `Adze` and `Mattock`, and
disjoint from `Pickaxe`.

**Tongs are not related to pliers in this file.** SUMO's `Pliers` is in
Objects.kif, which `ConstructionTools.kif` does not load, so no axiom links
the two.

**Left out of the axioms, and so out of the documentation:** the foot and
orbital action of a reciprocating saw, the throat depth of a scroll saw,
the tenon, dovetail and sash saws as kinds of backsaw, the 45 and 90
degree angles of miter boxes and squares, the open top and ends of a miter
box, the adjustable jaws of a pipe cutter and the burr it leaves, the
snapping jig of a tile cutter, the body and tongue widths and scales of a
steel square, the protractor and centre finder heads of a combination
square, the spring mechanism and torque of an impact driver, the air
drive of heavy die grinders, the dust bag of a belt sander, trail building
and gardening with a Pulaski, the hand pump and liquid or gas fuels of a
blowtorch, and the heat of what tongs hold.

Sources: the Wikipedia articles Reciprocating saw (revision 1353333653),
Scroll saw (1338214718), Backsaw (1360838538), Bucksaw (1388122159, the
target of Bow saw), Miter box (1361329195), Pipecutter (1263298626, the
target of Pipe cutter), Ceramic tile cutter (1393148419), Steel square
(1391061131), Combination square (1345201480), Impact driver (1368773613),
Rotary tool (1371814399, the target of Die grinder), Belt sander
(1384316843), Pulaski (tool) (1386936253), Blowtorch (1385318356) and
Tongs (1388104239).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 17 (2286
errors and 5782 warnings in both; batch 16 had 2282, before later commits
to master; the messages differ only in their timestamps, and the one in
this file is still the batch 13 `Snow`). `checkdupes.py` finds no
case-insensitive collisions, `checkdefs.py` finds no undefined symbols or
unresolved links, `ruleaudit.py` finds no term without a rule (96 terms in
the file), and `tools/check_links.py` finds no dangling `&%` links.

WordNet: 11 noun synsets remapped in `WordNetMappings30-noun.txt`: scroll
saw (the synset jigsaw, scroll saw, fretsaw, whose gloss is a scroll saw),
backsaw, bucksaw, miter box, pipe cutter, tile cutter, carpenter's square,
blowtorch and tongs to the new terms with `=`, and fire tongs and ice
tongs to `Tongs` with `+`. The synset saber saw, jigsaw, reciprocating saw
stays `Jigsaw=`, as batch 15 mapped it, and the sander synset, whose gloss
describes a belt sander, stays `Sander=`, since it is the only sander
synset. Combination square, impact driver, rotary tool, belt sander and
Pulaski have no synset in WordNet 3.0.

## Test results

Run 20270101-163714 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 16:37 to 17:27, and run 20270101-172910,
17:29 to 17:35, for BLD256, BLD257 and BLD257N after the fix in finding 1.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD252 a reciprocating saw is not a jigsaw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD253 a reciprocating saw moves its blade back and forth | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD254 a person cutting with a reciprocating saw holds it | combined | Theorem | cvc5, THA; see finding 2 |
| BLD255 a scroll saw is not a band saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD256 cutting on a scroll saw moves its thin blade down | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA; see finding 1 |
| BLD257 a scroll saw likely has an electric motor | modality | Theorem | THA |
| BLD257N a scroll saw has an electric motor | negative | not proved | none |
| BLD258 a backsaw is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD259 a backsaw has a rigid part joined to its blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD260 a bucksaw is not a coping saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD261 a bucksaw blade is joined to another part of the saw | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD261N a bucksaw has a metal frame | negative | not proved | none |
| BLD262 a miter box has a slot in a wall | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD263 a miter box is not a power tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD264 cutting a pipe with a pipe cutter turns the cutter | combined | Theorem | embedded, subprocess, E, cvc5, THA |
| BLD265 a tile cutter has a hard wheel | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD266 a steel square is not a try square | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD267 a steel square has two straight arms at a right angle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD268 the two arms of a steel square differ in length | combined | Theorem | cvc5, THA; see finding 3 |
| BLD269 a combination square has a steel ruler | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD269N a combination square has a spirit level | negative | not proved | none |
| BLD270 an impact driver is not an impact wrench | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD271 turning a screw with an impact driver strikes it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD272 a rotary tool is not an angle grinder | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD273 smoothing with a rotary tool turns a part of it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD274 a belt sander has an electric motor and sandpaper | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD275 smoothing with a belt sander turns a wheel | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD276 a Pulaski has a blade at a right angle to its handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD277 a Pulaski is not a pickaxe | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD278 burning in a blowtorch uses up fuel | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD279 a blowtorch is not a heat gun | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD280 the container of a blowtorch likely holds fuel | modality | Theorem | cvc5, THA |
| BLD280N the container of a blowtorch holds fuel | negative | not proved | none |
| BLD281 tongs have two parts joined together | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD282 tongs likely have a hinge | modality | Theorem | THA |

All 31 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 35. SUPr
also proved 25 positive tests and Leo-III 24 (unchecked, since they print
no proof).

## Findings

1. **A `holdsDuring` over a formula still drops a whole rule from the
   first-order problems** (batch 15, finding 1). The first `ScrollSaw`
   cutting rule put the blade's motions and the table that `supports` the
   work in one existential, so BLD256, which asks only for the downward
   motion, was proved by cvc5, SUPr and THA-Vampire, and E reported it
   CounterSatisfiable. The table is now a rule of its own, and BLD256
   proves on all eight provers. The `MiterBox` purpose rule keeps its
   `holdsDuring`, since no test needs it in FOF.
2. **BLD254 is batch 15's BLD212 again.** Its query, that the person
   cutting with a reciprocating saw `grasps` it during the cut, is a
   `holdsDuring` over a formula, so only cvc5, SUPr and THA-Vampire prove
   it. The same goes for the `RotaryTool` grasping rule.
3. **The steel square length rule needs arithmetic.** BLD268 asks that
   the tongue is not 24 inches long when the body is; the rule becomes TFF
   with `$greater` and `LengthMeasure` guards on both lengths. cvc5 proves
   it in 7 s and THA-Vampire in 27 s; the first-order Vampire runs and
   iProver time out, and E, which has no arithmetic, reports it
   CounterSatisfiable.
4. **Modal tests prove only on THA-Vampire and SUPr**, as in earlier
   batches, except BLD280, the likely fuel in a blowtorch's container,
   which cvc5 also proves. No rule in this batch has a `modalAttribute`
   inside an `exists` (batch 16, finding 1); each likely or possible part
   or material is a rule of its own.

## Not done in this batch

- Speed squares (Wikipedia has a Speed square article, revision
  1392444142), bevel gauges and the miter saw's backsaw sense.
- Tenon, dovetail, concrete and radial arm saws.
- Concrete grinders, buffers and grinding wheels as a term.
- Tile nippers and wet tile saws; taping knives.
- Propane torches and oxy-acetylene torches; blacksmith's tongs.
- Spike mauls and hewing hatchets.
