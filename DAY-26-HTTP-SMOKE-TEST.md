# Día 26 — Prueba HTTP automatizada

## Objetivo
Validar la respuesta HTTP y la presencia del encabezado esperado
de Olympus mediante un script con código de salida.

## Implementación
Archivo versionado: scripts/smoke-test.sh.

El script:
- Recibe una URL como primer argumento.
- Usa http://web:80/ si no se proporciona una URL.
- Ejecuta curl con límites de conexión y duración total.
- Guarda el cuerpo de la respuesta en una variable.
- Busca literalmente <h1>Olympus - Compose</h1>.
- Termina con código 0 si la prueba pasa.
- Termina con código 1 ante error de petición o contenido incorrecto.

## Validación de sintaxis
En WSL:

    sh -n scripts/smoke-test.sh

Esta comprobación valida la sintaxis del shell, pero no ejecuta
curl ni verifica sus opciones. Durante la práctica se corrigió
--connection-timeout por --connect-timeout.

## Ejecución
Se transfirió el script desde WSL a ~/compose en la VM.
Desde ese directorio se copió al cliente:

    sudo docker compose -f compose.yml cp smoke-test.sh client:/tmp/smoke-test.sh

Se ejecutó dentro del contenedor client:

    sudo docker compose -f compose.yml exec -T client sh /tmp/smoke-test.sh
    echo $?

El nombre web se resuelve mediante la red compartida de Compose.
La copia en /tmp pertenece al contenedor; no está incluida en la imagen.

## Escenarios comprobados

| Escenario | Resultado |
|---|---|
| Página principal con encabezado esperado | Código 0 |
| Ruta inexistente con HTTP 404 | Error de petición, código 1 |
| Página con HTTP 200 y encabezado incorrecto | Error de contenido, código 1 |

Para el tercer caso se creó smoke-wrong.html dentro del directorio
web de Nginx. Se eliminó al terminar la prueba.

## Estado final
- Página temporal eliminada.
- Prueba sobre la página principal exitosa, código 0.
- web en ejecución y healthy.
- client en ejecución.

## Aprendizajes y límites
- HTTP 200 no garantiza que el contenido sea el esperado.
- El código de salida permite que otras herramientas interpreten
  el resultado sin leer manualmente el HTML.
- El script comprueba un encabezado, no toda la aplicación.
- curl -f detecta errores HTTP, pero no exige exclusivamente HTTP 200.
- La prueba es puntual; el healthcheck se ejecuta periódicamente.
- La ejecución todavía requiere copiar el script al contenedor.
- Jenkins aún no está integrado; reutilizaremos esta prueba después# Día 26 — Prueba HTTP automatizada

## Objetivo
Validar la respuesta HTTP y la presencia del encabezado esperado
de Olympus mediante un script con código de salida.

## Implementación
Archivo versionado: scripts/smoke-test.sh.

El script:
- Recibe una URL como primer argumento.
- Usa http://web:80/ si no se proporciona una URL.
- Ejecuta curl con límites de conexión y duración total.
- Guarda el cuerpo de la respuesta en una variable.
- Busca literalmente <h1>Olympus - Compose</h1>.
- Termina con código 0 si la prueba pasa.
- Termina con código 1 ante error de petición o contenido incorrecto.

## Validación de sintaxis
En WSL:

    sh -n scripts/smoke-test.sh

Esta comprobación valida la sintaxis del shell, pero no ejecuta
curl ni verifica sus opciones. Durante la práctica se corrigió
--connection-timeout por --connect-timeout.

## Ejecución
Se transfirió el script desde WSL a ~/compose en la VM.
Desde ese directorio se copió al cliente:

    sudo docker compose -f compose.yml cp smoke-test.sh client:/tmp/smoke-test.sh

Se ejecutó dentro del contenedor client:

    sudo docker compose -f compose.yml exec -T client sh /tmp/smoke-test.sh
    echo $?

El nombre web se resuelve mediante la red compartida de Compose.
La copia en /tmp pertenece al contenedor; no está incluida en la imagen.

## Escenarios comprobados

| Escenario | Resultado |
|---|---|
| Página principal con encabezado esperado | Código 0 |
| Ruta inexistente con HTTP 404 | Error de petición, código 1 |
| Página con HTTP 200 y encabezado incorrecto | Error de contenido, código 1 |

Para el tercer caso se creó smoke-wrong.html dentro del directorio
web de Nginx. Se eliminó al terminar la prueba.

## Estado final
- Página temporal eliminada.
- Prueba sobre la página principal exitosa, código 0.
- web en ejecución y healthy.
- client en ejecución.

## Aprendizajes y límites
- HTTP 200 no garantiza que el contenido sea el esperado.
- El código de salida permite que otras herramientas interpreten
  el resultado sin leer manualmente el HTML.
- El script comprueba un encabezado, no toda la aplicación.
- curl -f detecta errores HTTP, pero no exige exclusivamente HTTP 200.
- La prueba es puntual; el healthcheck se ejecuta periódicamente.
- La ejecución todavía requiere copiar el script al contenedor.
- Jenkins aún no está integrado; reutilizaremos esta prueba después.
