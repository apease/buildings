# Phases 1 and 2: sources and inventory

Date: 2026-12-28.

## Phase 1: sources

`sources/wikipedia.tsv` pins the three lists:

| Article | Revision | Role |
|---|---|---|
| List of building materials | 1386218326 | primary source |
| List of tools and equipment | 1390648457 | tools; construction sections only (automotive, farming, garden and sewing left out) |
| List of commercially available roofing materials | 1391628144 | roofing (the title in the article's See also redirects here) |

`sources/wikipedia-entries.tsv` holds the 791 extracted entries (list,
section, depth, link target, link text). `sources/wikipedia-linked-revisions.tsv`
holds the current revision of each of the 653 linked articles. Five targets
do not exist (Drip edge, Hand seamer, Tool vest, Woodshop (workspace) and a
Simple English link), and one is a Wiktionary link. The definitions for each
term are read from these linked articles in phases 3 to 5. Each article's
revision is cited in the file header.

`tools/phase2.sh UNICLASS_DIR` regenerates everything from the pinned
revisions.

## Phase 2: inventory

`inventory.tsv` has one row per distinct phrase, 1,661 in all. Columns:
rank, tier, phrase, action, term, parent, target file, reviewed, note,
WordNet sense, kind, corpus frequency, sense tag count, sources, linked
article and revision.

| Tier | Source | Rows | Reviewed | Draft or final `new` |
|---|---|---|---|---|
| 1 | materials and roofing lists, plus parent classes added in review | 247 | all | 135 (71 materials, 64 components) |
| 2 | tools list | 456 | none | 412 |
| 3 | Uniclass coverage gaps only | 958 | 9 | 793 |

Tier 1 actions after review: 135 new, 42 reuse, 17 alias, 18 compositional
(a parent term plus `material` covers it, such as copper roofs or concrete
roof tiles), 1 check-sense (`Bamboo`), and 34 skips (noise, processes,
abstract headings, species, a trade name, out of scope, unclear).

### Ranking

The plan called for ranking by WordNet sense counts and a corpus frequency
list. The inventory ranks within each tier by:

1. the WordNet 3.0 tag count of the phrase's physical sense (`index.sense`);
2. its count in the Brown, Gutenberg and Reuters corpora (NLTK data, about
   4 million words).

834 of the 1,661 inventory rows score zero on both, so those are in
alphabetical order. Wikipedia pageviews were tried as a third signal and dropped: the
public API rate-limited the requests.

### Corrections the review made to the automatic draft

The automatic match is a starting point only. Review changed, among others:

- `Mortar` is a weapon in SUMO, so masonry mortar becomes `MasonryMortar`.
- `Keystone` is military doctrine, so the arch stone becomes `ArchKeystone`.
- `Millwork` is a NAICS industry attribute, so the product becomes
  `ArchitecturalMillwork`.
- Door casing was matched to `CartridgeCase`; it becomes `DoorCasing`.
- `Brick` is defined as fired clay, so unfired `MudBrick` and `GlassBrick`
  cannot be bricks in SUMO; they go under `BoardOrBlock` and are disjoint
  from `Brick`.
- `Rubber` is a `PlantSubstance`, so `SyntheticRubber` goes under
  `SyntheticSubstance`.
- Wire rope is already `StructuralCable`; the structural `Truss` is reused.
- `BuildingCode` goes under `Policy` (`PrescriptiveContent`), not under a
  normative attribute.
- Wrong first WordNet senses were caught: switch as a weapon, shake as a
  beverage, PVC as a disease process, carpet as clothing, baseboard as
  artwork, adobe as a software company.

New parent classes the review added (curation-only rows): `BuildingMaterial`,
`CompositeMaterial`, `StructuralMember`, `Beam`, `Tile`, `RoofTile`,
`Shingle`, `Underlayment`, `RoofingMembrane`, `LiquidRoofing`, `MetalRoof`,
`SheetMetal`, `WallCovering`, `FloorCovering`, `ConcreteBlock`,
`ReinforcedConcrete`, `Doorknob`, the rocks `Slate`, `Granite`, `Limestone`
and `Sandstone`, `Pipe`, `BuildingCode`, and the unit
`PoundForcePerSquareInch`.

### Open points for phase 3

- `BuildingMaterial`: a class under `Object`, or a role given by
  `hasPurpose`? Concrete is a `Mixture` while a brick is an object, so one
  class over both needs care.
- `SheetMetal` under `MetallicAlloy` excludes copper and zinc sheet; the
  parent needs a second look.
- `Bamboo` in Food.kif is the plant; using it as a material needs a
  substance term.

See `reports/legacy-sigmakee-review.md` for D1 and
`reports/uniclass-coverage-1.md` for the coverage check.
