# Licenses

This repository holds the plan, source lists, curation tables, scripts and
reports for the building ontology. The ontology files, their tests and the
WordNet mapping changes moved to the sumo repository
(<https://github.com/ontologyportal/sumo>), where they are released under the
GNU General Public License like the rest of SUMO, with that repository's
WordNet license notice.

## Tools and reports

The scripts in `tools/` and the plan, notes and reports are released under
the GNU General Public License <http://www.gnu.org/copyleft/gpl.html>.
Wikipedia text quoted or adapted in them stays under CC BY-SA 4.0, as
described below.

## Wikipedia material (CC BY-SA 4.0)

The list entries in `sources/` and the facts quoted in `reports/` use or
adapt text from English Wikipedia, available under the Creative Commons
Attribution-ShareAlike 4.0 International License
<https://creativecommons.org/licenses/by-sa/4.0/>. Each file names the
articles used and the revision of each; the authors of a revision are listed
in that article's history on Wikipedia. Adaptations of that text are shared
under the same license.

## Uniclass

No Uniclass 2015 content is included. Its license forbids derivatives, so
Uniclass was only read locally as a coverage check; the files here hold
English words (WordNet lemmas) and counts, never Uniclass codes, titles,
definitions or hierarchy. The scripts in `tools/` read Uniclass from a local
path and write only to the gitignored `local/` directory.
