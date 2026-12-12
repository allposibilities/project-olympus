# Día 30 — Configuración y pruebas automatizadas de la API

## Objetivo

Separar la configuración del código fuente y validar
automáticamente el comportamiento de la API de Olympus.

## Variables de entorno

Se incorporó el módulo os de Python y la función os.getenv().

| Variable | Valor predeterminado |
|---|---|
| OLYMPUS_APP_NAME | Olympus-api |
| OLYMPUS_ENV | desarrollo |

La versión 0.1 permanece definida en el código.

## Validación manual

Se ejecutó la misma aplicación con dos configuraciones
desde WSL utilizando el entorno virtual.

Desarrollo:

    python -m flask --app app.main run --host 127.0.0.1 --port 5000

Producción simulada:

    OLYMPUS_ENV=produccion python -m flask --app app.main run --host 127.0.0.1 --port 5000

Ambas ejecuciones devolvieron HTTP 200.
El ambiente cambió sin modificar el código fuente.

## Pruebas automatizadas

Archivo: tests/test_api.py

Se utilizó unittest y el cliente de pruebas interno de Flask.

Pruebas implementadas:

- test_health: valida HTTP 200 y status igual a ok.
- test_production_environment: valida HTTP 200,
  ambiente produccion y versión 0.1.

Se utilizó patch.dict para modificar temporalmente
las variables de entorno durante la prueba.

## Ejecución

Desde la raíz del repositorio con .venv activo:

    python -m unittest discover -s tests -v
    echo $?

Resultado inicial:
- 2 pruebas ejecutadas.
- 2 pruebas exitosas.
- Código de salida 0.

## Regresión controlada

Se reemplazó temporalmente la lectura de OLYMPUS_ENV
por el valor fijo desarrollo.

Resultados:
- test_health: OK.
- test_production_environment: FAIL.
- AssertionError: 'desarrollo' != 'produccion'.
- Código de salida 1.

Se restauró os.getenv() sin modificar las pruebas.

Resultado final:
- 2 pruebas exitosas.
- Código de salida 0.

## Aprendizajes

- Separación entre código y configuración.
- Build once, deploy many.
- Aislamiento de pruebas mediante patch.dict.
- Interpretación de AssertionError.
- Detección de regresiones antes del despliegue.
- Diferencia entre disponibilidad y funcionamiento correcto.
- Los códigos de salida permiten integrar pruebas en CI/CD.

## Limitaciones actuales

- Las pruebas utilizan el cliente interno de Flask.
- No comprueban conectividad TCP real.
- La API todavía no está contenerizada.
- Jenkins todavía no está integrado.
