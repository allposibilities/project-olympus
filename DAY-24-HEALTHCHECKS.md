# Día 24 — Healthchecks con Docker Compose

## Objetivo
Comprobar automáticamente que la página de Olympus responde,
además de verificar que su contenedor está ejecutándose.

## Configuración
Se agregó un healthcheck al servicio web en compose.yml:

    healthcheck:
      test: ["CMD", "curl", "-fsS", "--max-time", "3", "http://127.0.0.1:80/"]
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 10s

La prueba se ejecuta dentro del contenedor web.
127.0.0.1 corresponde al propio contenedor.

- interval: espera entre comprobaciones normales.
- timeout: límite de ejecución de la prueba.
- retries: fallos consecutivos necesarios para marcar unhealthy.
- start_period: margen inicial durante el cual los fallos no cuentan.
  Un éxito durante ese margen indica que el servicio ya arrancó.

## Aplicación
Desde ~/compose en la VM:

    sudo docker compose -f compose.yml config -q
    sudo docker compose -f compose.yml up -d --no-build --pull never web
    sudo docker compose -f compose.yml ps -a

Se aplicó el cambio sin reconstruir la imagen olympus-web:0.4.

## Evidencia inicial
Se inspeccionó el resultado con:

    sudo docker inspect --format '{{json .State.Health}}' olympus-web-1

Resultado:
- Status: healthy.
- FailingStreak: 0.
- ExitCode: 0.
- Output: HTML de Olympus.

## Fallo controlado
Se movió temporalmente el directorio del contenido:

    sudo docker compose -f compose.yml exec web mv /usr/share/nginx/html /usr/share/nginx/html.day24-backup

Nginx siguió buscando en la ruta original.

Resultados observados:
- El cliente recibió HTTP 404.
- El contenedor permaneció Up, pero pasó a unhealthy.
- curl registró ExitCode 22 por la respuesta HTTP de error.
- FailingStreak llegó a 28: las pruebas continuaron tras el umbral.

## Recuperación
Se restauró el directorio:

    sudo docker compose -f compose.yml exec web mv /usr/share/nginx/html.day24-backup /usr/share/nginx/html

El healthcheck volvió a healthy, con FailingStreak 0
y ExitCode 0, sin necesitar reiniciar el servicio.

## Aprendizajes
- Up indica ejecución; healthy indica éxito de la prueba configurada.
- HTTP 404 indica que hubo respuesta, pero no se encontró el recurso.
- El script genera el HTML; la configuración de Nginx define dónde buscarlo.
- El healthcheck detecta fallos, pero por sí solo no los repara.
- Una prueba exitosa permite recuperar healthy.
- Esta prueba no valida el contenido exacto de la página ni la conexión
  desde otros contenedores o desde fuera de la VM.
