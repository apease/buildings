# Batch 21: electrical, plumbing and fastening tools

Date: 2027-01-02. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, with
batches 17 to 20), the tenth tools batch of phase 5. Tests:
`tests/Buildings/BLD370` to `BLD405` in sumo, 36 files (34 positive, 2
negative controls; BLD378, BLD378N, BLD393 and BLD393N were dropped, see
finding 1).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `WireStripper` | class | `CuttingDevice`, `HandTool` | disjoint from `Snips`; two `Metal` blades; purpose: `Cutting` the insulation that `covers` a `Wire`, not the wire; the cut insulation is likely then pulled off (`Removing`, `origin` the wire) |
| `WireCutter` | class | `CuttingDevice`, `HandTool` | diagonal pliers; disjoint from `Snips` and `WireStripper`; two `Steel` jaws joined together; purpose: `Cutting` a `Wire`; likely a `Handle` covered with `Plastic` |
| `CrimpingTool` | class | `Device` | disjoint from `WireStripper` and `WireCutter`; purpose: `Attaching` a terminal to a `Wire`; the attaching has a `ShapeChange` of a joined part as a subprocess, and is not `Soldering` |
| `VoltageTester` | class | `Device` | a test light: a `LightBulb` connected to a `Wire`; purpose: `Discovering` `Electricity`; touching a live wire makes the bulb `RadiatingLight` |
| `StudFinder` | class | `Device` | purpose: `Discovering` a `WallStud` behind `GypsumBoard`; has a `Magnet` or is an `ElectricDevice`; a magnetic one finds the `Nail`s or `Screw`s |
| `ConduitBender` | class | `Device` | purpose: `Bending` a `Pipe` used as electrical conduit; a part of it touches the pipe; the pipe is likely `Metal` |
| `ExtensionCord` | class | `Artifact`, `CorpuscularObject` | a `Plug` and an `ElectricalOutlet` connected by a `Wire`; `Pliable`; each wire is covered by a `Plastic` part; purpose: carrying `Electricity` from another outlet to an `ElectricDevice` |
| `PipeWrench` | class | `AdjustableWrench` | two `Hard` `Steel` jaws; purpose: `Rotating` a `Pipe`; "Stillson wrench" |
| `BasinWrench` | class | `Wrench`, `HandTool` | disjoint from `PipeWrench`; a `Handle` across its shaft (`PerpendicularOrientation`); purpose: `Rotating` a `MechanicalNut` connected to a `Sink` |
| `SocketWrench` | class | `Wrench`, `HandTool` | disjoint from `AdjustableWrench`; a socket part with a `Hollow`; purpose: `Rotating` a nut or `Bolt`; related to `NutDriver` and `Ratchet` |
| `DrainSnake` | class | `Device` | a `Pliable` `Wire` and a `Handle`; purpose: `Removing` a clog from a `Drain` or `Pipe`; the removing has a `Rotating` of the wire; related to `FishTape` |
| `Staple` | class | `AttachingDevice`, `CorpuscularObject` | disjoint from `Nail` and `Screw`; two prongs connected to a crown; likely `Metal` |
| `StapleGun` | class | `Device` | disjoint from `NailGun`; purpose: `Inserting` a `Staple`; inserting one `causes` an `Attaching` with it as instrument |
| `HotGlueGun` | class | `ElectricDevice` | disjoint from `CaulkingGun` and `HeatGun`; purpose: `Melting` `Glue`; the melting is caused by its `Heating` of the glue |
| `CuttingTorch` | class | `Device` | disjoint from `Blowtorch`; its `Combustion` uses `Oxygen` and a `Fuel` (`resource`); purpose: `Cutting` a `Metal` object; the cutting heats the metal and then burns it; likely two `Hose`s |

Existing SUMO terms reused: `Wire`, `Plastic`, `Steel`, `Handle`,
`Glue`, `Soldering`, `Screwdriver`, `Electricity`, `ElectricDevice`,
`ElectricalOutlet`, `Plug`, `Rotating`, `Fuel`, `Oxygen`, `Nail` and
`Screw` (Mid-level-ontology.kif), `Cutting`, `Bending`, `ShapeChange`,
`Attaching`, `Removing`, `Inserting`, `Melting`, `Heating`,
`Combustion`, `Discovering`, `RadiatingLight`, `AttachingDevice`,
`CuttingDevice`, `Pliable`, `Hollow`, `Metal`, `Air`, `Motion`,
`covers`, `origin`, `destination`, `path`, `resource` and
`meetsSpatially` (Merge.kif), `Ratchet`, `LightBulb`, `Magnet`, `Hose`,
`Wrench`, `HandTool`, `MechanicalNut`, `Bolt` and
`PerpendicularOrientation` (Cars.kif), `Drain` and `Hard`
(WinogradTerms.kif), `GypsumBoard` (BuildingMaterials.kif), `Pipe`,
`Sink`, `WallStud` and `ElectricalWiring` (BuildingComponents.kif), and
from this project `Snips`, `AdjustableWrench`, `NutDriver`, `FishTape`,
`NailGun`, `CaulkingGun`, `HeatGun` and `Blowtorch`.

**Wire cutters are not `Pliers`.** SUMO's `Pliers` is in Objects.kif,
which this project does not load (batch 17 dropped a Tongs-Pliers axiom
for the same reason), so `WireCutter` is a `CuttingDevice` and
`HandTool`, with "diagonal pliers" as a `termFormat`. "Snips" stays with
batch 15's tin snips, although the article notes that in the UK
diagonal pliers are also called snips.

**A stud finder and a crimping tool are not `HandTool`s.** In Cars.kif a
`HandTool` is an `UnpoweredDevice`, and there are electronic stud finders
and powered crimping tools. `StudFinder` says it has a `Magnet` or is an
`ElectricDevice`, and `CrimpingTool` is a plain `Device`.

**A voltage tester is not a meter.** ElectricalEngineering.kif has
`Voltmeter` and `Multimeter`, and the article contrasts the test light
with a multimeter, so `VoltageTester` is a plain `Device` whose purpose
is `Discovering` electricity, not `Measuring` it. ElectricalEngineering.kif
is not loaded.

**`Staple` is defined here.** No loaded SUMO file had a staple, and
`StapleGun` needs one. It is an `AttachingDevice`, disjoint from `Nail`,
like batch 13's `Caulk` and `Sealant`, which are also in this file.

**A pipe wrench is an adjustable wrench, a socket wrench is not.** The
article calls the Stillson wrench an adjustable wrench, so `PipeWrench`
is an `AdjustableWrench`, and so it inherits the disjointness from
`LugWrench` and `HexKey`. `SocketWrench` is disjoint from
`AdjustableWrench` and related to Cars.kif's `Ratchet`, which the article
calls its most common form; it is not a subclass of `Ratchet`, because
sockets are also driven by breaker bars and impact wrenches.

**The conduit bender source is Electrical conduit.** The inventory row
pointed there; "Conduit bender" is not an article, and "Tube bending"
covers industrial bending machines. The article says benders are made for
metal, rigid and PVC conduit, so the pipe is only likely `Metal`.

**The "plumber wrench" row is left open.** The Pipe wrench article
describes it as a different wrench with compound leverage, not a
`PipeWrench`. The "pipe wrench" row, which batch 14 had made an alias of
`AdjustableWrench`, now points to `PipeWrench`, and the "line tester" row
is an alias of `VoltageTester` (both rows cite the Test light article).

**Left out of the axioms, and so out of the documentation:** the
compound automatic and thermal wire strippers, the V-shaped edges and
tempered jaws of diagonal pliers, hand and powered crimping tools, their
ratchets and the kinds of crimp terminal, the screwdriver form of test
lights, non-contact testers and the statiscope, the capacitive, radar
and imaging stud finders, the bend angles and conduit sizes of benders,
extension reels and the safety features of extension cords, the handle
lengths of pipe wrenches, the spring-loaded jaw of a basin wrench,
interchangeable sockets, socket sizes and drives and the ratcheting
socket wrench, closet augers and powered drain snakes, the manual,
electric and pneumatic staple guns, hammer tackers, the glue temperature
and setting time of hot-melt adhesive, and the gas cylinders, flame
temperatures and welding use of oxy-fuel torches.

Sources: the Wikipedia articles Wire stripper (revision 1345322102),
Diagonal pliers (1368207628, the target of Wire cutter), Crimp (joining)
(1393529777), Test light (1375618379), Stud finder (1389775407),
Electrical conduit (1392352288, section Conduit bender), Extension cord
(1389912860), Pipe wrench (1333346619), Basin wrench (1316895419), Socket
wrench (1391649102), Plumber's snake (1291961693), Staple (fastener)
(1391449698), Staple gun (1145144961), Hot-melt adhesive (1391887239) and
Oxy-fuel welding and cutting (1386465054).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 21 (2286
errors and 5782 warnings in both; the messages differ only in their
timestamps). `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols or unresolved links,
`ruleaudit.py` finds no term without a rule (155 terms in the file), and
`tools/check_links.py` finds no dangling `&%` links.

WordNet: 11 noun synsets remapped in `WordNetMappings30-noun.txt` to the
new terms with `=`: wire stripper, wire cutter, stud finder (was
`Metal+`), extension cord (was `PowerCable+`), pipe wrench (was
`AdjustableWrench+`, from batch 14), plumber's snake, socket wrench,
staple gun, oxyacetylene torch, and both staple senses (the paper
fastener and the U-shaped wire nail). Crimping tool, voltage tester,
conduit bender, basin wrench and hot glue gun have no synset in WordNet
3.0.

## Test results

Run 20270102-035843 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 03:58 to 04:59, on the 40 files first
written. The table leaves out the four dropped in finding 1.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD370 a wire stripper is not a pair of snips | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD371 a wire stripper has a metal blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD372 insulation cut by a wire stripper is likely pulled off the wire | modality | Theorem | cvc5, THA |
| BLD372N insulation cut by a wire stripper is removed | negative | not proved | none |
| BLD373 a wire cutter is not a wire stripper | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD374 a wire cutter has two steel jaws joined together | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD375 a wire cutter likely has an insulated handle | modality | Theorem | THA |
| BLD376 crimping with a crimping tool changes the shape of a joined part | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD377 crimping with a crimping tool is not soldering | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD379 a voltage tester has a light bulb joined to a wire | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD380 a voltage tester touching a live wire lights its bulb | combined | Theorem | embedded, subprocess, E, cvc5, THA |
| BLD381 a stud finder that is not electric has a magnet | combined | Theorem | embedded, subprocess, E, iProver, THA |
| BLD382 a stud finder with no magnet is electric | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD382N a stud finder is electric | negative | not proved | none |
| BLD383 bending a pipe with a conduit bender touches it with a part | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD384 an extension cord has a plug and a socket joined by a wire | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD385 an extension cord is flexible | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD386 a wire in an extension cord is covered by a part of the cord | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD387 a pipe wrench is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD388 a pipe wrench has two hard steel jaws | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD389 a basin wrench is not a pipe wrench | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD390 a basin wrench has a handle across its shaft | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD391 a socket wrench is not an adjustable wrench | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD392 a socket wrench has a hollow socket | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD394 a drain snake has a flexible wire | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD395 clearing a drain with a drain snake turns its wire | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD396 a staple is not a nail | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD397 a staple has two prongs joined to a crown | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD398 a staple is likely metal | modality | Theorem | subprocess, THA |
| BLD399 driving a staple with a staple gun fastens something with it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD400 a staple gun is not a nail gun | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD401 a hot glue gun melts glue by heating it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD402 a hot glue gun is not a heat gun | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD403 the flame of a cutting torch burns oxygen | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD404 a cutting torch heats steel before burning it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD405 a cutting torch is not a blowtorch | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |

All 34 positive tests have a proof that uses the negated conjecture, and
THA-Vampire agrees with the expected answer on all 36 files. Neither
negative control was proved, and tq-batch found no proof without the
conjecture. SUPr also proved 28 positive tests and Leo-III 26 (unchecked,
since they print no proof).

Run 20270102-085448, 08:54 to 09:03, tested the rewritten `ImpactDriver`
and `EarthAuger` rules of finding 1.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD406 an impact driver possibly has an electric motor | modality | Theorem | THA |
| BLD406N an impact driver is a power tool | negative | not proved | none |
| BLD407 an earth auger possibly has an engine or a motor | modality | Theorem | THA |
| BLD407N an earth auger is a power tool | negative | not proved | none |

THA proved BLD406 in 16.7 s and BLD407 in 12.5 s, using the conjecture.
SUPr proved both and Leo-III proved BLD406 (unchecked). E found BLD406N
counter-satisfiable.

## Findings

1. **In THA's modal translation `instance` is rigid, so a `Likely` or
   `Possibility` of a bare `instance` is the same as the fact.** The
   first version of this batch had four such rules: a crimping tool is
   likely a `HandTool`, a voltage tester possibly a `Screwdriver`, a
   socket wrench likely a `Ratchet`, and a staple gun possibly an
   `ElectricDevice`. THA-Vampire proved the negative controls BLD378N (a
   crimping tool is a hand tool) and BLD393N (a socket wrench is a
   ratchet) in 12 to 17 s with the conjecture. In the THF problem
   `instance` takes no world argument, while `material`, `part` and
   `attribute` do; a world-independent proposition holds in every world
   or in none, and the `Likely` axioms (closed upward, and not likely
   both a proposition and its negation) rule out "likely" of the empty
   set, so "likely P" gives P. The four rules and the sentences of the
   documentation that they covered were removed, with their tests
   (BLD378, BLD378N, BLD393, BLD393N). The numbers are left unused, so
   that the logs of the run still match the test names. Two older rules
   in the same PR had the same form: batch 17's `ImpactDriver` and
   batch 18's `EarthAuger` were each possibly a `PowerTool`. They now
   say that each possibly has an `ElectricMotor` (or, for the auger, an
   `Engine`) as its `powerComponent`, which depends on the world, and
   the documentation says the same. BLD406 and BLD407 test the new
   rules, and the controls BLD406N and BLD407N, that each is a
   `PowerTool`, are not proved.
2. **The two remaining modal tests with `material` behave as intended.**
   BLD398 (a staple is likely metal) proves on THA in 6 s, and BLD375 (a
   wire cutter likely has a handle covered with plastic) in 20 s, since
   `material` does depend on the world. BLD372 (cut insulation is likely
   pulled off) proves on THA only near its limit (119.6 s), and on cvc5
   in 4.5 s.
3. **`StudFinder`'s disjunction works in both directions.** BLD381 and
   BLD382 get the magnet from "not electric" and "electric" from "no
   magnet", and the control BLD382N, that any stud finder is electric,
   is not proved.

## Not done in this batch

- Multimeters, voltmeters and other meters, which would mean loading
  ElectricalEngineering.kif.
- The plumber wrench, tubing cutters, propane torches and pipe threaders.
- Pliers of other kinds (needle-nose, tongue-and-groove, locking), which
  need Objects.kif's `Pliers`.
- Rivets and rivet guns, glue sticks, and hammer tackers.
- Punch-down tools, fish rods and cable pullers.
