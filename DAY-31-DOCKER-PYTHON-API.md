# Día 31 — Contenerización de la API Python

## Objetivo

Empaquetar la API de Olympus junto con sus dependencias
en una imagen Docker reutilizable.

## Tecnologías

- Python 3.14.
- Flask 3.1.3.
- Gunicorn 27.0.1.
- Docker Engine.

## Validación previa

Desde WSL con el entorno virtual activo:

    python -m unittest discover -s tests -v

Resultado: dos pruebas exitosas, código 0.

## Servidor de aplicaciones

Se incorporó Gunicorn como servidor WSGI.

    gunicorn --workers 2 --bind 127.0.0.1:5000 app.main:app

Se verificaron:
- Un proceso maestro.
- Dos workers.
- GET / con HTTP 200.
- GET /health con HTTP 200.
- Cabecera Server: gunicorn.

## Dockerfile

Archivo: app/Dockerfile.

Instrucciones utilizadas:

- FROM: imagen base python:3.14-slim.
- WORKDIR: directorio de trabajo /app.
- COPY: incorporación de dependencias y código.
- RUN: instalación de paquetes durante la construcción.
- EXPOSE: documentación del puerto 5000.
- CMD: ejecución predeterminada de Gunicorn.

Se copiaron primero las dependencias para favorecer
la reutilización de la caché de construcción.

## Contexto de construcción

Se creó app/.dockerignore para excluir archivos
temporales y elementos innecesarios.

Los archivos se transfirieron desde WSL hacia:

    /home/olympus/compose/app/

## Construcción

En olympus-node01:

    sudo docker build -t olympus-api:0.1 .

Resultados observados:

- ID: f7a687ddfe95.
- Tiempo de construcción: 14.8 segundos.
- Uso de disco reportado: 240 MB.
- Content size: 59.3 MB.
- Python de la imagen: 3.14.11.
- Distribución base: Debian Trixie.

## Ejecución

    sudo docker run -d \
      --name olympus-api-dev \
      -p 127.0.0.1:5000:5000 \
      -e OLYMPUS_ENV=desarrollo \
      olympus-api:0.1

Gunicorn escucha en 0.0.0.0:5000 dentro del contenedor.
Docker publica el puerto únicamente en localhost de la VM.

## Validación HTTP

    curl -i http://127.0.0.1:5000/
    curl -i http://127.0.0.1:5000/health

Resultados:

- HTTP 200 en ambas rutas.
- application: Olympus-api.
- environment: desarrollo.
- version: 0.1.
- status: ok.

## Experimento de aislamiento de red

Se creó un segundo contenedor desde la misma imagen,
sobrescribiendo CMD para que Gunicorn escuchara
únicamente en 127.0.0.1:5000 dentro del contenedor.

Publicación: 127.0.0.1:5001:5000.

Resultados:

- Contenedor en estado Up.
- Desde la VM: Connection reset by peer.
- Desde dentro del contenedor: respuesta JSON correcta.

La causa fue la interfaz de escucha de Gunicorn,
no un conflicto entre los puertos internos.

Se eliminó el contenedor experimental y se confirmó
el funcionamiento de la API original.

## Aprendizajes

- Diferencia entre construcción y ejecución.
- Diferencia entre RUN y CMD.
- Reutilización de capas mediante Build Cache.
- Diferencia entre Flask y Gunicorn.
- Aislamiento de interfaces de red.
- Diferencia entre EXPOSE y publicación de puertos.
- Una aplicación puede funcionar internamente
  y no ser accesible desde el exterior.

## Pendientes

- Integración de la API con Docker Compose.
- Healthcheck para la API.
- Pruebas automatizadas desde otros contenedores.
- Ejecución con usuario sin privilegios.
- Publicación de imágenes en un registry.
