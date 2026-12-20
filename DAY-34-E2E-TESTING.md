# Day 34 — HTTP End-to-End Testing

## Objetivo

Implementar pruebas automatizadas que validen el recorrido
completo de las solicitudes HTTP mediante el reverse proxy
de Project Olympus.

## Arquitectura

- Host: olympus-node01
- Python: 3.10.12
- Reverse Proxy: Nginx
- Base URL: http://127.0.0.1:8090
- Script: scripts/e2e-test.py

## Problema identificado

Las pruebas internas de Web y API no atraviesan el reverse
proxy. Por este motivo, pueden finalizar satisfactoriamente
aunque exista un error de enrutamiento.

## Criterios de aceptación

| Endpoint | HTTP | Content-Type |
|----------|------|--------------|
| / | 200 | text/html |
| /api/health | 200 | application/json |
| /api/ | 200 | application/json |

Validaciones adicionales:

- Encabezado HTML esperado.
- Estado de salud igual a ok.
- Aplicación Olympus-api.
- Ambiente laboratorio.
- Versión 0.1.
- Tiempo máximo aceptable de respuesta: 3 segundos.
- Timeout de operaciones de red: 5 segundos.

## Implementación

Se utilizaron bibliotecas estándar de Python:

- json
- os
- sys
- time
- urllib.request

Funciones implementadas:

- request(): realiza solicitudes HTTP y obtiene métricas.
- validate_response(): valida HTTP, contenido y rendimiento.
- main(): coordina las pruebas y códigos de salida.

La medición de duración utiliza time.perf_counter().

## Ejecución

Desde la máquina virtual:

```bash
python3 scripts/e2e-test.py
echo $?
```

Códigos de salida:

- 0: todas las validaciones aprobadas.
- 1: fallo detectado.

## Prueba inicial

| Endpoint | HTTP | Latencia |
|----------|------|----------|
| / | 200 | 13 ms |
| /api/health | 200 | 2 ms |
| /api/ | 200 | 3 ms |

Resultados correspondientes a una ejecución local individual.

## Incidente controlado

Se modificó temporalmente la configuración de Nginx.

Configuración correcta:

```nginx
proxy_pass http://api:5000/;
```

Configuración defectuosa:

```nginx
proxy_pass http://api:5000;
```

La eliminación de la barra final provocó que Flask recibiera
/api/health en lugar de /health.

## Evidencias

| Comprobación | Resultado |
|--------------|-----------|
| nginx -t | Correcto |
| Web healthcheck | Healthy |
| API healthcheck | Healthy |
| Smoke Web | Exit 0 |
| Smoke API | Exit 0 |
| E2E Web | HTTP 200 |
| E2E API Health | HTTP 404 |
| E2E final | Exit 1 |

La prueba detectó un error lógico de configuración que las
pruebas internas no identificaron.

## Causa raíz

Configuración incorrecta de proxy_pass en Nginx.

La sintaxis era válida, pero el comportamiento de
enrutamiento no correspondía con los endpoints de Flask.

## Recuperación

Se restauró el archivo de configuración original y se
recargó Nginx.

```bash
cat docker/proxy/default.conf.bak > docker/proxy/default.conf

sudo docker compose exec proxy nginx -t
sudo docker compose exec proxy nginx -s reload
```

## Validación posterior

- Web healthy.
- API healthy.
- Reverse proxy operativo.
- Smoke Web: Exit 0.
- Smoke API: Exit 0.
- E2E: Exit 0.
- Los tres endpoints respondieron HTTP 200.

## Conceptos aprendidos

- End-to-End Testing.
- Quality Gates.
- Fail Fast.
- Manejo de excepciones en Python.
- Validación de JSON y HTML.
- Medición de latencia.
- Diferencia entre disponibilidad y rendimiento.
- Rollback de configuración.
- Diagnóstico mediante comparación de evidencias.

## Limitaciones

La prueba se ejecuta desde la VM y valida el punto de
entrada local. No incluye navegación real mediante browser,
DNS externo ni conectividad desde Internet.

## Conclusión

Se implementó una prueba automatizada capaz de detectar
errores de integración entre el reverse proxy y los
servicios internos.

El script podrá utilizarse posteriormente como una etapa
de validación en Jenkins.
