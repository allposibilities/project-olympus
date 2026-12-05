#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
project_dir=$(dirname -- "$script_dir")

printf 'Iniciando el servicio web de Olympus...\n'

exec docker compose -f "$project_dir/compose.yml" \
	up -d --no-build --pull never web

