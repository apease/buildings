# Batch 22: woodworking, forestry and metalworking hand tools

Date: 2027-01-02. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, with
batches 17 to 21), the eleventh tools batch of phase 5. Tests:
`tests/Buildings/BLD408` to `BLD447` in sumo, 43 files (40 positive, 3
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `CarpentersBrace` | class | `Drill`, `HandTool` | disjoint from `EarthAuger`; a `Handle` (the crank) connected to another part; drilling (`Cutting`) has a `Rotating` of the handle; what it drills is likely `Wood` |
| `Gouge` | class | `Chisel` | a `Blade` that is not `Flat`; cutting with it has a `Removing` of a piece of the material; it likely cuts `Wood` |
| `HandPlane` | class | `CuttingDevice`, `HandTool` | disjoint from `Planer`; a `Blade` and a `Flat` part (the sole); purpose: `Smoothing` `Wood`; cutting with it removes a `Thin` shaving |
| `BlockPlane` | class | `HandPlane` | a `Metal` part that is not its blade; purpose: `Cutting` `Wood` |
| `Broadaxe` | class | `Axe` | disjoint from `Hatchet`; purpose: `Cutting` a wooden log with a `Beam` as `result`; hewing leaves a `Flat` `superficialPart` |
| `Burnisher` | class | `HandTool` | `Smooth`; purpose: a `ShapeChange` (the burr) of a `CardScraper`; likely a `Wood` `Handle` and a `Hard` `Steel` part; burnishing touches a part of the scraper |
| `BiscuitJoiner` | class | `PowerTool` | a `Blade`; purpose: `Attaching` two pieces of `Wood`; cutting with it makes a `HoleRegion` (the slot); joining uses a `Flat` wooden piece (the biscuit) that touches both |
| `Billhook` | class | `CuttingDevice`, `HandTool` | disjoint from `Axe`; a `Steel` `Blade` connected to a `Wood` `Handle`; purpose: `Cutting` a `Shrub`, `BotanicalTree` or `PlantBranch` |
| `BarkSpud` | class | `CuttingDevice`, `HandTool` | a head connected to a `Handle`; likely a `Steel` head and a `Wood` handle; purpose: `Removing` `TreeBark` with no `Damaging` of the wood; a part of it goes `between` the bark and the wood |
| `Punch` | class | `HandTool`, `CorpuscularObject` | `Hard`, `LongAndThin`, `Metal`; purpose: being struck (`Impacting`) by a `Hammer` or `Mallet`; the blow `causes` an `Impacting` of what its tip touches |
| `Burin` | class | `CuttingDevice`, `HandTool` | "graver"; disjoint from `Chisel`; a `Steel` part connected to a `Handle`; purpose: `Cutting` `Metal` or `Wood`; possibly cuts `Copper` |
| `ColdSaw` | class | `CircularSaw` | an `ElectricMotor` as `powerComponent` and a `Hard` `Steel` `Blade`; purpose: `Cutting` `Metal` |
| `ConcreteSaw` | class | `CircularSaw` | disjoint from `ColdSaw`; purpose: `Cutting` `Concrete`, `Asphalt`, a `Brick` or a `Stone`; its blade likely has a `Diamond` part, and is likely cooled (`Cooling`) with water while it cuts |
| `BreakerBar` | class | `Wrench`, `HandTool` | disjoint from `Ratchet`, related to `SocketWrench`; `LongAndThin`; purpose: `Rotating` a `Bolt` or `MechanicalNut`; something connected to the bar (the socket) touches the fastener |
| `TireIron` | class | `HandTool`, `CorpuscularObject` | a tire lever; `Metal` or `Plastic`; purpose: `Removing` a `Tire` from a `WheelRim`; the iron goes `between` a part of the tire and the rim |

Three rules were added to batch 13's `CaulkingGun`: it has a `Rod`;
putting `Caulk` with it has a `Pushing` subprocess, with the rod as
instrument, of the `Container` the caulk comes out of; and it possibly
has an `ElectricMotor`. Its documentation now links `Rod` and
`ElectricMotor`.

Existing SUMO terms reused: `Drill`, `Handle`, `Blade`, `Rotating`,
`Steel`, `Copper`, `Wood`, `Diamond`, `ElectricMotor`, `Smoothing`,
`Sculpting`, `Pushing`, `PlantBranch`, `BotanicalTree`, `Flat`,
`LongAndThin` and `Brick` (Mid-level-ontology.kif), `Cutting`,
`Removing`, `Attaching`, `Putting`, `Impacting`, `Cooling`, `Damaging`,
`ShapeChange`, `HoleRegion`, `CuttingDevice`, `Metal`, `Plastic`,
`Smooth`, `WaterSolution`, `Container`, `CorpuscularObject`,
`superficialPart`, `between`, `meetsSpatially`, `causes`, `origin` and
`overlapsTemporally` (Merge.kif), `Shrub` and `Stone` (Geography.kif),
`Planer`, `Concrete` and `Asphalt` (Economy.kif), `HandTool`, `Wrench`,
`Ratchet`, `Rod`, `Bolt`, `MechanicalNut`, `Tire` and `WheelRim`
(Cars.kif), `TreeBark`, `Hard` and `Thin` (WinogradTerms.kif), `Beam`
(BuildingComponents.kif), and from this project `Chisel`, `Axe`,
`Hatchet`, `Hammer`, `Mallet`, `CardScraper`, `CircularSaw`,
`PowerTool`, `EarthAuger`, `SocketWrench`, `Caulk` and `CaulkingGun`.

**The caulk gun row is an alias of `CaulkingGun`.** The first draft of
this batch defined a new `CaulkGun`, but batch 13's `CaulkingGun`
already has "caulk gun" as a `termFormat`. `checkdupes.py` only finds
names that differ in case, so the duplicate was found by reading batch
21's report, not by a script. The draft's rules were moved to
`CaulkingGun` instead, and the tests BLD444 and BLD445 test them there.

**"Tire iron" names two tools.** The Tire iron article is about the tire
lever, which pries a tire off its rim, while the Lug wrench article says
a lug wrench is "colloquially known as a tire iron", and batch 18 gave
`LugWrench` that `termFormat`. Both terms keep the phrase, and the "tire
iron" row points to the new `TireIron`, following its article.

**A carpenter's brace is a `Drill`.** MILO's `Drill` covers manual drills
as well as powered ones, and gives the purpose of making a `HoleRegion`,
which the brace inherits. Being a `HandTool` (an `UnpoweredDevice` in
Cars.kif) makes it disjoint from `PowerTool`, which BLD409 tests.

**`HandPlane` is not Economy.kif's `Planer`.** `Planer` is a `Machine`
that produces a `Flat` surface on a board; the article contrasts hand
planes with "rotary power planers", so the two are disjoint. WordNet
keeps them apart too: synset 03954731 (a carpenter's plane) had been
mapped to `Planer+` and now maps to `HandPlane`, while 03955296 (planer,
planing machine) stays `Planer=`.

**The tap and die row reuses Cars.kif, whose definitions are swapped.**
Cars.kif already has `MechanicalTap` and `MechanicalDie`, so no new term
was written. Their documentation and rules have the two tools the wrong
way round: `MechanicalTap` is "for creating a `Bolt` out of a piece of
metal ... with a `Hole` in it", and `MechanicalDie` "for creating a
`MechanicalNut` out of a `Rod`". The Tap and die article (revision
1382708459) says a tap cuts the female thread (a nut) and a die the male
thread (a bolt), and neither makes the fastener itself, only its thread.
Cars.kif is not part of this project, so it was not changed.

**Left out of the axioms, and so out of the documentation:** the bits,
chuck and gear release of a brace, in-cannel and out-cannel gouges, sweep
numbers and lathe gouges, the blade angles, frogs and adjustments of
planes and the many kinds of plane, the single and double bevel of
broadaxes and scoring and joggling, the hardness of a burnisher compared
with the scraper, the glue and biscuit sizes of a biscuit joiner, the
double-edged billhook and its regional patterns, the kinds of punch
(center, pin, prick, transfer and the automatic center punch), the faces
and the holding of a burin, the heat carried away in the chips of a
cold saw, the fuels and walk-behind forms of concrete saws, cheater bars,
the torque ratings of breaker bars, the hooked ends of bicycle tire
levers and the use of tire irons in pairs.

Sources: the Wikipedia articles Brace (tool) (revision 1314919681),
Chisel (1390781230, section Gouge), Plane (tool) (1378379297), Block
plane (1376413588), Broadaxe (1216384725), Burnisher (1357799404),
Biscuit joiner (1305817914), Billhook (1344676727), Bark spud
(1343113317), Punch (tool) (1393168691), Burin (engraving) (1367151343),
Cold saw (1379539254), Concrete saw (1324474624), Breaker bar
(1355769913), Caulk (1393883203), Tire iron (1260496009), Lug wrench
(1361253479) and Tap and die (1382708459).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 22
(2286 errors and 5782 warnings in both; the messages differ only in a
line number). `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols outside the other loaded
files, `ruleaudit.py` finds no term without a rule (170 terms in the
file), and `tools/check_links.py` finds no dangling `&%` links.

WordNet: 11 noun synsets remapped in `WordNetMappings30-noun.txt`: brace
(was `Handle+`), gouge (was `Device+`), plane (was `Planer+`),
block plane (was `TransportationDevice+`), broadax (was `CuttingDevice+`),
billhook (was `Saw+`; WordNet glosses it as a long-handled saw), punch
(was `Device+`), burin (was `CuttingDevice+`), graver (was `HandTool+`)
and tire iron (was `Lever+`, which no SUMO file defines) to the new terms
with `=`, and
center punch (was `Device+`) to `Punch+`. Burnisher, biscuit joiner,
bark spud, cold saw, concrete saw and breaker bar have no synset in
WordNet 3.0.

## Test results

Run 20270102-094646 over all eight provers, with Sigma-rs's SInE
selection and tq-batch at commit `f7fd7a8`, 09:46 to 10:52, on all 43
files. The five tests of findings 1 and 2 were changed after it and rerun
in runs 20270102-105951 (BLD440, 10:59 to 11:02) and 20270102-110317
(BLD431, BLD433, BLD434 and BLD446, 11:03 to 11:09); the table gives
their rerun results.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD408 a carpenter's brace is not an earth auger | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD409 a carpenter's brace is not a power tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD410 drilling with a carpenter's brace turns its handle | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD411 what a carpenter's brace drills is likely wood | modality | Theorem | cvc5, THA |
| BLD411N what a carpenter's brace drills is wood | negative | not proved | none |
| BLD412 a gouge has a blade that is not flat | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD413 cutting with a gouge removes a piece of the material | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD414 a gouge is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD415 a hand plane has a flat part besides its blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD416 planing a board takes a thin shaving off it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD417 a hand plane is not a planer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD418 a block plane has a metal part that is not its blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD419 planing with a block plane takes a thin shaving off | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD420 a broadaxe is not a hatchet | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD421 hewing a log with a broadaxe leaves a flat surface on it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD422 a burnisher is smooth | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD423 a burnisher likely has a wooden handle | modality | Theorem | THA |
| BLD424 burnishing a card scraper touches a part of it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD425 a biscuit joiner has a blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD426 cutting with a biscuit joiner makes a slot | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD427 joining two boards with a biscuit joiner uses a flat wooden piece | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD428 a billhook has a steel blade joined to a wooden handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD429 a billhook is not an axe | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD430 a bark spud has a handle joined to another part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD431 peeling bark with a bark spud puts a part between bark and wood | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD432 a bark spud likely has a steel head and a wooden handle | modality | Theorem | THA |
| BLD432N a bark spud has a steel part | negative | not proved | none |
| BLD433 a punch is hard metal | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD434 striking a punch held on a plate strikes the plate | combined | Theorem | embedded, subprocess, E, cvc5, THA |
| BLD435 a burin is not a chisel | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD436 a burin has a steel part joined to a handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD437 a cold saw has an electric motor and a hard steel blade | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD438 a cold saw is a power tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD439 a concrete saw is not a cold saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD440 the blade of a concrete saw is likely cooled with water | modality | Theorem | cvc5, THA |
| BLD440N the blade of a concrete saw is cooled | negative | not proved | none |
| BLD441 a breaker bar is long and thin | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD442 turning a bolt with a breaker bar uses a part that touches it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD443 a breaker bar is not a ratchet | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD444 a caulking gun has a rod | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD445 caulking with a caulking gun pushes on a container with its rod | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD446 a tire iron is metal or plastic | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD447 prying a tire off a rim puts the tire iron between them | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |

All 40 positive tests have a proof that uses the negated conjecture, and
THA-Vampire proves all 40. None of the three negative controls was
proved, and tq-batch found no proof without the conjecture. SUPr also
proved 32 positive tests and Leo-III 27 (unchecked, since they print no
proof).

## Findings

1. **BLD440's first query was weaker than the rule, and no prover
   proved it.** It dropped the `overlapsTemporally` conjunct of the
   `ConcreteSaw` cooling rule's consequent. Under `Likely` that needs the
   modal operator to be monotone, which batch 16 (finding 3, BLD247)
   already found it is not in these translations. With the query
   matching the consequent, cvc5 proves it in 5.8 s and THA-Vampire in
   67.8 s.
2. **Four first-order tests hit the guarded domain axiom issue**
   (batches 16, 18 and 20). In the FOF problems a variable in an argument
   of `material`, `meetsSpatially` or `between` gets a guard
   `(instance ?X CorpuscularObject)` or `(instance ?X Object)`, and the
   domain axioms that would prove it are guarded as well. So:
   - BLD433 and BLD446 need the punch and the tire iron to be a
     `CorpuscularObject`, and `HandTool` leads only to `Artifact`, which
     is an `Object`. As with `Staple` and `ExtensionCord` in batch 21,
     `Punch` and `TireIron` are now also subclasses of
     `CorpuscularObject`.
   - BLD434's plate and BLD431's log were constants with no class. The
     tests now give them one (`Artifact` and `Object`).
   Before the change only cvc5 and THA-Vampire proved the four tests, and
   E reported three of them CounterSatisfiable. After it, embedded and
   subprocess Vampire, E and cvc5 prove all four, and iProver three.
3. **The caulk gun duplicate was found by reading, not by a script** (see
   above). A check of new `termFormat` phrases against those already in
   the loaded files would have caught it, and also the "tire iron"
   phrase that `LugWrench` already had.
4. **The modal tests prove only on cvc5 and THA-Vampire, or on
   THA-Vampire alone** (BLD411, BLD423, BLD432 and BLD440), as in earlier
   batches. No first-order prover gave a checked proof of any of them.

## Not done in this batch

- The kinds of punch (center, pin, prick), which would each need only a
  subclass.
- Other planes (dado, rabbet, jack, smoothing and jointer planes).
- Fixing Cars.kif's `MechanicalTap` and `MechanicalDie`.
- Shears, snips of other kinds, and cable cutters.
- Cold chisels for masonry, brick hammers and block splitters.
