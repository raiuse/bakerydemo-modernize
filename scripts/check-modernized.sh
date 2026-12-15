#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -a "$root/bakerydemo" "$root/tests" "$root/manage.py" "$work/"
cp "${BAKERY_DB_PATH:-$root/../bakerydemodb.modernized}" "$work/bakerydemodb"
rm -rf "$work/bakerydemo/media"
cp -a "${BAKERY_MEDIA_ROOT:-$root/../media.modernized}" "$work/bakerydemo/media"
cd "$work"
"$root/.venv312/bin/python" -m unittest tests.test_features
