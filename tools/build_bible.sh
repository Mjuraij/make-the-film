#!/usr/bin/env bash
# Rebuild the single-page SpendSlip Production Bible from the Markdown sheets.
# Needs pandoc 3+. Images referenced by the sheets are embedded, so the HTML is self-contained.
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=PRODUCTION_BIBLE.html

SHEETS=(
  characters/faisal/FAISAL_REFERENCE.md
  characters/faisal/FAISAL_EXPRESSIONS.md
  characters/faisal/FAISAL_TURNAROUND.md
  characters/faisal/FAISAL_WARDROBE_WORK.md
  characters/amina/AMINA_REFERENCE.md
  characters/amina/AMINA_EXPRESSIONS.md
  characters/amina/AMINA_TURNAROUND.md
  characters/faisals-friend/FAISALS_FRIEND_REFERENCE.md
  characters/faisals-friend/FAISALS_FRIEND_EXPRESSIONS.md
  characters/faisals-friend/FAISALS_FRIEND_TURNAROUND.md
  characters/IDENTITY_LOCK.md
  locations/faisal-apartment/FAISAL_APARTMENT.md
  locations/faisal-apartment/FAISAL_APARTMENT_NIGHT.md
  locations/bedroom/BEDROOM.md
  locations/office-cafeteria/OFFICE_CAFETERIA.md
  locations/restaurant/RESTAURANT.md
  locations/petrol-station/PETROL_STATION.md
  locations/supermarket/SUPERMARKET.md
  scenes/README.md
  scenes/01_SALARY_MORNING.md
  scenes/01_SALARY_MORNING_VIDEO.md
  scenes/02_THE_PARCEL.md
  scenes/03_LOW_BALANCE.md
  scenes/04_AMINA_NOTICES.md
  scenes/05_RECORDING_GROCERIES.md
  scenes/06_MONTHLY_SUMMARY.md
  scenes/07_ENDING.md
)

TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
# Navigation: one short link per sheet, pointing at the id pandoc gives its first heading.
python3 - "$TMP/nav.md" "${SHEETS[@]}" <<'PYNAV'
import re, subprocess, sys
out, files = sys.argv[1], sys.argv[2:]
short = {
    "Permanent Character Identity Reference": "", "Expression Reference Sheet (3 × 2)": "expressions",
}
links = []
for f in files:
    h = next(l[2:].strip() for l in open(f, encoding="utf-8") if l.startswith("# "))
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5"], input="# " + h, capture_output=True, text=True).stdout
    hid = re.search(r'id="([^"]+)"', html).group(1)
    label = re.sub(r"^(LOCATION|SCENE \d+): ", lambda m: "Scene " + m.group(1).split()[1] + ": " if m.group(1).startswith("SCENE") else "", h)
    label = re.sub(r": Permanent Character Identity Reference$", "", label)
    label = re.sub(r": Expression Reference Sheet.*$", " expressions", label)
    label = re.sub(r": Full-Body Turnaround Sheet.*$", " turnaround", label)
    label = re.sub(r": Wardrobe Reference Sheet.*$", " work outfit", label)
    label = re.sub(r"^SpendSlip: Identity Lock.*$", "Identity Lock", label)
    label = re.sub(r"^SpendSlip: Scene References$", "Scenes overview", label)
    label = label.replace("Faisal's Apartment: Living Room at Night", "Apartment at night").replace(" (first SpendSlip use)", "")
    label = re.sub(r"^(FAISAL'S FRIEND|FAISAL|AMINA)", lambda m: m.group(1).title().replace("'S", "'s"), label)
    links.append(f'<a href="#{hid}">{label}</a>')
open(out, "w", encoding="utf-8").write("<nav>" + "".join(links) + "</nav>\n")
PYNAV

# Each sheet is converted with its own folder on the resource path so relative images resolve.
ARGS=()
for f in "${SHEETS[@]}"; do ARGS+=("$f"); done
RES=$(printf '%s\n' "${SHEETS[@]}" | xargs -n1 dirname | sort -u | tr '\n' ':')

pandoc -f gfm -t html5 -s --embed-resources --resource-path=".:$RES" \
  --metadata title="SpendSlip Production Bible" -H tools/bible_style.html \
  "$TMP/nav.md" "${ARGS[@]}" -o "$OUT"

# Search description for the hosted page.
sed -i '0,/<\/title>/s|</title>|</title>\n  <meta name="claude:search" content="A production bible for a short advertisement film: character identity, expression, turnaround and wardrobe sheets, location sheets with floor plans, shot-by-shot scene references, phone-screen graphics and an end card, with image-generation prompts and continuity checklists.">|' "$OUT"

# Check every navigation link has a target.
missing=0
for id in $(grep -o 'href="#[^"]*"' "$OUT" | sed 's/href="#//;s/"//' | sort -u); do
  grep -q "id=\"$id\"" "$OUT" || { echo "Missing anchor: $id" >&2; missing=1; }
done
[ $missing -eq 0 ] && echo "Built $OUT ($(du -h "$OUT" | cut -f1))"
