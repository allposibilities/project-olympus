#!/bin/sh
set -eu

url="${1:-http://web:80/}"

printf 'Comprobando %s\n' "$url"

if body=$(curl -fsS --connect-timeout 3 --max-time 5 "$url"); then
	printf 'Petición completada; validando contenido.\n'
else
	printf 'ERROR: falló la petición HTTP.\n' >&2
	exit 1
fi

expected='<h1>Olympus - Compose</h1>'

if printf '%s\n' "$body" | grep -Fq -- "$expected"; then
    printf 'OK: la página contiene el encabezado esperado.\n'
else
    printf 'ERROR: la respuesta no contiene el encabezado esperado.\n' >&2
    exit 1
fi

