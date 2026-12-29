#!/usr/bin/env bash
# Regenerate the phase-2 inventory.
#
# Usage: tools/phase2.sh UNICLASS_DIR [SUMO_DIR] [SIGMAKEE_KBS]
#
# Fetches the three Wikipedia lists at the revisions pinned in
# sources/wikipedia.tsv, extracts their entries, resolves the linked
# articles' current revisions, matches everything against SUMO, runs the
# Uniclass coverage check, and writes inventory.tsv.  Uniclass-derived files
# go only to the gitignored local/ directory.
set -euo pipefail
UNICLASS=${1:?usage: tools/phase2.sh UNICLASS_DIR [SUMO_DIR] [SIGMAKEE_KBS]}
SUMO=${2:-$HOME/workspace/sumo}
KBS=${3:-$HOME/.sigmakee/KBs}
WN=$SUMO/WordNetMappings
ROOT=$(cd "$(dirname "$0")/.." && pwd)
T=$ROOT/tools
L=$ROOT/local
W=$L/wiki
mkdir -p "$W"
UA='User-Agent: sumo-ontology-research/0.1'

tail -n +2 "$ROOT/sources/wikipedia.tsv" | while IFS=$'\t' read -r title revid _ _; do
  curl -sf -H "$UA" -o "$W/${title// /_}.json" \
    "https://en.wikipedia.org/w/api.php?action=query&prop=revisions&rvprop=ids|timestamp|content&rvslots=main&format=json&formatversion=2&revids=$revid"
  sleep 1
done
python3 -I "$T/extract_entries.py" "$W"/*.json > "$ROOT/sources/wikipedia-entries.tsv"
python3 -I "$T/resolve_revisions.py" "$ROOT/sources/wikipedia-entries.tsv" > "$ROOT/sources/wikipedia-linked-revisions.tsv"
python3 -I "$T/match_entries.py" "$WN/WordNetMappings30-noun.txt" "$SUMO" "$KBS" \
  < "$ROOT/sources/wikipedia-entries.tsv" > "$L/matched.tsv"
cut -f5 "$L/matched.tsv" | sed -E 's/ *\(.*\)//' | tr 'A-Z' 'a-z' | sort -u > "$L/planned.txt"
python3 -I "$T/uniclass_gaps.py" "$UNICLASS" "$WN/WordNetMappings30-noun.txt" "$L/planned.txt" "$L" \
  "$SUMO" "$KBS" > "$L/gaps.out"
{ cut -f5 "$L/matched.tsv" | sed -E 's/ *\(.*\)//' | awk 'length($0)<40'
  grep '^GAP ' "$L/gaps.out" | awk '{$1=""; $NF=""; sub(/^ /, ""); sub(/ $/, ""); print}'
  tail -n +2 "$ROOT/curation.tsv" | cut -f1; } | tr 'A-Z' 'a-z' | sort -u > "$L/phrases.txt"
python3 -I "$T/phrase_freq.py" "$WN/index.sense" < "$L/phrases.txt" > "$L/freq.tsv"
python3 -I "$T/build_inventory.py" "$L/matched.tsv" "$ROOT/sources/wikipedia-linked-revisions.tsv" \
  "$L/freq.tsv" "$L/gaps.out" "$ROOT/curation.tsv" "$WN/WordNetMappings30-noun.txt" "$WN/index.sense" \
  "$SUMO" "$KBS" > "$ROOT/inventory.tsv"
grep -v '^GAP ' "$L/gaps.out"
