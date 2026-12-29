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
  inventory.tsv                every list entry -> reuse / new / link / skip
  BuildingMaterials.kif        materials and manufactured stock
  BuildingComponents.kif       structural and finish components, openings,
                               building systems
  ConstructionTools.kif        hand tools, power tools, equipment, PPE
  WordNetMappings.patch        mapping changes against the sumo repo
  tests/Buildings/BLD001.kif.tq ... BLD100.kif.tq
  tools/                       scripts, e.g. the Uniclass coverage check
                               (code only; they read Uniclass from a path
                               given on the command line)
  reports/                     validation and test-run reports
  local/                       gitignored: working lists derived from
                               Uniclass, never committed
```

The three `.kif` files depend only on existing SUMO files and on each other
in the order listed. When the work is accepted they move into
`~/workspace/sumo` (new constituents in `config.xml`, tests under
`sumo/tests/Buildings/`). Until then the repository is private.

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
physical things first. Ranking uses `Sense-count.txt` in the sumo repo
(WordNet sense frequency) and, where that has no entry, a corpus frequency
list. Every candidate is re-checked against all `.kif` files, `termFormat`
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
(documentation Plywood EnglishLanguage "&%Plywood is a sheet of
&%EngineeredWood made of thin layers of wood &%Veneer glued together, each
layer's grain at a right angle to the next. People use it for &%Sheathing,
&%Subfloor and cabinet panels. [from Wikipedia]")
(termFormat EnglishLanguage Plywood "plywood")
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
  (instance ?B Nominal2x4)
  (and
    (width ?B
      (MeasureFn 3.5 Inch))
    (thickness ?B
      (MeasureFn 1.5 Inch))))
```

(`thickness` does not exist; check `height`, `width`, `length`,
`linearExtent` and the legacy `Steel.kif` before deciding how to state it.)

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

- `sumo test tests/Buildings/` with Vampire first, then a tq-batch run over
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
| 1 | Pin the article revisions; fetch linked articles and the tools list | `sources/` |
| 2 | Inventory every list entry: existing term, action, parent, frequency rank; review the legacy SigmaKEE files; first Uniclass coverage pass (section 5.5) adds missing everyday terms | `inventory.tsv`, `reports/uniclass-coverage-1.md` |
| 3 | Materials, highest-frequency first, in batches of about ten terms, each batch validated before the next | `BuildingMaterials.kif` |
| 4 | Components and systems | `BuildingComponents.kif` |
| 5 | Tools and equipment | `ConstructionTools.kif` |
| 6 | WordNet mapping changes; second Uniclass coverage pass, which must leave no uncovered common-sense title without a stated reason | `WordNetMappings.patch`, `reports/uniclass-coverage-2.md` |
| 7 | Tests, written alongside each batch, then a full run and report | `tests/Buildings/`, `reports/` |
| 8 | Move into the sumo repository on a branch, with `config.xml` entries | sumo PR |

Commits follow AGENTS s8: no assistant, model or vendor names anywhere;
where attribution is needed the message ends with "Written with the help of
a Frontier model LLM."; each commit is checked with
`git log --format='%an %ae %cn %ce%n%B'` before pushing; only the files the
change is about are committed.

## 11. Open decisions

- **D1.** Legacy `~/.sigmakee/KBs/Cement.kif`, `Steel.kif`, `Sand.kif`: bring
  their terms (Gypsum, Rebar, cement and aggregate grades,
  `compressiveStrength`) up to standard and include them, or leave them out?
  Default in this plan: include the generally useful ones (Gypsum, Rebar,
  FlyAsh, Slag, `compressiveStrength`), skip the vendor-grade classes.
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
  complexes, systems)?
