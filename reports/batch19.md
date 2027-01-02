# Batch 19: protective equipment and measuring instruments

Date: 2027-01-01. File: `ConstructionTools.kif` in the sumo repository
(branch `feat/buildings-batch-17`, ontologyportal/sumo PR 821, with
batches 17 and 18), the eighth tools batch of phase 5. Tests:
`tests/Buildings/BLD313` to `BLD338` in sumo, 30 files (26 positive, 4
negative controls).

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `DustMask` | class | `Mask`, `SafetyDevice` | disjoint from `Respirator`; worn, it `covers` the `Nose` and `Mouth`; purpose: the wearer does not inhale `Powder`; likely a `Paper` part |
| `FaceShield` | class | `SafetyDevice`, `WearableItem` | worn, it covers the `Face`; purpose: no `Injuring` of the face |
| `Goggles` | class | `ProtectiveEyewear` | disjoint from `FaceShield`; worn, they cover an `Eye`; purpose: nothing strikes (`Impacting`) the eye; possibly worn while using a `PowerTool` |
| `WeldingHelmet` | class | `Helmet`, `ProtectiveEyewear` | disjoint from `HardHat`; a `Lens`; worn, it covers the face; purpose: no injuring of an eye caused by `RadiatingLight` |
| `Earplug` | class | `HearingProtection` | worn, it is `partlyLocated` in an `Ear`; purpose: no `RadiatingSound` reaches the ear |
| `Earmuffs` | class | `HearingProtection` | disjoint from `Earplug`; a band connected to two cups; worn, it covers an ear and touches the `Head` |
| `KneePad` | class | `SafetyDevice`, `WearableItem` | worn, it covers the `Knee`; purpose: no injuring of the knee; likely worn while `Kneeling` |
| `CutResistantGlove` | class | `Glove`, `SafetyDevice` | purpose: no `Cutting` of the wearer's `Hand`; possibly `Steel` or `Fabric` |
| `SteelToeBoot` | class | `Boot`, `SafetyDevice` | a `Rigid` part, likely steel; purpose: no injuring of the `Foot` caused by `Falling` |
| `FirstAidKit` | class | `Container` | purpose: a `TherapeuticProcess` using what it `contains`; likely a `Bandage` |
| `InfraredThermometer` | class | `Thermometer` | measuring includes `RadiatingInfrared` from the object to it; purpose: measuring without touching (`meetsSpatially`) |
| `MeasuringWheel` | class | `MeasuringDevice` | a `Wheel` connected to a `Handle`; measuring turns the wheel; purpose: measuring a `linearExtent`; likely `Aluminum`; related to `Odometer` |
| `LaserRangefinder` | class | `MeasuringDevice` | disjoint from `TapeMeasure`; measuring includes `RadiatingLight` to the object and `Reflecting` back, in that order |
| `BullsEyeLevel` | class | `SpiritLevel` | a `DiskShaped` `Container` part; possibly part of a `Tripod` |

Existing SUMO terms reused: `Mask`, `SafetyDevice`, `Glove`, `Shoe`,
`Thermometer`, `Lens`, `Container`, `Bandage`, `Paper`, `Powder`, `Nose`,
`Mouth`, `Face`, `Eye`, `Ear`, `Head`, `Knee`, `Hand`, `Foot`, `Wheel`,
`Handle`, `Steel`, `Aluminum`, `Kneeling`, `TherapeuticProcess`,
`RadiatingInfrared` and `Tripod` (Mid-level-ontology.kif), `Respirator`,
`HearingProtection`, `ProtectiveEyewear`, `Helmet` and `Odometer`
(Cars.kif), `Boot` (WinogradTerms.kif), `WearableItem`, `wears`, `covers`,
`partlyLocated`, `meetsSpatially`, `Fabric`, `Rigid`, `Injuring`,
`Inhaling`, `Impacting`, `Cutting`, `Falling`, `RadiatingLight`,
`RadiatingSound`, `Reflecting`, `Measuring`, `Rotating`, `linearExtent`,
`DiskShaped`, `IntentionalProcess`, `causes` and `earlier` (Merge.kif), and
from this project `HardHat`, `SpiritLevel`, `TapeMeasure` and `PowerTool`.

**Much of the protective equipment was already in SUMO.** Cars.kif has
`HearingProtection`, `ProtectiveEyewear`, `Respirator`, `SafetyVest`,
`SafetyHarness` and `Helmet`, so this batch adds only their kinds.
Inventory rows for ear protection, hearing protection devices, eye
protection, high-visibility clothing and fall arrest systems now point to
those terms with action `reuse`.

**Goggles and safety glasses are one term.** Wikipedia's Goggles article
begins "Goggles, or safety glasses", and Safety glasses redirects to a
section of Glasses, so "safety glasses" is a `termFormat` of `Goggles`.

**A dust mask is not a respirator.** Wikipedia says dust masks are not
NIOSH-approved respirators and may not be used where respirators are
required, so `DustMask` is a `Mask` and `SafetyDevice` disjoint from
`Respirator`.

**`Paper` is an artifact, not a substance.** The first `DustMask` rule had
`(material Paper ?M)`, which `sumo validate` rejected, since MILO's `Paper`
is a `WoodenArtifact`; the rule now says the mask likely has a `Paper`
part.

**Left out of the axioms, and so out of the documentation:** the single
strap and filtering efficiency of a dust mask, splashes and infectious
material as separate hazards for face shields, the auto-darkening filters
and lens shades of welding helmets, the warmth earmuffs that are not
hearing protection, the hard and soft shells of knee pads, the metal mesh,
cut-and-sewn and knitted kinds of cut-resistant glove, the composite toe
caps of safety shoes, the regulations on workplace first aid kits, the
emissivity and aiming laser of infrared thermometers, the click counter
of a measuring wheel, the time-of-flight calculation of a laser
rangefinder, and the two-direction reading of a bull's eye level.

Sources: the Wikipedia articles Dust mask (revision 1307684350), Face
shield (1391751741), Goggles (1392858829), Glasses (1393488932, section
Safety, the target of Safety glasses), Welding helmet (1379093673),
Earplug (1394337527), Earmuffs (1385652740), Knee pad (1394327419),
Cut-resistant gloves (1391055348), Steel-toe boot (1375699435), First aid
kit (1391054870), Infrared thermometer (1338506388), Surveyor's wheel
(1372871412), Laser rangefinder (1390192961) and Bull's eye level
(1381847618).

Validation: on the KB of the files `ConstructionTools.kif` depends on,
`sumo validate` gives the same diagnostics with and without batch 19 (2286
errors and 5782 warnings in both; the messages differ only in their
timestamps). `checkdupes.py` finds no case-insensitive collisions,
`checkdefs.py` finds no undefined symbols or unresolved links,
`ruleaudit.py` finds no term without a rule (125 terms in the file), and
`tools/check_links.py` finds no dangling `&%` links.

WordNet: 5 noun synsets remapped in `WordNetMappings30-noun.txt`: earplug
(the protective sense), goggles, first-aid kit, welder's mask and knee pad
to the new terms with `=`. WordNet's earmuff is a cover worn for warmth,
and its rangefinder covers acoustic and optical instruments as well, so
neither was remapped. Dust mask, face shield, cut-resistant glove,
steel-toe boot, infrared thermometer, measuring wheel and bull's eye level
have no synset in WordNet 3.0.

## Test results

Run 20270101-191843 over all eight provers, with Sigma-rs's SInE selection
and tq-batch at commit `f7fd7a8`, 19:18 to 20:03.

| Test | Tier | Expected | Proved by (checked proofs) |
|---|---|---|---|
| BLD313 a dust mask is not a respirator | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD314 a dust mask covers the nose of its wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD315 a dust mask is clothing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD316 a face shield covers the face of its wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD317 goggles are a safety device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD318 goggles cover an eye of their wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD319 goggles are not a face shield | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD320 a welding helmet has a lens | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD321 a welding helmet is not a hard hat | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD322 a welding helmet covers the face of its wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD323 an earplug is in an ear of its wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD324 earmuffs are not an earplug | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD325 earmuffs have two cups joined to a band | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD326 earmuffs touch the head of their wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD327 a knee pad covers a knee of its wearer | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD327N the wearer of a knee pad is kneeling | negative | not proved | none |
| BLD328 a cut-resistant glove is clothing | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD328N a cut-resistant glove is made of steel | negative | not proved | none |
| BLD329 a steel-toe boot has a rigid part | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD330 a steel-toe boot is a shoe | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD330N a steel-toe boot has a steel part | negative | not proved | none |
| BLD331 a first aid kit likely holds a bandage | modality | Theorem | THA; see finding 2 |
| BLD331N a first aid kit holds a bandage | negative | not proved | none |
| BLD332 an infrared thermometer gets radiation from what it measures | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD333 a measuring wheel has a wheel joined to a handle | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD334 measuring with a measuring wheel turns its wheel | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD335 a laser rangefinder is not a tape measure | disjointness | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD336 a laser rangefinder sends light to what it measures | combined | Theorem | embedded, subprocess, E, cvc5, iProver, THA |
| BLD337 a bull's eye level has a round vial | structure | Theorem | embedded, subprocess, E, iProver, THA |
| BLD338 a bull's eye level is a measuring device | taxonomy | Theorem | embedded, subprocess, E, cvc5, iProver, THA |

All 26 positive tests have a proof that uses the negated conjecture; no
negative control was proved, and tq-batch found no proof without the
conjecture. THA-Vampire agrees with the expected answer on all 30. SUPr
also proved 24 positive tests and Leo-III 16 (unchecked, since they print
no proof).

## Findings

1. **Every first-order test proves on the first-order provers.** No rule
   this batch has `holdsDuring` over a formula or a `material` consequent
   that a positive test needs, so the guarded domain axiom issue of
   batches 16 and 18 does not come up; both Vampire runs, E and iProver
   prove all 25 non-modal positive tests. The rules conditioned on
   `(wears ?H ?X)` (BLD314, BLD316, BLD318, BLD322, BLD323, BLD326 and
   BLD327) take iProver 45 to 83 s; it proves most of the others in under 20 s.
2. **BLD331, the one modal positive test, proves only on THA-Vampire and
   SUPr**, as the modal tests of earlier batches do.

## Not done in this batch

- Hard hat accessories, chin straps and the ANSI classes of hard hats.
- Respirator kinds (half-face, full-face, powered air-purifying).
- Fall arrest parts: lanyards, anchors and self-retracting lifelines.
- Safety glasses with side shields as a kind of their own, and welding
  goggles.
- Digital multimeters (SUMO's `Multimeter` is in ElectricalEngineering.kif,
  which this file does not load), gas detectors and moisture meters.
