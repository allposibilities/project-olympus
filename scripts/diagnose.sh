#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
project_dir=$(dirname -- "$script_dir")

printf 'Estado de los servicios:\n'
docker compose -f "$project_dir/compose.yml" ps -a

printf '\nÚltimos mensajes del servicio web:\n'
docker compose -f "$project_dir/compose.yml" logs --tail 20 web

