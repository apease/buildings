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
| `Abrasive` | class | `Substance` | purpose: the instrument of a `Removing` of a `superficialPart` of an object |
| `Sandpaper` | class | `Artifact`, `CorpuscularObject` | an `Abrasive` superficial part on `Paper` or `Fabric`; purpose: a `SurfaceChange`; likely `Smoothing` |
| `Sealant` | class | `Substance` | purpose: partially fills (`partiallyFills`) a `HoleRegion` so that no `Fluid` passes through it |
| `Caulk` | class | `Sealant` | `Pliable`; purpose: fills a hole in a `StationaryArtifact` |
| `CaulkingGun` | class | `Device` | purpose: puts `Caulk` from a `Container` into a hole; not a `HandTool`, since some are worked by a motor or compressed air |
| `ConcreteMixer` | class | `Machine` | purpose: combining `Cement`, `Sand` or `Gravel` and `WaterSolution` into `Concrete`; likely a rotating drum (`Container`) |
| `mixingDrumSpeedLimits`, `agitatingDrumSpeedLimits` | relations | | `Policy`, two speeds; a drum turning (`RotationFn`) outside the range does not `conforms` (revision) |
| `concretePlacementTimeLimit` | relation | | `Policy`, `TimeDuration`; concrete poured later than the limit after it was loaded into a mixer, compared in any unit, does not `conforms` |
| `Excavator` | class | `LandVehicle`, `PoweredVehicle` | a bucket (`Container`); purpose: `Digging`; possibly on a `ContinuousTrack`, possibly not |
| `TrackedVehicle` | class | `LandVehicle` | has a `ContinuousTrack` part (revision) |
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

## Revisions after review

Two definitions from batch 12 said more in their documentation than their
axioms stated, and were completed:

- **`HammerHead`.** Its documentation says the head strikes the work, but
  no axiom gave it a purpose. It now has one: to be the instrument of an
  `Impacting` (SUMO's process for sudden, forceful contact, such as
  striking). When a `Hammer` drives a `Nail`, a head of the hammer strikes
  that nail in an `Impacting` subprocess. The head is "weighted": it is
  heavier than the hammer's `Handle`, compared in any unit. A
  `ClawHammer`'s head has a part (the claw) whose purpose is removing
  nails, which its documentation said and no axiom stated.
- **`TapeMeasure`.** Its purpose followed `Ruler`'s (a `Measuring` with a
  `LengthMeasure` as its result) and did not say what Merge.kif's
  `Measuring` rule says: that the measurer comes to know a measure of what
  is measured. The purpose now says the agent knows, at the end of the
  measuring, the `linearExtent` of the object or its `distance` from
  another object, as a `LengthMeasure`. A second rule, on the pattern of
  SUMO's `Thermometer`, says the result of measuring with a tape measure is
  a `LengthMeasure`.

- **`Abrasive`.** Its purpose spelled out a part that is in the object
  when the process begins and not when it ends; SUMO's `Removing` already
  says that of its `patient` and `origin`. The purpose is now to be the
  instrument of a `Removing` whose patient is a `superficialPart` of the
  object when it begins.
- **Concrete mixer drum speeds.** A mixer's drum is meant to turn at set
  speeds: 6 to 18 revolutions per minute while mixing and 2 to 6 while
  agitating (carrying mixed concrete). Sources: the American Concrete
  Institute FAQ on truck mixer drum speed
  (https://concrete.org/frequentlyaskedquestions.aspx?faqid=770, which
  gives 12 to 18 rpm for mixing and under 6 for agitating) and the US Navy
  equipment operator manual, chapter 14
  (https://enginemechanics.tpub.com/14081/css/Chapter-14-Miscellaneous-Equipment-383.htm),
  which also says concrete should be delivered within 1.5 hours, the
  figure in `concretePlacementTimeLimit`. No Wikipedia article gives the
  speeds. They are stated as norms, like the handrail and scaffold limits:
  `mixingDrumSpeedLimits` and `agitatingDrumSpeedLimits` (a `Policy` and
  two speeds); a mixer whose drum turns outside the range, compared in any
  unit, does not `conforms`. SUMO's `defaultMeasure` was considered and
  not used: it gives a measure of the object, not of a process, and its
  only rule uses `Unlikely`, which the modal translation does not handle
  (batch 4, BLD066). The speed of a turn is Cars.kif's `RotationFn`, in
  Cars.kif's `RevolutionsPerMinute`; this file adds that unit's conversion
  to `Hertz` (60 rpm is 1 Hz), which Cars.kif lacks. A first draft defined
  its own revolutions-per-minute unit; the search for an existing one had
  filtered out the Cars.kif lines, and WordNet's mapping of rpm to
  `&%RevolutionsPerMinute=` showed the term existed.
- **`TrackedVehicle`.** The `Excavator` documentation named tracks and
  wheels and no axiom stated either. Excavators run on tracks or on wheels,
  so it now has two `Possibility` rules: that it has a `ContinuousTrack`
  part, and that it has none. A new `TrackedVehicle` (a `LandVehicle`) has
  a `ContinuousTrack` part; `Bulldozer` and `Excavator` documentation
  refers to it. The converse (any land vehicle with a track is a tracked
  vehicle) is deliberately left out: `instance` is rigid in the modal
  translation, so it would make having tracks rigid too, collapse the
  bulldozer's "likely has tracks" into "has tracks", and make the
  excavator's two possibilities contradict each other. SUMO's
  `MilitaryTank` (Military.kif), which states its tracks directly, could
  become a `TrackedVehicle` when this file moves into SUMO. The excavator's
  boom, dipper and turning cab, which the report already listed as cut,
  were still in its documentation and are now removed.
- **`HardHat`** is a `SafetyDevice` through `Helmet` (Cars.kif), so no
  direct statement is added.
- **Link style in documentation.** Where the English word is the SUMO
  term, the link is now inline ("for &%Pushing soil") rather than
  parenthesized ("for pushing (&%Pushing) soil"), in all three files: 29
  places. The parenthesized form stays where the term name differs from
  the word ("at the front (&%FrontFn)"). Documentation strings with a line
  over 80 columns, some from earlier batches, were rewrapped.

New tests: BLD178 (a hammer driving a nail strikes it with its head),
BLD179 (a 200 g head cannot have a 0.5 kg handle), BLD179N (a 0.5 kg head
with a 200 g handle), BLD180 (measuring with a tape measure gives a
length), BLD180N (the same for a `Ruler`, which has no such rule), BLD181
(a drum mixing at 20 rpm breaks a 6 to 18 rpm limit), BLD181N (12 rpm),
BLD182 (agitating at 8 rpm breaks a 2 to 6 rpm limit), BLD183 (mixing at
0.5 Hz breaks a 6 to 18 rpm limit), BLD184 (a tracked vehicle has a
wheel), BLD185 (an excavator may have tracks) and BLD185N (an excavator
has tracks).

Runs 20261231-095658 (the hammer tests) and 20261231-102416 (the
others), all eight provers:

| Test | Expected | Proved by (checked proofs) |
|---|---|---|
| BLD178 a hammer driving a nail strikes it with its head | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD179 a 200 g head cannot have a 0.5 kg handle | Theorem | THA (101 s) |
| BLD179N a 0.5 kg head with a 200 g handle | not proved | none |
| BLD180 measuring with a tape measure gives a length | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD180N measuring with a ruler gives a length | not proved | none |
| BLD181 a drum mixing at 20 rpm breaks a 6 to 18 rpm limit | Theorem | THA |
| BLD181N a drum mixing at 12 rpm breaks it | not proved | none |
| BLD182 a drum agitating at 8 rpm breaks a 2 to 6 rpm limit | Theorem | THA |
| BLD183 a drum mixing at 0.5 Hz breaks a 6 to 18 rpm limit | Theorem | THA |
| BLD184 a tracked vehicle has a wheel | Theorem | embedded, subprocess, E, iProver, THA |
| BLD185 an excavator may have tracks | Theorem | THA |
| BLD185N an excavator has tracks | not proved | none |

All 8 positive tests have a proof that uses the negated conjecture; no
negative control was proved; tq-batch found no proof without the
conjecture. The tests the revisions could affect were rerun and keep their
results: BLD146, BLD148, BLD149, BLD150, BLD167, BLD172, BLD173 and
BLD173N (the bulldozer is still not proved to have tracks, which shows the
`TrackedVehicle` definition did not make tracks rigid). BLD149 proved on
THA-Vampire only this time (31 s); subprocess Vampire, which proved it in
117 s of its 300 s before, timed out.

## Not done in this batch

- Sledgehammers (SUMO's `Hammer` is for nails), grease guns, putty knives
  and scrapers.
- Nail sizes and gauges (23 gauge pins to 3.5 in framing nails), sandpaper
  grit sizes, and concrete truck weight limits (48,000 lb under the
  Federal Bridge Formula).
- Hard hat protection from impact and electric shock, and its classes;
  bump caps.
- Protective eyewear and hearing protection rules for power tool use.
