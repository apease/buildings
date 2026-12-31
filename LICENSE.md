# Licenses

This repository combines original work with material from three outside
sources. Each part is covered as follows.

## Ontology files

The `.kif` ontology files are released under the GNU General Public License
<http://www.gnu.org/copyleft/gpl.html>, as stated in each file's header, the
same terms as the SUMO ontology they extend.

## Tools, tests and reports

The scripts in `tools/`, the test questions in `tests/` and the reports in
`reports/` are also released under the GNU General Public License
<http://www.gnu.org/copyleft/gpl.html>. Wikipedia text quoted or adapted in
the reports stays under CC BY-SA 4.0, as described below.

## Wikipedia material (CC BY-SA 4.0)

Documentation strings marked `[from Wikipedia]`, the list entries in
`sources/`, and the facts quoted in `reports/` use or adapt text from
English Wikipedia, available under the Creative Commons
Attribution-ShareAlike 4.0 International License
<https://creativecommons.org/licenses/by-sa/4.0/>. Each file names the
articles used and the revision of each; the authors of a revision are listed
in that article's history on Wikipedia. Adaptations of that text are shared
under the same license.

## WordNet material

`WordNetMappings.patch` is a change to SUMO's `WordNetMappings` files, which
contain WordNet 3.0 content. The mappings from SUMO to WordNet are released
under the GNU General Public License. The WordNet license applies to the
original WordNet content:

    This software and database is being provided to you, the LICENSEE, by
    Princeton University under the following license.  By obtaining, using
    and/or copying this software and database, you agree that you have
    read, understood, and will comply with these terms and conditions.:

    Permission to use, copy, modify and distribute this software and
    database and its documentation for any purpose and without fee or
    royalty is hereby granted, provided that you agree to comply with
    the following copyright notice and statements, including the disclaimer,
    and that the same appear on ALL copies of the software, database and
    documentation, including modifications that you make for internal
    use or for distribution.

    WordNet 3.0 Copyright 2007 by Princeton University.  All rights reserved.

    THIS SOFTWARE AND DATABASE IS PROVIDED "AS IS" AND PRINCETON
    UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
    IMPLIED.  BY WAY OF EXAMPLE, BUT NOT LIMITATION, PRINCETON
    UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES OF MERCHANT-
    ABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE
    OF THE LICENSED SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT
    INFRINGE ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR
    OTHER RIGHTS.

    The name of Princeton University or Princeton may not be used in
    advertising or publicity pertaining to distribution of the software
    and/or database.  Title to copyright in this software, database and
    any associated documentation shall at all times remain with
    Princeton University and LICENSEE agrees to preserve same.

## Uniclass

No Uniclass 2015 content is included. Its license forbids derivatives, so
Uniclass was only read locally as a coverage check; the files here hold
English words (WordNet lemmas) and counts, never Uniclass codes, titles,
definitions or hierarchy. The scripts in `tools/` read Uniclass from a local
path and write only to the gitignored `local/` directory.
