# Batch 18: squares, pry bars, drills, drivers and concrete tools

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, with batch
17), the seventh tools batch of phase 5. Tests: `tests/Buildings/BLD283`
to `BLD312` in sumo, 34 files (30 positive, 4 negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `SpeedSquare` | class | `MeasuringDevice`, `HandTool` | disjoint from `SteelSquare`, `TrySquare` and `CombinationSquare`; a `Ruler` perpendicular to a fence; purposes: `Measuring` `Lumber`, and cutting it with a `Saw` guided by the square; likely `Aluminum`, possibly `Steel` or `Plastic` |
| `CatsPaw` | class | `Crowbar` | purpose: `Removing` a `Nail` from wood; pulling a nail with it is likely after a `Hammer` strikes it (`Impacting`) |
| `DeadBlowHammer` | class | `Mallet` | purpose: `Impacting` an object without `Damaging` it; head possibly holds `Sand` or steel shot, possibly `Rubber` or `Plastic` |
| `Froe` | class | `CuttingDevice`, `HandTool` | disjoint from `Axe`; `Blade` perpendicular to the `Handle`; purpose: `Separating` wood, possibly into a `Shake`; splitting is likely struck by a `Mallet` |
| `CardScraper` | class | `HandTool` | disjoint from `PuttyKnife`; `Thin`, likely `Steel`; purpose: `Smoothing` wood; smoothing includes `Removing` material from it |
| `Gimlet` | class | `Drill`, `HandTool` | a steel part connected to a `Handle`; drilling turns it (`Rotating`); likely drills wood; related to `Awl` |
| `EarthAuger` | class | `Drill` | a `Blade` connected to a `Rod`; purpose: `Digging` `Soil`; digging turns the rod; possibly a `PowerTool` |
| `CoreDrill` | class | `Drill`, `PowerTool` | disjoint from `HammerDrill` and `DrillPress`; drilling includes removing a core from the object; likely concrete or stone, and `Diamond`; related to `HoleSaw` |
| `WoodRouter` | class | `PowerTool` | disjoint from `RotaryTool`; a `Flat` base; cutting turns a part; purpose: cutting wood or plastic; likely an `ElectricMotor`; possibly on a `Table` |
| `LugWrench` | class | `Wrench`, `HandTool` | disjoint from `AdjustableWrench` and `HexKey`; `Metal`; purpose: turning a `MechanicalNut` on a `Wheel` of an `Automobile` |
| `NutDriver` | class | `HandTool` | disjoint from `Screwdriver` and `Wrench`; a shaft connected to a `Handle`, likely with a `Hollow`; purpose: turning a nut or `Bolt` |
| `FishTape` | class | `Device` | `Thin`, likely `Steel` and on a `Reel`; purpose: `Pushing` it through a `Wall` or `Pipe`, then `Pulling` a `String` back; the string likely pulls `Wire` |
| `ConcreteFloat` | class | `Device` | a `Flat` part; purpose: `Smoothing` concrete; possibly a `Handle` or an `Engine`; likely `Magnesium`, aluminum or wood |
| `ConcreteVibrator` | class | `Device` | purpose: `Removing` `Air` from concrete; removing includes a `Motion` of the concrete; possibly an `ElectricMotor` |
| `OscillatingMultiTool` | class | `PowerTool` | disjoint from `RotaryTool` and `ReciprocatingSaw`; cutting, sanding or scraping moves a part from one place to another and back |

Existing SUMO terms reused: `Drill`, `Screwdriver`, `Ruler`, `Blade`,
`Handle`, `Wheel`, `Nail`, `Wall`, `Wire`, `Table`, `Engine`, `Soil`,
`Wood`, `Steel`, `Aluminum`, `Magnesium`, `Rubber`, `Plastic`, `Diamond`,
`Flat`, `Pushing`, `Pulling`, `Digging`, `Smoothing` and
`ElectricMotor` (Mid-level-ontology.kif), `Sand` and `Stone`
(Geography.kif), `Automobile` (Transportation.kif), `Rod`, `Reel`, `Bolt`,
`MechanicalNut`, `Wrench` and `HandTool` (Cars.kif), `Thin`
(WinogradTerms.kif), `Hollow`, `hole`, `Separating`, `Impacting`,
`Damaging`, `Removing`, `Rotating`, `Cutting`, `Drilling`, `Measuring`,
`Motion`, `Air`, `String`, `Metal`, `result`, `causes`, `path` and
`earlier` (Merge.kif), `Lumber`, `Shake` and `Concrete`
(BuildingMaterials.kif), `Pipe` (BuildingComponents.kif), and from this
project `Crowbar`, `Mallet`, `Hammer`, `HammerHead`, `Axe`, `Awl`, `Saw`,
`PuttyKnife`, `Trowel`, `SteelSquare`, `TrySquare`, `CombinationSquare`,
`HammerDrill`, `DrillPress`, `HoleSaw`, `RotaryTool`, `ReciprocatingSaw`,
`AdjustableWrench`, `HexKey` and `PowerTool`.

**A cat's paw is a crowbar and a dead-blow hammer is a mallet.** Wikipedia
calls the cat's paw a smaller crowbar made for pulling nails and the
dead-blow hammer a specialized mallet, so both inherit their parents'
rules: a cat's paw is `Metal` and used for `Separating`, and a dead-blow
hammer has a `HammerHead` and a `Handle`.

**Gimlets, earth augers and core drills are drills.** SUMO's `Drill` is a
`CuttingDevice` for making holes with no power source implied, so a hand
gimlet, a hand or powered earth auger and a powered core drill all fit
under it; only `CoreDrill` is a `PowerTool`.

**The router is `WoodRouter`,** so that the name does not clash with a
future network router; "router" is its `termFormat`.

**`Hollow` is a region, not an attribute.** The first `NutDriver` rule had
`(attribute ?S Hollow)`, which `sumo validate` rejected, since Merge.kif's
`Hollow` is a subclass of `HoleRegion`; the rule now says the shaft
likely has a `Hollow` `hole`.

**Left out of the axioms, and so out of the documentation:** the
triangular shape and degree and rafter scales of a speed square, the two
notched ends of a cat's paw, how a dead-blow hammer spreads its blow over
time, the froe's lever action, the burr on a card scraper's edge, the
screw point of a gimlet, the helical blade of an earth auger, the water
cooling of core drills, the router table and plunge base, the L and X
shapes of lug wrenches, the ratchet and magnetic nut drivers, the hook
on a fish tape, bull floats and power trowels as terms, the external
concrete vibrators, and the many attachments of an oscillating
multi-tool.

Sources: the Wikipedia articles Speed square (revision 1394180975), Cat's
paw (tool) (1379075994), Dead-blow hammer (1389614303), Froe
(1383460100), Card scraper (1386280867), Gimlet (tool) (1393611622),
Earth auger (1393620064), Core drill (1335619077), Router (woodworking)
(1391789364), Lug wrench (1361253479), Nut driver (1309359529), Fish tape
(1391054886), Concrete float (1268638932), Vibrator (mechanical)
(1315229832, section on concrete vibrators) and Oscillating multi-tool
(1380623120).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 18 (2286
errors and 5782 warnings in both; the messages differ only in their
timestamps). `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols or unresolved links,
`ruleaudit.py` finds no term without a rule (111 terms in the file), and
`tools/check_links.py` finds no dangling `&%` links.

WordNet: 4 noun synsets remapped in `WordNetMappings30-noun.txt`: core
drill and router (the power tool sense) to the new terms with `=`, and
auger (whose lemmas include gimlet) to `Gimlet` and float (the hand tool
for smoothing plaster or cement) to `ConcreteFloat` with `+`. WordNet's
lug wrench is a wrench with lugs on its jaws, and its tire iron is a lever
for fitting tires, so neither is the `LugWrench` and both were left as
they are. Speed square, cat's paw, dead-blow hammer, froe, card scraper,
earth auger, nut driver, fish tape, concrete vibrator and oscillating
multi-tool have no synset in WordNet 3.0.

## Test results

Run 20270101-181247 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 18:12 to 18:59.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD283 a speed square is not a steel square | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD284 a speed square has a ruler at a right angle to a fence | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD285 a cat's paw is made of metal | taxonomy | Theorem | cvc5, THA; see finding 1 |
| BLD286 a cat's paw is not a power tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD287 pulling a nail with a cat's paw is likely after hammering it | modality | Theorem | cvc5, THA |
| BLD287N a cat's paw pulling a nail was hammered | negative | not proved | none |
| BLD288 a dead-blow hammer has a head and a handle | taxonomy | Theorem | embedded, subprocess, E, iProver, THA |
| BLD289 a dead-blow hammer is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD290 a froe is not an axe | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD291 a froe blade is at a right angle to its handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD292 a card scraper is thin | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD293 smoothing a board with a card scraper takes material off it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD293N a card scraper is made of steel | negative | not proved | none |
| BLD294 a gimlet is a cutting device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD295 drilling with a gimlet turns it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD296 an earth auger has a blade joined to a rod | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD297 digging with an earth auger turns its rod | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD298 a core drill is not a hammer drill | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD299 drilling concrete with a core drill takes something out of it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD300 a router has a flat part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD301 cutting with a router turns a part of it | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD302 a router is not a rotary tool | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD303 a lug wrench is not an adjustable wrench | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD304 a lug wrench is made of metal | structure | Theorem | cvc5, THA; see finding 1 |
| BLD305 a nut driver is not a screwdriver | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD306 the shaft of a nut driver likely has a hole | modality | Theorem | cvc5, THA |
| BLD307 a fish tape is thin | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD307N a fish tape is made of steel | negative | not proved | none |
| BLD308 a concrete float has a flat part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD309 removing air with a concrete vibrator shakes the concrete | combined | Theorem | cvc5, THA; see finding 1 |
| BLD310 an oscillating multi-tool is not a reciprocating saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD311 an oscillating multi-tool moves a part back and forth | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD312 a concrete float is likely magnesium, aluminum or wood | modality | Theorem | THA |
| BLD312N a concrete float is made of aluminum | negative | not proved | none |

All 30 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 34. SUPr
also proved 26 positive tests and Leo-III 24 (unchecked, since they print
no proof).

## Findings

1. **Three tests hit the guarded domain axiom issue** (batch 16,
   finding 2). In the FOF problems the `LugWrench` material rule, and the
   `Crowbar` one that `CatsPaw` inherits, get the guard
   `(instance ?W CorpuscularObject)` from the domain of `material`, which
   nothing proves for a wrench or a crowbar, so BLD304 and BLD285 are
   proved only by cvc5, SUPr, Leo-III and THA-Vampire, and E reports them
   CounterSatisfiable. BLD309's `ConcreteVibrator` rule is in its problem
   but guarded by `(instance ?C Object)` on the origin, and the scenario's
   concrete is known only through `(material Concrete Pour309)`; the same
   provers prove it, and the first-order ones time out. The tests are left
   as they are, to show when sigma-rs `issue-guarded-domain-axioms.md` is
   fixed.
2. **Modal tests prove on THA-Vampire, SUPr and cvc5**, except BLD312 (a
   `modalAttribute` over a disjunction of materials), which cvc5 does not
   prove. The first-order Vampire runs get the modal THF translation and
   time out, as in earlier batches.
3. **The inherited rules work.** BLD288 (a dead-blow hammer has a head and
   a handle, from `Mallet`) and BLD286 (a cat's paw is not a power tool,
   through `Crowbar` and `HandTool`) prove on the first-order provers.

## Not done in this batch

- Bull floats, power trowels and screeds; external concrete vibrators.
- Router planes, jointers and laminate trimmers.
- Nail pullers of the slide-hammer kind, and tire irons.
- Drift pins, hand reamers, deburring tools and crimping tools.
- Bevel gauges and the scales on speed and steel squares.
