#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
project_dir=$(dirname -- "$script_dir")

printf 'Ejecutando la prueba de humo de Olympus...\n'

exec docker compose -f "$project_dir/compose.yml" \
    run --rm -T --pull never smoke "$@"

