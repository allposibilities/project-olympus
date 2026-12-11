# Día 29 — Primera API Python de Olympus

## Objetivo
Crear una aplicación HTTP sencilla para practicar posteriormente
pruebas, construcción de imágenes y despliegues.

## Entorno
- Desarrollo y ejecución local en WSL.
- Python 3.14.4.
- Flask 3.1.3.
- Entorno virtual .venv, excluido de Git.
- Dependencias registradas en app/requirements.txt.

## Archivos
- app/main.py: aplicación Flask y rutas.
- app/requirements.txt: versiones de los paquetes instalados.

## Preparación
Desde la raíz del repositorio:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install Flask
    python -m pip check
    python -m pip freeze > app/requirements.txt

pip check no encontró requisitos incompatibles.
requirements.txt registra paquetes, no el intérprete de Python.

## Ejecución local
Con el entorno virtual activo:

    python -m flask --app app.main run --host 127.0.0.1 --port 5000

Se utilizó el servidor de desarrollo de Flask.
La aplicación se ejecutó en WSL, sin contenedor.
Después de editar el código se reinició manualmente el servidor.

## Rutas y resultados

| Ruta | Resultado observado |
|---|---|
| GET / | HTTP 200 y JSON con application, environment y version |
| GET /health | HTTP 200 y JSON con status: ok |
| GET /no-se-creo | HTTP 404 y página de error HTML |

Valores de la ruta principal:
- application: Olympus-api.
- environment: desarrollo.
- version: 0.1.

## Validación
Desde otra terminal de WSL:

    curl -i --max-time 5 http://127.0.0.1:5000/
    curl -i --max-time 5 http://127.0.0.1:5000/health
    curl -i --max-time 5 http://127.0.0.1:5000/no-se-creo

## Conceptos aprendidos
- Una API define cómo interactuar con un programa.
- JSON es un formato de intercambio de datos.
- Un diccionario de Python relaciona claves y valores.
- Flask convierte los diccionarios devueltos por estas funciones a JSON.
- Los decoradores @app.get asocian rutas GET con funciones.
- __name__ identifica el módulo de Python actual.

## Límites actuales
- /health solo comprueba que esta ruta puede responder.
- Nombre, ambiente y versión están escritos directamente en el código.
- Los errores todavía utilizan las respuestas predeterminadas de Flask.
- La API aún no está integrada con Docker, Compose ni Jenkins.
- La prueba de humo existente sigue validando la página Nginx.
