# Day 32 — Docker Compose API Integration

## Objetivo

Integrar la API Python de Project Olympus con Docker Compose,
implementando comunicación interna, healthchecks y pruebas
automatizadas de integración.

## Arquitectura

- Host: olympus-node01
- Network: olympus_app
- Driver: bridge

| Servicio | Imagen | Responsabilidad |
|----------|--------|----------------|
| web | olympus-web:0.4 | Servidor Nginx |
| api | olympus-api:0.1 | API Flask con Gunicorn |
| client | olympus-web:0.3 | Diagnóstico de conectividad |
| smoke | olympus-web:0.3 | Validación HTTP y HTML |
| smoke-api | olympus-api:0.1 | Validación HTTP y JSON |

## Configuración de la API

- Puerto interno: 5000
- Sin publicación de puertos en el host.
- OLYMPUS_APP_NAME: Olympus-api
- OLYMPUS_ENV: laboratorio
- Versión: 0.1

## Validación de Compose

```bash
sudo docker compose -f compose.yml --profile test config -q
sudo docker compose -f compose.yml --profile test config --services
```

## Despliegue

```bash
sudo docker compose -f compose.yml up -d --no-build --pull never api
```

Se reutilizó la imagen construida durante el Día 31.

## Healthcheck

Se utilizaron las bibliotecas estándar de Python:

- urllib.request
- json
- sys

El healthcheck consulta el endpoint /health desde el interior
del contenedor y valida que el campo status sea igual a ok.

Configuración:

- Interval: 10s
- Timeout: 5s
- Retries: 3
- Start period: 10s

## Comunicación entre contenedores

Se comprobó la resolución DNS mediante:

```bash
sudo docker compose -f compose.yml exec client getent hosts api
```

Se validaron los endpoints:

```bash
curl http://api:5000/health
curl http://api:5000/
```

Estas solicitudes se realizaron desde el contenedor client.

La API fue accesible mediante la red interna de Docker sin
necesidad de publicar su puerto en la máquina virtual.

## Smoke test automatizado

Se creó el archivo scripts/smoke-api.py.

Validaciones implementadas:

- Estado de salud.
- Nombre de la aplicación.
- Ambiente esperado.
- Versión de la aplicación.
- Manejo de errores HTTP y JSON.

El script se monta mediante un bind mount de solo lectura.

```bash
sudo docker compose -f compose.yml run --rm -T --pull never smoke-api
```

## Troubleshooting: configuración incorrecta

Se modificó temporalmente OLYMPUS_ENV en la VM.

Valor esperado: laboratorio.
Valor configurado: produccion.

Resultados:

| Validación | Resultado |
|------------|-----------|
| HTTP | 200 OK |
| Healthcheck | Healthy |
| Ambiente | Incorrecto |
| Smoke test | Failed |
| Exit code | 1 |

Se demostró que una aplicación saludable puede tener una
configuración de despliegue incorrecta.

## Recuperación

Se restauró compose.yml desde WSL y se aplicó nuevamente
la configuración mediante Docker Compose.

Resultados finales:

- API: Healthy.
- Web: Healthy.
- Smoke test API: Exit 0.
- Smoke test Web: Exit 0.
- Python automated tests: 2/2 passed.

## Conceptos aprendidos

- Service discovery mediante DNS interno.
- Diferencia entre EXPOSE y publicación de puertos.
- Healthchecks mediante Python.
- Integración de aplicaciones con Docker Compose.
- Bind mounts de solo lectura.
- Contenedores temporales para pruebas.
- Configuration drift.
- Pruebas de integración y regresión.
- Códigos de salida para futuros pipelines CI/CD.

## Conclusión

Project Olympus permite desplegar y validar una API Python
contenedorizada mediante Docker Compose.

Las pruebas automatizadas permiten detectar errores de
configuración incluso cuando la aplicación está saludable
y responde correctamente a nivel HTTP.
