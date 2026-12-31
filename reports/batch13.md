# Batch 13: nail guns, painting tools, sealants and earthmoving machines

Date: 2026-12-31. File: `ConstructionTools.kif` (the second tools batch,
phase 5). Tests: `tests/Buildings/BLD162` to `BLD177`, 20 files (16
positive, 4 negative controls). The bulldozer tests also load Military.kif,
which defines `ContinuousTrack`.

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `NailGun` | class | `PowerTool` | purpose: impelling a `Nail` into something; likely into wood; related to `Hammer` |
| `Jackhammer` | class | `PowerTool` | purpose: breaking rock or concrete; related to `Hammer` |
| `Paintbrush` | class | `PaintingDevice`, `HandTool` | a `Handle`; purpose: `Painting` |
| `PaintRoller` | class | `PaintingDevice`, `HandTool` | a `Handle`; a part turns (`Rotating`) while it paints; the surface is likely `Flat`; disjoint from `Paintbrush` |
| `Abrasive` | class | `Substance` | purpose: a `SurfaceChange` that wears a part of the surface away |
| `Sandpaper` | class | `Artifact`, `CorpuscularObject` | an `Abrasive` superficial part on `Paper` or `Fabric`; purpose: a `SurfaceChange`; likely `Smoothing` |
| `Sealant` | class | `Substance` | purpose: partially fills (`partiallyFills`) a `HoleRegion` so that no `Fluid` passes through it |
| `Caulk` | class | `Sealant` | `Pliable`; purpose: fills a hole in a `StationaryArtifact` |
| `CaulkingGun` | class | `Device` | purpose: puts `Caulk` from a `Container` into a hole; not a `HandTool`, since some are worked by a motor or compressed air |
| `ConcreteMixer` | class | `Machine` | purpose: combining `Cement`, `Sand` or `Gravel` and `WaterSolution` into `Concrete`; likely a rotating drum (`Container`) |
| `concretePlacementTimeLimit` | relation | | `Policy`, `TimeDuration`; concrete poured later than the limit after it was loaded into a mixer, compared in any unit, does not `conforms` |
| `Excavator` | class | `LandVehicle`, `PoweredVehicle` | a bucket (`Container`); purpose: `Digging` |
| `Backhoe` | class | `Excavator` | its bucket is at its back (`BackFn`) |
| `Bulldozer` | class | `LandVehicle`, `PoweredVehicle` | a `Metal` blade at its front (`FrontFn`); purpose: pushing soil, snow or rock; likely on `ContinuousTrack`s; disjoint from `Excavator` |
| `HardHat` | class | `Helmet` | purpose: no falling object injures the wearer's `Head`; a suspension part meets the head and the shell does not |

Existing SUMO terms reused: `PaintingDevice`, `Paint`, `Painting`,
`Handle`, `Machine`, `Container`, `SurfaceChange`, `Smoothing`, `Breaking`,
`Pushing`, `Digging`, `Paper`, `Pouring` (Mid-level-ontology.kif),
`Helmet`, `ProtectiveEyewear`, `HandTool` and `UnpoweredDevice` (Cars.kif),
`PoweredVehicle` (Transportation.kif), `Cement` (Economy.kif),
`ContinuousTrack` (Military.kif), `HoleRegion`, `hole`, `partiallyFills`,
`Combining`, `Falling`, `Injuring`, `wears`, `FrontFn`, `BackFn`,
`duration` and `TimeIntervalFn` (Merge.kif), and `Concrete` from this
project. Goggles are SUMO's `ProtectiveEyewear` (WordNet already maps them
there), so no goggles term is added.

**Nail guns and jackhammers are not hammers.** Batch 12 made `Hammer` a
`HandTool`, an `UnpoweredDevice`, which is disjoint from `PowerTool`; both
power tools are related to `Hammer` instead.

**SUMO no longer defines `Water`.** Commit `bdedccc0` (2026-10-14) renamed
`Water` to `WaterSolution` in Merge.kif, but five `&%Water` links remain in
documentation strings in that file (no axiom uses it), so they point to an
undefined term. This batch uses `WaterSolution`.

Sources: the Wikipedia articles Nail gun (revision 1393011528), Jackhammer
(1360754282), Paintbrush (1392113611), Paint roller (1379564062), Abrasive
(1378424038), Sandpaper (1391481289), Sealant (1370308618), Caulk
(1393883203), Concrete mixer (1385523503), Excavator (1392386610), Backhoe
(1349545623), Bulldozer (1390472108) and Hard hat (1385402052).

Validation: on a small KB of the files `ConstructionTools.kif` depends on
(now with Military.kif), `sumo validate` reports nothing located in it.
Adding the file raises the warning total by two, one more than after batch
12; the warnings are not printed. Two errors in the first draft were
fixed: `(material Paper ?B)` (SUMO's `Paper` is an object class, a
`WoodenArtifact`, not a substance), and a rule that abrasives are likely
mineral (`material` needs a `CorpuscularObject`, and an abrasive is a
substance). Every `&%` link resolves, the file is ASCII, and no
`modalAttribute` wraps a class membership of a free variable (batch 12,
finding 4); a first draft of the sandpaper rule did, and was rewritten.
Cut from the documentation, since no axiom states them: the ferrule and
bristles of a paintbrush, the nap of a roller cover, the boom, dipper and
cab of an excavator, the ripper of a bulldozer, the hydraulic drive of an
excavator, and the hard hat's protection from impact, electric shock and
rain.

WordNet (`WordNetMappings.patch`, 101 changes in all): abrasive
`&%Abrasive=`, backhoe `&%Backhoe=`, bulldozer `&%Bulldozer=`, caulk
`&%Caulk=`, concrete mixer `&%ConcreteMixer=`, excavator `&%Excavator=`,
hard hat `&%HardHat=`, jackhammer `&%Jackhammer=`, paint roller
`&%PaintRoller=`, paintbrush `&%Paintbrush=`, sandpaper `&%Sandpaper=` and
sealant `&%Sealant=`. The pneumatic drill synset is a drill for boring
holes, not a jackhammer, and is left as it was.

## Test results

Run 20261231-083418 over all eight provers, Sigma-rs's SInE selection.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD162 a nail gun has a power source | taxonomy | Theorem | embedded, subprocess, E, iProver, THA |
| BLD163 no nail gun is a hammer | disjointness | Theorem | none (SUPr, unchecked); see finding 1 |
| BLD163N a nail gun has an electric motor | negative | not proved | none |
| BLD164 no paint roller is a paintbrush | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD165 painting with a roller turns a part of it | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD166 a wall painted with a roller is likely flat | modality | Theorem | cvc5, THA |
| BLD166N a wall painted with a roller is flat | negative | not proved | none |
| BLD167 sandpaper has an abrasive on its surface | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD168 sandpaper is likely used to change a surface | modality | Theorem | none; see finding 3 |
| BLD169 caulk is not rigid | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD170 concrete placed 2 h after loading breaks 90 min | combined | Theorem | none; see finding 2 |
| BLD170N concrete placed 1 h after loading breaks it | negative | not proved | none |
| BLD171 concrete placed 100 min after loading breaks 1.5 h | combined | Theorem | THA (45 s) |
| BLD172 a bulldozer has a metal part at its front | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD173 a bulldozer likely has tracks | modality | Theorem | THA |
| BLD173N a bulldozer has tracks | negative | not proved | none |
| BLD174 a backhoe is not a bulldozer | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD175 a backhoe has a bucket at its back | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD176 a hard hat part rests on the head, another does not | structure | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD177 a nail gun likely drives something into wood | modality | Theorem | none; see finding 3 |

12 of the 16 positive tests have a proof that uses the negated conjecture;
no negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on 16 of 20.

## Findings

1. **The selection problem of batch 12 recurs.** BLD163 needs
   `(disjoint PowerTool UnpoweredDevice)`, the same fact as batch 12's
   BLD145. It proves on subprocess Vampire when `sumo` runs without
   tq-batch's `SIGMA_PINNED_OWNERSHIP_DISABLE=1`, and times out with it.
2. **The time-limit norm proves in one direction only.** BLD171 (a limit in
   hours, a delay in minutes) proves on THA-Vampire in 45 s. BLD170 (a
   limit in minutes, a delay in hours) has the same axioms, including the
   hour-to-minute conversion, and times out, even with 300 s and without
   the selection setting.
3. **Two modal weakenings are out of reach.** BLD168 (likely smoothing,
   so likely a surface change) and BLD177 (likely a nail into wood, so
   likely something into wood) time out on THA-Vampire at 300 s, with
   every rule they need in the problem, and without the selection setting.
   Batch 11's BLD137, which weakens through a material rule, proves in
   8 s; here the weakening goes through a subclass or drops a conjunct
   under three existential variables.
4. **Contrary attributes again give disjointness quickly.** BLD169 (caulk
   is `Pliable`, so not `Rigid`) proves on six provers, where batch 12's
   tape measure test (BLD150) proved on THA-Vampire only.

## Not done in this batch

- Sledgehammers (SUMO's `Hammer` is for nails), grease guns, putty knives
  and scrapers.
- Nail sizes and gauges (23 gauge pins to 3.5 in framing nails), sandpaper
  grit sizes, and concrete truck weight limits (48,000 lb under the
  Federal Bridge Formula).
- Hard hat protection from impact and electric shock, and its classes;
  bump caps.
- Protective eyewear and hearing protection rules for power tool use.
