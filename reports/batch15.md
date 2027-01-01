# Batch 15: power saws, grinders, hammers, edge tools and layout tools

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-ontology`, ontologyportal/sumo PR 818), the fourth
tools batch of phase 5.
Tests: `tests/Buildings/BLD204` to `BLD225` in sumo, 26 files (22 positive,
4 negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `Chainsaw` | class | `Saw`, `PowerTool` | a `Chain` that moves as it cuts; a `Human` cutting with it `grasps` it; possibly `Felling` |
| `BandSaw` | class | `Saw`, `PowerTool` | a `Metal` `Blade` that touches two `Wheel`s; a wheel turns (`Rotating`) as it cuts; possibly cuts wood, metal or plastic |
| `Jigsaw` | class | `Saw`, `PowerTool` | an `ElectricMotor`; cutting moves the blade up and down (`MotionUpward`, `MotionDownward`); possibly cuts wood or metal |
| `MiterSaw` | class | `CircularSaw` | disjoint from `TableSaw`; cutting lowers the blade (`MotionDownward`) onto work that a part `supports`; likely cuts wood |
| `AngleGrinder` | class | `PowerTool` | purpose: `Cutting` or `Smoothing`; a `DiskShaped` part turns as it works; a `Human` using it `grasps` it; likely used on metal |
| `BenchGrinder` | class | `PowerTool` | two `Abrasive` wheels; purpose: a `ShapeChange` of a `Blade` as a wheel turns; likely fixed to a `Workbench` |
| `Sledgehammer` | class | `Hammer` | `Flat` head; handle longer than the head (`length`); purpose: `Impelling` or `Destruction` |
| `BallPeenHammer` | class | `Hammer` | disjoint from `ClawHammer`; a `Flat` face and a `Convex` peen; purpose: a `ShapeChange` of metal |
| `Adze` | class | `CuttingDevice`, `HandTool` | disjoint from `Axe`; blade `PerpendicularOrientation` to the handle; purpose: smoothing or shaping wood |
| `Awl` | class | `HandTool` | disjoint from `Knife`; purposes: `Poking` a `HoleRegion` into an object, and a `SurfaceChange` |
| `Spokeshave` | class | `CuttingDevice`, `HandTool` | disjoint from `Planer`; a `Blade` and two `Handle`s; purpose: shaping or smoothing wood |
| `Snips` | class | `CuttingDevice`, `HandTool` | disjoint from `Knife`; two blades; purpose: cutting `Flat` metal |
| `UtilityKnife` | class | `Knife`, `HandTool` | purpose: `Cutting`; possibly its blade is taken out (`Removing`) |
| `PlumbBob` | class | `MeasuringDevice`, `HandTool` | `Below` the `top` of a `String` that `supports` it; purpose: knowing whether an object is `Above` it; likely stone, wood or metal |
| `ChalkLine` | class | `HandTool` | a `String` and a `Container` that likely holds a `Powder`; purpose: `Putting` a `LongAndThin` line of powder on a surface |

Existing SUMO terms reused: `Saw`, `Knife`, `Blade`, `Handle`, `Wheel`,
`String`, `Container`, `Hammer`, `Powder`, `DiskShaped`, `Convex`,
`LongAndThin`, `Smoothing` and `Lumber` (Mid-level-ontology.kif), `Planer`
and `Felling` (Economy.kif), `Chain`, `HandTool` and
`PerpendicularOrientation` (Cars.kif), `ElectricMotor`, `grasps`, `Poking`,
`HoleRegion`, `hole`, `SurfaceChange`, `ShapeChange`, `Impelling`,
`Destruction`, `Removing`, `Putting`, `Measuring`, `Flat`, `Above`, `Below`,
`top`, `supports`, `length` and `meetsSpatially` (Merge.kif), and from this
project `PowerTool`, `CircularSaw`, `TableSaw`, `ClawHammer`, `HammerHead`,
`Axe`, `Abrasive` and `Workbench`.

**Sledgehammers and ball-peen hammers are hammers.** Mid-level's `Hammer`
has the purpose of driving nails, which is what made batch 12 keep `Mallet`
out of it. A sledgehammer still drives (spikes, stakes), and WordNet puts
both synsets under hammer, so both are `Hammer`s with purposes of their own.

**The spokeshave is not a planer.** WordNet mapped spokeshave to `Planer+`,
but SUMO's `Planer` (Economy.kif) is a `Machine` that makes a board `Flat`,
and a spokeshave is an unpowered hand tool for curved work. The synset is
remapped to `Spokeshave=`, and `Spokeshave` is disjoint from `Planer`.

**Knife's documentation draws the lines for awls and snips.** Mid-level
says a knife "has a sharp edge rather than a point", unlike an awl, and is
"a single blade", unlike scissors. `Awl` and `Snips` are both disjoint from
`Knife`.

**Jigsaw covers the saber saw.** WordNet has one synset for saber saw,
jigsaw and reciprocating saw, and a second for jigsaw, scroll saw and
fretsaw. The first is mapped `Jigsaw=` and the second `Jigsaw+`.
`Jigsaw` doesn't say that the saw cuts curves, since SUMO has no shape
attribute for a curved cut.

**Left out of the axioms, and so out of the documentation:** the chain
saw's guide bar, the teeth of the band saw, the one-handed and two-handed
forms of the adze, the usual head mass of a sledgehammer (1 to 9 kg; it would
need a `Likely` around a numeric comparison, which may be rigid in the
modal translation the way `instance` is, see batch 12), and the chalk line used as a plumb line.

Sources: the Wikipedia articles Chainsaw (revision 1391819631), Bandsaw
(1376528078), Jigsaw (tool) (1369205687), Miter saw (1392232050), Angle
grinder (1392523249), Bench grinder (1347199509), Sledgehammer
(1389578441), Ball-peen hammer (1389415260), Adze (1385506463), Awl
(1333198779, a disambiguation page), Bradawl (1375148646), Scratch awl
(1286760930), Spokeshave (1361106176), Snips (1355142776), Utility knife
(1391979958), Plumb bob (1390138912) and Chalk line (1351187495).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 15 (2282
errors and 5782 warnings in both; a diff of the messages is empty). The
first draft added three: a `length` rule that put `MeasureFn` directly in
the `LengthMeasure` argument (rewritten with `equal`, as batch 12's
`weight` rule does), and a `PlumbBob` rule with a negated existential in
its antecedent ("only the string supports it"), which was dropped.
`checkdupes.py` finds no case-insensitive collisions, `checkdefs.py` finds
no undefined symbols or unresolved links, `ruleaudit.py` finds no term
without a rule (66 terms in the file), and `tools/check_links.py` finds no
dangling `&%` links.

WordNet: 13 noun synsets remapped in `WordNetMappings30-noun.txt`: chain
saw, band saw, saber saw, sledgehammer, ball-peen hammer, adze, awl,
spokeshave, snips, plumb bob and chalk line to the new terms with `=`, and
scroll saw to `Jigsaw` and bradawl to `Awl` with `+`. Miter saw, angle
grinder, bench grinder and utility knife have no synset in WordNet 3.0.

## Test results

Run 20270101-110939 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 11:09 to 11:50.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD204 a chainsaw is a self-powered device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD205 a chainsaw has a chain | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD206 a chainsaw is not a circular saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD207 a band saw blade touches a wheel | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD208 cutting with a jigsaw moves its blade up | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD209 a jigsaw has an electric motor | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD209N a band saw has an electric motor | negative | not proved | none |
| BLD210 a miter saw is not a table saw | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD211 cutting a board on a miter saw lowers its blade | combined | Theorem | cvc5, THA; see finding 1 |
| BLD212 a person cutting with an angle grinder holds it | combined | Theorem | cvc5, THA; see finding 1 |
| BLD213 a bench grinder has an abrasive wheel | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD214 a bench grinder is likely fixed to a workbench | modality | Theorem | THA |
| BLD214N a bench grinder is fixed to a workbench | negative | not proved | none |
| BLD215 a sledgehammer is a hand tool | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD216 a ball-peen hammer head has a flat part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD217 a ball-peen hammer is not a claw hammer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD218 an adze is not an axe | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD219 an adze blade is across its handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD220 an awl is not a knife | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD221 a spokeshave has two handles | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD221N a spokeshave has a steel blade | negative | not proved | none |
| BLD222 a utility knife is not snips | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD223 a plumb bob hanging from a string is below its top | combined | Theorem | cvc5, THA; see finding 2 |
| BLD224 a chalk line likely holds powder | modality | Theorem | THA (35 s) |
| BLD224N a chalk line holds powder | negative | not proved | none |
| BLD225 a utility knife blade can possibly be taken out | modality | Theorem | THA |

All 22 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 26. SUPr
also proved 19 positive tests (all but BLD207, BLD216 and BLD221;
unchecked, since it prints no proof), and Leo-III proved 17 (unchecked).

## Findings

1. **A rule with `holdsDuring` over a formula is left out of the
   first-order problems.** E reports BLD211 CounterSatisfiable. The FOF
   problem written with `sumo test --keep` has no `MiterSaw` cutting rule,
   the one THA-Vampire's proof uses, because its consequent has
   `(holdsDuring (WhenFn ?CUT) (supports ?T ?O))`, a formula as an
   argument. The first-order Vampire runs, E and iProver therefore cannot
   prove a test that needs such a rule. BLD212, whose rule and query are
   both `holdsDuring` over `grasps`, fails the same way. This probably also
   explains batch 14's findings 2 and 3 (BLD197 and BLD198), which were put
   down to the provers finding a conjunction under `holdsDuring` hard.
2. **BLD223 hits the guarded domain axiom issue.** In the FOF problem the
   `PlumbBob` rule gets the guard `(instance ?T SelfConnectedObject)` from
   the domain of `top`, and nothing proves that guard for `Top223`, whose
   only type comes from that domain. E reports CounterSatisfiable, and the
   typed THF runs (cvc5, THA-Vampire) prove it. This is the issue in
   sigma-rs `issue-guarded-domain-axioms.md`; the test is left as it is,
   so that it shows when the issue is fixed.
3. **Modal tests prove only on THA-Vampire**, as in earlier batches.

## Not done in this batch

- Hatchets, splitting mauls, spike mauls, pickaxes and mattocks.
- Reciprocating, scroll, coping, back, bow, hole, concrete and radial arm
  saws, and the miter box.
- Die grinders, concrete grinders and buffers; grinding wheels as a term.
- Bolt, pipe, glass and tile cutters, and putty and taping knives.
- The sledgehammer head mass and blade sizes of the power saws.
