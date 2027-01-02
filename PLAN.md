# Plan: a SUMO ontology of building materials, supplies and tools

Status: draft plan, 2026-12-28. Nothing has been formalized yet.

## 1. Goal

Extend SUMO, in SUO-KIF, with the materials, manufactured supplies,
building components and tools used to construct buildings. The starting
point is the Wikipedia article "List of building materials". Every new term
gets a complete SUMO definition (parent, documentation, termFormat, links to
related terms, and axioms that state everything the documentation says), and
the content is validated with sigma-rs and a suite of TQ test questions that
range from simple taxonomy to problems that combine unit conversion,
temporal reasoning and modality.

All work follows `~/workspace/sumo/AGENTS.md`. The sections of that file
that drive this plan are cited as (AGENTS s1) ... (AGENTS s8).

## 2. Sources and credit

Primary source:

- "List of building materials", English Wikipedia,
  <https://en.wikipedia.org/wiki/List_of_building_materials>,
  revision oldid=1386218326 (last edited 17 November 2026). Text is available
  under the Creative Commons Attribution-ShareAlike 4.0 License.

Secondary sources, fetched in phase 1 and pinned to a revision the same way:

- the Wikipedia articles each list entry links to (Plywood, Glued laminated
  timber, Rebar, Drywall, Stucco, Rammed earth, Hempcrete, and so on), for
  definitions and quantitative facts;
- "List of tools and equipment" (from the article's See also section), for
  the tools part of the ontology, restricted to construction trades;
- "List of commercially available roofing material" (See also), for roofing.

Later source, used only after the Wikipedia sources above are finished
(phase 8):

- Washington State Building Code Council, 2021 International Building Code
  insert pages (first printing),
  <https://sbcc.wa.gov/sites/default/files/2023-04/2021%20IBC%20Insert%20Pages%201st%20Printing_0.pdf>.
  It is to be read for the code provisions that building components must
  meet, such as stair rise and tread limits, which become `BuildingCode`
  limits and norm tests. Its license is checked before any text is used:
  the IBC base text is the International Code Council's copyrighted work,
  so unless the license allows more, provisions are restated in our own
  words with a citation of the section, and no code text is copied.

Test-question sources, used after the IBC provisions are formalized
(phase 9). These are contractor-license and ICC certification practice
exams, a guide to which code and material facts real exams ask about, and
how hard the questions are:

- Building Code Academy, free practice tests
  <https://buildingcodeacademy.org/free-practice-test> and the practice
  questions blog <https://buildingcodeacademy.org/blog/free-icc-practice-questions>
  (2024 IBC and IRC, with worked calculations);
- Building Code Masters, sample quizzes and PDF practice tests with code
  section citations
  <https://www.buildingcodemasters.com/post/free-icc-certifications-practice-test-2026-10-000-questions>;
- Keystone Inspector Prep, B3 Building Plans Examiner practice test, 2021
  IBC <https://keystoneinspectorprep.com/pages/free-icc-b3-practice-test-2021>;
- GoConqr, ICC Building Codes and Standards (BC) exam quick check
  <https://www.goconqr.com/en/exams/us/icc-building-codes-and-standards-examination/>;
- Livesay Consulting, 2021 IBC chapter tests (5 free questions for each of
  33 chapters) <https://tests.livesayconsulting.com/quiz/IBC-2021>;
- ICC Digital Codes, free view-only IBC text for checking answers
  <https://codes.iccsafe.org/content/IBCSTC2021P1> (the Study Companion
  questions themselves are paid and are not used).

These practice questions are other people's copyrighted work. They are
used only to choose topics and difficulty. Each TQ is written from scratch
as a SUMO scenario, with its answer checked against the code section it
cites. No question, answer or explanation is copied, and the sites' terms
of use are read before any of them are used.

Uniclass 2015 (the October 2026 release, held locally in
`~/Downloads/uniclass-all-2026-10`) is **not** a source. Its license forbids
derivatives, so it is used only as a coverage check (section 5.5). No
Uniclass text, code, title, definition or hierarchy is copied into any file
in this repository, and none shapes the taxonomy.

Credit rules:

- Every documentation string that uses or adapts Wikipedia text ends with
  `[from Wikipedia]`, the convention already used in `USNavyEquipment.kif`.
- Each `.kif` file header names the article(s) and revision ids, says that
  documentation marked `[from Wikipedia]` uses or adapts Wikipedia text
  available under CC BY-SA 4.0, and keeps the standard SUMO header (GPL
  notice, `Author: Adam Pease`, the Niles & Pease 2001 and Pease 2011
  citation request), copied from `ElectricalEngineering.kif` (AGENTS s5).
- Quantitative facts taken from an article (for example the actual size of a
  nominal 2x4) are cited in the documentation of the term that carries them.
- Documentation strings are paraphrased and shortened rather than pasted;
  SUO-KIF strings take no backslash escapes, so inner quotes become single
  quotes (AGENTS s3).

## 3. Deliverables and repository layout

```
buildings/
  PLAN.md                      this plan
  README.md
  sources/                     pinned revision ids and notes on each article
  inventory.tsv                every entry -> reuse / new / alias / skip,
                               generated by tools/phase2.sh
  curation.tsv                 hand review that overrides the draft
  BuildingMaterials.kif        materials and manufactured stock     [*]
  BuildingComponents.kif       structural and finish components,    [*]
                               openings, building systems
  ConstructionTools.kif        hand tools, power tools, equipment,  [*]
                               PPE
  WordNetMappings.patch        mapping changes against sumo         [*]
  tests/Buildings/BLD001.kif.tq ... BLD185N.kif.tq                  [*]
  tools/                       scripts, e.g. the Uniclass coverage check
                               (code only; they read Uniclass from a path
                               given on the command line)
  notes/                       follow-on work, e.g. deferred Uniclass terms
  reports/                     validation and test-run reports
  local/                       gitignored: working lists derived from
                               Uniclass, never committed
```

[*] Moved into the sumo repository in phase 10 (ontologyportal/sumo PR 815):
the `.kif` files to its root, the tests to `tests/Buildings/`, and the
WordNet mapping changes applied to `WordNetMappings/`.

The three `.kif` files depend only on existing SUMO files and on each other
in the order listed. They now live in the sumo repository, as constituents
with tests under `tests/Buildings/`; this repository is public and keeps the
documents the work was based on.

## 4. What SUMO already has (reuse, do not duplicate)

A first survey of every `.kif` file in `~/workspace/sumo` (including
`development/`) and `~/.sigmakee/KBs`, by class name and by `termFormat`
string, found these terms. They are reused as they are, and new terms hang
under them (AGENTS s1).

| List entry | Existing SUMO term | File |
|---|---|---|
| Concrete | `Concrete` (Artifact, Mixture) | Economy.kif |
| Cement | `Cement` | Economy.kif |
| Brick | `Brick` (BoardOrBlock) | Mid-level-ontology.kif |
| Lumber, dimensional lumber | `Lumber`, `Timber`, `WoodProduct` | Economy.kif |
| Wood | `Wood` | Mid-level-ontology.kif |
| Steel | `Steel` (MetallicAlloy) | Mid-level-ontology.kif |
| Glass, Plastics | `Glass`, `Plastic` | Mid-level-ontology.kif |
| Marble, Stone | `Marble`, `Stone` (Rock) | Geography.kif |
| Sand, Gravel, Clay | `Sand`, `Gravel`, `Clay` | Geography.kif, Mid-level |
| Paint | `Paint` (SolMixture) | Mid-level-ontology.kif |
| Wallpaper | `Wallpaper` (ArtWork) | Mid-level-ontology.kif |
| Veneer | `Veneer` | Mid-level-ontology.kif |
| Carpet | `Rug` (Fabric), `HandwovenCarpet` | Mid-level-ontology.kif |
| Bamboo | `Bamboo` (check: may be the plant/food only) | Food.kif |
| Hemp | `HempFiber` | development/Society.kif |
| Asphalt | `Asphalt` | Economy.kif |
| Doors | `Door` | Mid-level-ontology.kif |
| Door hardware | `Hinge`, `Lock` | Mid-level-ontology.kif |
| Windows, skylight | `Window`, `Skylight` | Mid-level-ontology.kif |
| Roofs, walls, floors, ceilings | `Roof`, `Wall`, `Floor`, `Ceiling` | Mid-level-ontology.kif |
| Stairway, ladder | `Stairway`, `Ladder` | Mid-level-ontology.kif |
| Balcony, porch, fence, garage | `Balcony`, `Porch`, `Fence`, `Garage` | Mid-level-ontology.kif |
| Elevator | `Elevator` | Mid-level-ontology.kif |
| Trusses | `Truss` (check: defined in an electrical sense?) | ElectricalEngineering.kif |
| Plugs, sockets | `ElectricalPlug`, `ElectricalOutlet` | Mid-level-ontology.kif |
| Switches | `SwitchDevice` | Mid-level-ontology.kif |
| Circuit breaker | `CircuitBreaker` | ElectricalEngineering.kif |
| Electrical wiring | `Wire` | Mid-level-ontology.kif |
| Plumbing fixtures | `Toilet`, `Faucet` | Mid-level, engineering.kif |
| HVAC | `CentralHeatingSystem`, `AirConditioner`, `HeatingDevice` | HouseholdAppliances.kif |
| Fire suppression | `FireSprinklerSystem`, `FireExtinguisher`, `FireAlarm` | Mid-level-ontology.kif |
| Security systems | `SecurityAlarm`, `SecurityDevice` | Mid-level-ontology.kif |
| Furnishings | `Furniture`, `Tableware`, `ChestOrCabinet` | Mid-level-ontology.kif |
| Thermal protection | `InsulatorSubstance` | engineering.kif |
| Adhesives | `Glue` | Mid-level-ontology.kif |
| Fasteners | `Nail`, `Screw`, `Bolt`, `Clamp`, `Anchor`, `Tape` | Mid-level, Cars.kif |
| Tools | `HandTool`, `Hammer`, `Saw`, `Drill`, `Screwdriver`, `Wrench`, `Pliers`, `Shovel`, `Scissors`, `Knife`, `Ruler`, `Thermometer` | Mid-level, Cars.kif, Objects.kif |
| Equipment | `Crane`, `MaterialHandlingEquipment` | Mid-level-ontology.kif |
| PPE | `Helmet`, `Glove`, `Respirator` | Cars.kif, Mid-level |
| Construction (process) | `Constructing`, `Building`, `BuildingLevel` | Merge.kif, Mid-level |

Units, processes and modal attributes the tests rely on all exist:
`Meter`, `Centimeter`, `Millimeter`, `Inch`, `FootLength`, `YardLength`,
`SquareMeter`, `SquareFoot`, `CubicFoot`, `Liter`, `UnitedStatesGallon`,
`Kilogram`, `PoundMass`, `MetricTon`, `Pascal`, `Newton`, `CelsiusDegree`,
`FahrenheitDegree`, `DayDuration`, `WeekDuration`, `HourDuration`;
`Drying`, `Freezing`, `Combustion`, `Cutting`, `Painting`, `Attaching`,
`Measuring`, `Repairing`, `Destruction`; `Flammable`, `Fragile`, `Rigid`,
`Solid`; `Possibility`, `Necessity`, `Obligation`, `Permission`,
`Prohibition`, `Likely`, `Unlikely`, `Legal`, `Illegal`.

### Name collisions to handle

- `Mortar` is a `Weapon`. Masonry mortar needs its own name
  (`MasonryMortar`), with `(disjoint MasonryMortar Mortar)` and a
  documentation note on both senses.
- `Lime` is a `CitrusFruit`. Building lime is a chemical; check
  `Elements&Molecules.kif` for calcium oxide / calcium hydroxide before naming
  anything.
- `Column` must not collide with `SpinalColumn` / `SteeringColumn`; use
  `StructuralColumn`.
- `Stud`, `Beam`, `Truss`, `Molding` have unrelated senses; check each
  `Truss` definition before reusing it.

### Legacy SigmaKEE files

`~/.sigmakee/KBs/Cement.kif`, `Steel.kif` and `Sand.kif` (2020) are not in the
sumo repository and not in `config.xml`, but they define `Gypsum`, `FlyAsh`,
`Slag`, `Clinker`, `Rebar`, cement grades, ready-mix concrete grades,
`compressiveStrength`, aggregate sizes (`Aggregate10mm` ...) and washed /
unwashed sand. AGENTS s1 requires that these be searched, so they are
candidates for reuse: phase 2 reviews them term by term and either brings
the good definitions into `BuildingMaterials.kif` (completing them to the
AGENTS s2 standard and keeping the original names) or records why not. See
open decision D1.

## 5. Candidate new terms

Ranked within each group by how commonly the word is used (AGENTS s1),
physical things first. Ranking uses the WordNet 3.0 tag count of the
phrase's physical sense, then its count in the Brown, Gutenberg and Reuters
corpora (`tools/phrase_freq.py`; see `reports/phase2-inventory.md`).
`inventory.tsv` and `curation.tsv` now hold the reviewed list; the groups
below were the starting point. Every candidate is re-checked against all `.kif` files, `termFormat`
strings and `documentation` strings before it is written, since the survey
above was by name and synonym only.

### 5.1 Materials (BuildingMaterials.kif)

- Class roots: `BuildingMaterial` (a `Substance` or stock whose purpose is to
  be a `resource` of `Constructing`; check first whether a role-based
  definition via `hasPurpose` is enough without a class).
- Concrete family: `ReinforcedConcrete`, `PrecastConcrete`,
  `ConcreteBlock` (CMU, cinder block), `Hempcrete`, `Urbanite`.
- Masonry: `MasonryMortar`, `Grout`, `Adobe` / `MudBrick`,
  `CompressedEarthBlock`, `RammedEarth`, `GlassBrick`, `TerraCotta`,
  `ArtificialStone`, `Staff` (the artificial stone; check the name).
- Wood: `EngineeredWood`, `DimensionalLumber`, `TreatedLumber`, `Plywood`,
  `OrientedStrandBoard`, `GluedLaminatedTimber` (glulam),
  `ParallelStrandLumber`, `Shiplap`, `TongueAndGrooveBoard`.
- Metals: `StructuralSteel`, `ColdFormedSteel`, `WireRope`, sheet metal
  roofing (`CopperRoofing` only if a class is needed).
- Finishes: `Plaster`, `GypsumBoard` (drywall, gyp-board), `Stucco`,
  `CementRender`, `CeramicTile`, `QuarryTile`, `Paver`, `Mosaic` (check
  ArtWork), `Terrazzo`, `WoodStain`, `Shingle`.
- Envelope and protection: `BuildingInsulation`, `HouseWrap`,
  `VaporBarrier`, `ConformalCoating` (likely out of scope; electronics).
- Attributes: water resistance, fire resistance, load bearing, if no existing
  attribute covers them.

### 5.2 Components and systems (BuildingComponents.kif)

- Framing: `Joist`, `Rafter`, `WallStud`, `Beam`, `IBeam`,
  `StructuralColumn`, `Purlin`, `Sheathing`, `Subfloor`, `Mezzanine`.
- Trim: `Molding`, `Baseboard`, `ChairRail`, `DoorCasing`, `WindowSill`.
- Metal fabrications: `Railing`, `Grating`, `StrutChannel`.
- Openings: `CasementWindow`, `DoubleHungWindow`, `BayWindow`, `Dormer`,
  `CurtainWall`, `SlidingGlassDoor`, `GarageDoor`, `FoldingDoor`,
  `PanelDoor` (stile and rail), `DoorHardware` as a grouping class over
  existing `Hinge`, `Lock` and a new `Doorknob`.
- Ceilings: `DroppedCeiling`, `CofferedCeiling`.
- Buildings: `PrefabricatedBuilding`, `PortableBuilding`, `LogHome`,
  `TimberFrameBuilding`.
- Systems: `Escalator`, `HVACSystem`, `PlumbingFixture`, `Pipe`,
  `ElectricalWiringSystem`; all hang under existing device classes.
- Codes: `BuildingCode`, only after checking existing legal and normative
  terms (`confersNorm`, `Law`, regulation-like classes in `Law.kif` and
  `Government.kif`).
- Stairs (batch 3): `StairStep`, `StairTread`, `StairRiser` and the
  relation `stepRise`. Building codes limit the rise of a step (top of one
  tread to the top of the next), not the height of the riser board, so the
  code limit is `maximumStepRise` over `stepRise`, and BLD088 below became
  BLD049, phrased with `conforms`.

### 5.3 Tools and equipment (ConstructionTools.kif)

From "List of tools and equipment", construction trades only:
`PowerTool` (sibling of the existing `UnpoweredDevice` in Cars.kif; check
for a powered-device class first), `CircularSaw`, `NailGun`, `Trowel`,
`SpiritLevel`, `TapeMeasure`, `Chisel`, `Mallet`, `Crowbar`, `Paintbrush`,
`PaintRoller`, `Sandpaper`, `CaulkingGun` and `Caulk`, `Wheelbarrow`,
`Scaffold`, `ConcreteMixer`, `Excavator`, `Bulldozer`, `HardHat` (under
`Helmet`), `SafetyGoggles`.

### 5.5 Coverage cross-check against Uniclass 2015

Goal: every common-sense entity that Uniclass mentions is either an existing
SUMO term or a term in this ontology. Uniclass content is only read, never
used (no-derivatives license).

**Which tables.** The check covers the tables of physical things:
Materials (Ma), Tools and equipment (TE), Products (Pr), Elements/functions
(EF), and, subject to decision D6, Spaces/locations (SL), Entities (En),
Complexes (Co) and Systems (Ss). Activities, roles, project management,
risk, form of information and CAD tables are not about physical things and
are skipped.

**What counts as common-sense.** A title counts when it is an English noun
(or noun compound) that WordNet 3.0 lists as a lemma. A first count over the
October 2026 files, made with the stdlib xlsx reader in `tools/`, gives the
scale:

| Table | Titles | WordNet lemma, SUMO exact (`=`) | WordNet lemma, SUMO broader (`+`) | Compound, head noun in WordNet | No WordNet match |
|---|---|---|---|---|---|
| Ma | 447 | 35 | 151 | 222 | 39 |
| TE | 880 | 20 | 109 | 715 | 36 |
| Pr | 8504 | 70 | 355 | 7577 | 502 |
| EF | 231 | 13 | 44 | 171 | 3 |
| SL | 1158 | 25 | 128 | 991 | 14 |
| En | 630 | 13 | 71 | 535 | 11 |
| Co | 422 | 24 | 34 | 362 | 2 |
| Ss | 2723 | 6 | 7 | 2704 | 6 |

The counts use the first WordNet sense and naive singularization, so they
are estimates for sizing only. Roughly 1,100 titles are everyday nouns, about
200 already have an exact SUMO term, and about 900 map only to a broader SUMO
class. Those 900 are the main gap candidates.

**How each title is resolved.**

1. *Exact lemma, exact SUMO mapping*: covered. Confirm the SUMO term really
   means the building sense (not, say, `Mortar` the weapon).
2. *Exact lemma, broader SUMO mapping*: search SUMO as in section 1 of
   AGENTS.md. If SUMO has the concept but WordNet is unmapped, fix the
   mapping. Otherwise it is a new-term candidate, ranked by frequency with the
   others in section 5.
3. *Compound title* (material or modifier plus a head noun, like a steel
   joist): covered compositionally when the head noun and the modifier are
   both in SUMO or this ontology, for example
   `(and (instance ?J Joist) (material Steel ?J))`. It needs a term of its
   own only when the compound has a meaning or properties its parts do not
   give, and then it goes through step 2.
4. *No WordNet match*: mostly trade names, standards-specific or
   specification-level classes. Read by hand; keep only what a person would
   name in everyday speech.

**What gets recorded.** The working list (titles and codes) lives in the
gitignored `local/` directory. The committed coverage report gives only
counts and SUMO term names or WordNet lemmas, never Uniclass titles, codes
or wording. New terms are defined from SUMO, WordNet and Wikipedia text
only; a Uniclass title can tell us a concept is missing, but never how to
define it.

**When.** One pass in phase 2, which adds candidates to `inventory.tsv`.
A second pass after phase 5 must show zero uncovered common-sense titles in
the tables in scope, or a written reason for each one left out.

### 5.6 Out of scope (link only)

Furnishings, glassware, tableware, telecommunications equipment and the
"Specialties" catalog group are already covered or are not building
materials; they are linked from documentation where relevant, not extended.
MasterFormat divisions are abstract classification and come last if at all
(open decision D4).

## 6. How each term is formalized

Every new term gets all seven parts of AGENTS s2. The patterns below are the
templates; each draft is reviewed claim by claim against its documentation
(AGENTS s3) so the prose says no more than the axioms.

**Parent, documentation, termFormat, links.**

```
(subclass Plywood EngineeredWood)
(documentation Plywood EnglishWrittenLanguage "&%Plywood is a sheet of
&%EngineeredWood made of thin layers of wood &%Veneer glued together, each
layer's grain at a right angle to the next. People use it for &%Sheathing,
&%Subfloor and cabinet panels. [from Wikipedia]")
(termFormat EnglishWrittenLanguage Plywood "plywood")
(disjoint Plywood OrientedStrandBoard)
```

**Structure and composition** (what the documentation says it is made of).

```
(=>
  (instance ?P Plywood)
  (exists (?V1 ?V2 ?G)
    (and
      (instance ?V1 Veneer)
      (instance ?V2 Veneer)
      (instance ?G Glue)
      (not
        (equal ?V1 ?V2))
      (part ?V1 ?P)
      (part ?V2 ?P)
      (part ?G ?P))))
```

**Human use** (AGENTS s2.7): a conditional `hasPurpose` with a `Human`
agent, plus `typicalPart` for the usual whole.

```
(=>
  (instance ?P Plywood)
  (hasPurpose ?P
    (exists (?C ?H ?S)
      (and
        (instance ?C Constructing)
        (instance ?H Human)
        (agent ?C ?H)
        (resource ?C ?P)
        (instance ?S Sheathing)
        (result ?C ?S)))))
```

**Quantities**, with existing units and `MeasureFn`, so the tests can
convert units. For example, a nominal 2x4 is actually 1.5 by 3.5 inches:

```
(=>
  (and
    (instance ?B TwoByFour)
    (attribute ?B Dry)
    (attribute ?B Smooth))
  (exists (?LT ?LW)
    (and
      (instance ?LT LengthMeasure)
      (instance ?LW LengthMeasure)
      (equal ?LT
        (MeasureFn 1.5 Inch))
      (equal ?LW
        (MeasureFn 3.5 Inch))
      (thickness ?B ?LT)
      (width ?B ?LW))))
```

A measure is bound to a variable typed `LengthMeasure` and equated to the
`MeasureFn` term, as `USNavyEquipment.kif` does. `MeasureFn`'s declared
range, `PhysicalQuantity`, is too broad for `width`'s domain, and
`sumo validate` rejects the direct form. `thickness` is new, a subrelation of
`linearExtent` (batch 1).

**Time**: curing, drying, service life and corrosion over time, with
`WhenFn`, `duration`, `BeginFn`, `EndFn`, `holdsDuring` and `earlier`. For
example, concrete strength is conventionally specified at an age of 28 days:

```
(=>
  (and
    (instance ?K Concrete)
    (designStrengthAge ?K ?D))
  (equal ?D
    (MeasureFn 28 DayDuration)))
```

**Modality** (AGENTS s2): what can happen, as `ShortCircuit` does.

```
(=>
  (instance ?L Lumber)
  (modalAttribute
    (exists (?F)
      (and
        (instance ?F Combustion)
        (patient ?F ?L)))
    Possibility))
```

Because FOF and TFF drop formula arguments (AGENTS s7), every rule that a
test needs under `holdsDuring`, `modalAttribute`, `hasPurpose`, `believes`
or `knows` also gets an untimed "snapshot" version, such as
`(=> (instance ?L Lumber) (attribute ?L Flammable))`, and the modal
originals are tested in THF.

**Differences from neighbours** (AGENTS s2.6): `disjoint` or `partition`
among siblings (Plywood / OSB / glulam / PSL; gypsum board / plaster /
stucco), plus at least one distinguishing axiom per sibling pair, which the
negative-control tests then exercise.

**Prover pitfalls handled up front** (AGENTS s7): explicit
`(not (equal A B))` where distinctness matters; composed rules where a
two-rule chain would time out; `SingleValuedRelation` stated directly as an
equality rule; no `MeasureFn` arithmetic that needs TFF to multiply unless
the test is marked `(minLang tff)` with a long `time`.

## 7. WordNet mappings (AGENTS s6)

For each new term, search `WordNetMappings/WordNetMappings30-*.txt` by every
word of the term and its `termFormat` strings (plywood, drywall,
plasterboard, wallboard, glulam, joist, rafter, trowel, spirit level, ...).
Where a synset is exactly the new concept, change its final token to
`&%NewTerm=`; where the new term is a closer parent, to `&%NewTerm+`. Only
the final token changes, the current mapping is confirmed first, and the
target is checked to be defined. Changes are kept as a patch against the
sumo repo until the files move there.

## 8. Validation

1. `sumo validate` on each new file on top of the full KB (`config.xml`
   constituents reloaded first, not a stale `sumo.lmdb`); fix every error and
   warning.
2. A script that lists, for every term, the `&%` terms its documentation
   names that never appear in an axiom with it, allowing one intermediate
   term; then a hand read of what remains (AGENTS s3).
3. A check that every `&%` link resolves (allowing a trailing "s") and that
   no existing file links a term defined only in the new files.
4. An ASCII check on every file.

## 9. Test questions

About 100 TQs, `tests/Buildings/BLD001.kif.tq` onward, in the format used by
`sumo/tests/Pharmacology` and `sumo/tests/NavyEquipment`: a header comment
with the derivation and expected result, then `note`, `category`, `time`,
`minLang` where needed, the `file` lines, any scenario facts, one `query`
and one `answer`.

### 9.1 Difficulty tiers

| Tier | Count | What it exercises | Example |
|---|---|---|---|
| 1 Taxonomy | 12 | subclass chains, disjointness | every glulam beam is a wood product |
| 2 Structure and use | 14 | composition, `typicalPart`, purpose snapshots | every plywood sheet has two distinct veneers |
| 3 Units | 16 | one conversion, then chained conversions | a 2x4 is 8.89 cm wide; a 4x8 ft sheet is 2.97 square meters |
| 4 Time | 14 | durations, ordering, `holdsDuring` | concrete poured on day D is not at design strength on day D+7 |
| 5 Modality | 12 | `Possibility`, `Likely`, `Obligation`, `Prohibition` (THF) | untreated lumber can burn; a code forbids a riser over 7.75 in |
| 6 Combined | 12 | units with time, units with norms, time with modality | a 21 cm riser violates a 7.75 in limit; 4 weeks of curing meets a 28-day age |
| Negative controls | 20 | each a copy of a tier 2-6 problem with a key premise removed or reversed | must not prove |

Every conjecture is closed: `(forall (?X ...) ...)` with the types of its
variables stated, because sigma-rs 2.4.5 types every translated rule
(AGENTS s7). Scenario constants that must differ are asserted distinct.

### 9.2 Sample problems (drafts)

Tier 3, single unit conversion:

```
;; BLD031 -- a nominal 2x4 is 8.89 centimeters wide
;;
;; Derivation: Nominal2x4 width is 3.5 Inch (BuildingMaterials.kif);
;; Inch -> Meter and Centimeter -> Meter equalities (Merge.kif);
;; 3.5 * 0.0254 m = 0.0889 m = 8.89 cm.
;; Expected: Theorem.

(note BLD031)
(category Buildings-units)
(minLang tff)
(time 300)
(file Merge.kif)
(file Mid-level-ontology.kif)
(file Economy.kif)
(file BuildingMaterials.kif)

(instance Stud1 Nominal2x4)

(query
  (width Stud1
    (MeasureFn 8.89 Centimeter)))
(answer yes)
```

Tier 5, modality (THF), with its negative control:

```
;; BLD061 -- it is possible for a piece of lumber to burn
;; Derivation: the Lumber Possibility-of-Combustion rule.
;; Expected: Theorem.  Negative control BLD061N: same query about a
;; ConcreteBlock, for which no such rule exists. Expected: not proved.

(note BLD061)
(category Buildings-modal)
(minLang thf)
(time 120)
(file Merge.kif)
(file Mid-level-ontology.kif)
(file Economy.kif)
(file BuildingMaterials.kif)

(query
  (forall (?L)
    (=>
      (instance ?L Lumber)
      (modalAttribute
        (exists (?F)
          (and
            (instance ?F Combustion)
            (patient ?F ?L)))
        Possibility))))
(answer yes)
```

Tier 6, units with a norm. The code is a scenario constant, not a claim
about any real jurisdiction:

```
;; BLD088 -- a 21 cm stair riser meets the condition a code prohibits
;;
;; Derivation: Code1 prohibits building a riser higher than 7.75 Inch;
;; Centimeter and Inch -> Meter equalities (Merge.kif) give
;; 21 cm = 8.27 in > 7.75 in, so Riser1 satisfies the antecedent of the
;; prohibited formula.  A harder variant (BLD089) asks for the
;; Prohibition of Riser1's construction itself, through a bridging rule
;; from confersNorm to modalAttribute.
;; Expected: Theorem.

(note BLD088)
(category Buildings-combined)
(minLang thf)
(time 300)
(file Merge.kif)
(file Mid-level-ontology.kif)
(file BuildingComponents.kif)

(instance Code1 BuildingCode)
(instance Riser1 StairRiser)
(height Riser1
  (MeasureFn 21 Centimeter))
(confersNorm Code1 Prohibition
  (forall (?R ?N)
    (=>
      (and
        (instance ?R StairRiser)
        (height ?R
          (MeasureFn ?N Inch))
        (greaterThan ?N 7.75))
      (exists (?C)
        (and
          (instance ?C Constructing)
          (result ?C ?R))))))

(query
  (exists (?N)
    (and
      (height Riser1
        (MeasureFn ?N Inch))
      (greaterThan ?N 7.75))))
(answer yes)
```

Tier 4, time with units:

```
;; BLD072 -- four weeks of curing reaches the design-strength age
;; Derivation: designStrengthAge is 28 DayDuration; WeekDuration is
;; 7 DayDuration (Merge.kif); 4 weeks = 28 days.
;; Expected: Theorem.
```

The final wording of each sample depends on the terms chosen in phase 2;
these show the shape and the difficulty spread, not final axioms.

### 9.3 Running and judging

- `sumo test --backend subprocess tests/Buildings/` with Vampire first (this
  installation's default backend is the native prover), then a tq-batch run over
  all provers, Leo-III included (AGENTS s7).
- Every Theorem / Unsatisfiable result is checked for the negated conjecture
  among the proof's leaves. Proofs without it are reported separately as
  ContradictoryAxioms and never counted as passes.
- Every negative control must fail to prove; one that proves points at an
  over-general axiom, which is fixed in the `.kif`, not in the test.
- Timeouts are diagnosed from the TPTP (`sumo ask -k` / `sumo test -k`)
  before the prover is blamed.
- Runs expected to exceed five minutes are announced with the current time,
  the expected duration and the finish time.

## 10. Phases

| Phase | Work | Output |
|---|---|---|
| 0 | Private repository, this plan | `buildings` on GitHub (done) |
| 1 | Pin the article revisions; fetch linked articles and the tools list | `sources/` (done; linked-article revisions pinned, texts read per term in phases 3-5) |
| 2 | Inventory every list entry: existing term, action, parent, frequency rank; review the legacy SigmaKEE files; first Uniclass coverage pass (section 5.5) adds missing everyday terms | `inventory.tsv`, `curation.tsv`, `reports/phase2-inventory.md`, `reports/legacy-sigmakee-review.md`, `reports/uniclass-coverage-1.md` (done; tier 1 reviewed, tiers 2 and 3 reviewed batch by batch in phases 4 and 5) |
| 3 | Materials, highest-frequency first, in batches of about ten terms, each batch validated before the next | `BuildingMaterials.kif` (batch 1, engineered wood and dimensional lumber: `reports/batch1.md`; batch 2, concrete, masonry and wood decay: `reports/batch2.md`; batch 4, gypsum, plaster, stucco and gypsum board, with lath in `BuildingComponents.kif`: `reports/batch4.md`; batch 6, roofing materials and service life, with metal roofs in `BuildingComponents.kif`: `reports/batch6.md`; batch 7, tiles, grout, terrazzo and pavers, with floor coverings, carpet and linoleum in `BuildingComponents.kif`: `reports/batch7.md`; batch 10, insulation, housewrap, vapor barriers and R-values: `reports/batch10.md`) |
| 4 | Components and systems | `BuildingComponents.kif` (batch 3, framing members, subfloors, stairs and building codes: `reports/batch3.md`; batch 5, columns, headers, sill plates, purlins, I-beams and foundations, with planks and structural steel in `BuildingMaterials.kif`: `reports/batch5.md`; batch 8, windows, doors and door hardware: `reports/batch8.md`; batch 9, trim, railings and handrail height limits: `reports/batch9.md`; batch 11, plumbing, ducts, HVAC, wiring and escalators, with galvanized steel in `BuildingMaterials.kif`: `reports/batch11.md`) |
| 5 | Tools and equipment | `ConstructionTools.kif` (batch 12, hammers, chisels, saws, power tools, levels, tape measures, crowbars, wheelbarrows, sawhorses and scaffolds: `reports/batch12.md`; batch 13, nail guns, jackhammers, painting tools, abrasives, sealants and caulk, concrete mixers, excavators, bulldozers and hard hats: `reports/batch13.md`; batch 14, axes, rasps, workbenches, vises, tarpaulins, dump trucks, forklifts, stepladders, table saws, drill presses, sanders, calipers and wrenches: `reports/batch14.md`; batch 15, chain saws, band saws, jigsaws, miter saws, grinders, sledgehammers, ball-peen hammers, adzes, awls, spokeshaves, snips, utility knives, plumb bobs and chalk lines: `reports/batch15.md`; batch 16, hatchets, splitting mauls, pickaxes, mattocks, coping and hole saws, bolt and glass cutters, putty knives, hammer drills, impact wrenches, cold chisels, heat guns, laser levels and try squares: `reports/batch16.md`; batch 17, reciprocating, scroll, back and bow saws, miter boxes, pipe and tile cutters, steel and combination squares, impact drivers, rotary tools, belt sanders, Pulaskis, blowtorches and tongs: `reports/batch17.md`; batch 18, speed squares, cat's paws, dead-blow hammers, froes, card scrapers, gimlets, earth augers, core drills, routers, lug wrenches, nut drivers, fish tapes, concrete floats, concrete vibrators and oscillating multi-tools: `reports/batch18.md`; batch 19, dust masks, face shields, goggles, welding helmets, earplugs, earmuffs, knee pads, cut-resistant gloves, steel-toe boots, first aid kits, infrared thermometers, measuring wheels, laser rangefinders and bull's eye levels: `reports/batch19.md`; batch 20, tower and mobile cranes, winches, aerial work platforms, telehandlers, wheel, backhoe and skid-steer loaders, road rollers, motor graders, asphalt pavers, trenchers, pile drivers, concrete pumps and air compressors: `reports/batch20.md`; batch 21, wire strippers and cutters, crimping tools, voltage testers, stud finders, conduit benders, extension cords, pipe, basin and socket wrenches, drain snakes, staples, staple guns, hot glue guns and cutting torches: `reports/batch21.md`; batch 22, carpenter's braces, gouges, hand and block planes, broadaxes, burnishers, biscuit joiners, billhooks, bark spuds, punches, burins, cold and concrete saws, breaker bars and tire irons: `reports/batch22.md`) |
| 6 | WordNet mapping changes; second Uniclass coverage pass, which must leave no uncovered common-sense title without a stated reason | `WordNetMappings.patch`, `reports/uniclass-coverage-2.md` |
| 7 | Tests, written alongside each batch, then a full run and report | `tests/Buildings/`, `reports/` |
| 8 | Building code provisions from the Washington State 2021 IBC insert pages (section 2), after the Wikipedia sources are done: code limits on the components already formalized, with norm and unit tests | `BuildingComponents.kif` additions, tests, `reports/` |
| 9 | Test questions modeled on contractor-license and ICC practice exams (section 2): topics and difficulty taken from the exams, every TQ written from scratch and checked against the cited code section | `tests/Buildings/`, `reports/` |
| 10 | Move into the sumo repository on a branch, with `config.xml` entries | ontologyportal/sumo PR 815 (the three `.kif` files, `tests/Buildings/`, the WordNet mappings) and ontologyportal/sigma-rs PR 325 (the sigmakee.dev Full SUMO preset); `config.xml` is not tracked in sumo, so the three constituents were added to the local one and listed in the PR for deployed configs |

Commits follow AGENTS s8: no assistant, model or vendor names anywhere;
where attribution is needed the message ends with "Written with the help of
a Frontier model LLM."; each commit is checked with
`git log --format='%an %ae %cn %ce%n%B'` before pushing; only the files the
change is about are committed.

## 11. Open decisions

- **D1.** Legacy `~/.sigmakee/KBs/Cement.kif`, `Steel.kif`, `Sand.kif`: bring
  their terms (Gypsum, Rebar, cement and aggregate grades,
  `compressiveStrength`) up to standard and include them, or leave them out?
  Default applied 2026-12-28: include the generally useful ones (Gypsum,
  Rebar, FlyAsh, Slag, Clinker, SiliconFume, Rubble, `compressiveStrength`),
  skip the grade classes; see `reports/legacy-sigmakee-review.md`.
- **D2.** Final home: three new constituents in the sumo repo (default), or
  additions to `Mid-level-ontology.kif` / `Economy.kif`?
- **D3.** Add `tests/Buildings` to tq-batch `sources.conf` once the tests
  are stable?
- **D4.** Formalize the CSI MasterFormat divisions, or leave them out?
- **D5.** Number of TQs: about 100 by default. The Uniclass check may add
  several hundred terms; if so, about one TQ per five new terms, with the
  tier mix in section 9.1 kept.
- **D6.** Uniclass coverage scope: only Ma, TE, Pr and EF (materials,
  tools, products, elements; the default, which matches "supplies,
  materials and tools"), or also SL, En, Co and Ss (rooms, building types,
  complexes, systems)? Default applied 2026-12-28: Ma, TE, Pr and EF.
- **D7.** Decided 2026-12-28: building-related coverage-check lemmas are
  formalized here; the 339 that are not building-related are `deferred` in
  `curation.tsv` and listed for later work in
  `notes/non-building-uniclass.md`. The second coverage pass counts a
  deferred lemma as recorded with a reason. That leaves 454 building-related
  tier-3 lemmas, to be reviewed and formalized batch by batch.
