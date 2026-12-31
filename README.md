# buildings

The working repository for a SUMO / SUO-KIF ontology of building materials,
supplies, components and tools, extending the Suggested Upper Merged Ontology
(<https://github.com/ontologyportal/sumo>).

The ontology itself now lives in the sumo repository:
`BuildingMaterials.kif`, `BuildingComponents.kif` and `ConstructionTools.kif`,
with their test questions in `tests/Buildings/` and their WordNet mappings in
`WordNetMappings/` (added in ontologyportal/sumo PR 815). This repository
keeps the plan, the source lists, the curation and inventory tables, the
scripts, and the batch reports that document how the ontology was built. See
[PLAN.md](PLAN.md) and [reports/](reports/).

## Sources

- Wikipedia, "List of building materials" (revision 1386218326) and the
  articles it links to, with pinned revisions in `sources/`. Documentation
  strings marked `[from Wikipedia]` in the ontology use or adapt Wikipedia
  text, available under the Creative Commons Attribution-ShareAlike 4.0
  License.
- Uniclass 2015 is used only as a coverage check. Its license does not
  allow derivatives, so none of its content is included in this repository.

## License

See [LICENSE.md](LICENSE.md). The ontology files in the sumo repository are
distributed under the GNU General Public License, like SUMO. Author: Adam
Pease.
