#!/usr/bin/env bash
# Zet de bestanden uit een map bij de conceptrelease van de huidige versie (maakt die aan als ze nog niet bestaat).
# Draait in de releasejob: die heeft schrijfrechten, maar bouwt niets en voert geen code van onderdelen uit.
# Gebruik: upload.sh MAP          (GH_TOKEN, GITHUB_REPOSITORY en GITHUB_SHA komen van GitHub Actions)
# Zet RELEASE_ID in $GITHUB_ENV voor de volgende stappen.
set -euo pipefail
DIR="$1"
VER=$(python3 -c "import json;print(json.load(open('desktop/src-tauri/tauri.conf.json'))['version'])")
if ! [[ "$VER" =~ ^[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}$ ]]; then echo "Vreemd versienummer: $VER"; exit 1; fi
TAG="v$VER"
shopt -s nullglob
FILES=("$DIR"/*)
if [ ${#FILES[@]} -eq 0 ]; then echo "Geen bestanden in $DIR"; exit 1; fi
# eerst alle namen controleren, zodat er nooit maar een deel bijgezet wordt
for f in "${FILES[@]}"; do
  name=$(basename "$f")
  if ! [[ "$name" =~ ^[A-Za-z0-9._-]+$ ]]; then echo "Vreemde bestandsnaam: $name"; exit 1; fi
done
REPO="$GITHUB_REPOSITORY"
# een concept heeft nog geen echt label: zoeken in de lijst (die toont ook concepten)
ID=$(gh api "repos/$REPO/releases?per_page=100" --jq ".[] | select(.tag_name==\"$TAG\") | .id" | head -n 1)
if [ -z "$ID" ]; then
  ID=$(gh api -X POST "repos/$REPO/releases" -f tag_name="$TAG" -f target_commitish="$GITHUB_SHA" \
        -f name="VoltSchematix $VER" -F draft=true -F prerelease=false -F body=@.github/release/tekst.md --jq .id)
  echo "Conceptrelease $TAG aangemaakt"
fi
if [ "$(gh api "repos/$REPO/releases/$ID" --jq .draft)" != "true" ]; then
  echo "Release $TAG is al gepubliceerd: er wordt niets bijgezet (een herstelling krijgt een nieuw versienummer)."; exit 1
fi
for f in "${FILES[@]}"; do
  name=$(basename "$f")
  case "$name" in
    *.json) type=application/json ;;
    *.txt) type=text/plain ;;
    *) type=application/octet-stream ;;
  esac
  # opnieuw gestart: een bestand met dezelfde naam in dit concept eerst vervangen
  old=$(gh api "repos/$REPO/releases/$ID/assets?per_page=100" --jq ".[] | select(.name==\"$name\") | .id")
  if [ -n "$old" ]; then gh api -X DELETE "repos/$REPO/releases/assets/$old" > /dev/null; fi
  curl -sS --fail -X POST -H "Authorization: Bearer $GH_TOKEN" -H "Accept: application/vnd.github+json" -H "Content-Type: $type" \
    --data-binary @"$f" "https://uploads.github.com/repos/$REPO/releases/$ID/assets?name=$name" > /dev/null
  echo "Bijgezet: $name"
done
echo "RELEASE_ID=$ID" >> "$GITHUB_ENV"
