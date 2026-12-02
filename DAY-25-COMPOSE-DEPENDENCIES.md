# Día 25 — Dependencias y orden de arranque con Compose

## Objetivo
Hacer que client espere a que web esté saludable antes de arrancar.

## Configuración
Se agregó al servicio client:

    depends_on:
      web:
        condition: service_healthy

La condición utiliza el healthcheck del servicio web.
El cliente sigue siendo un contenedor de laboratorio que ejecuta
sleep infinity; las peticiones HTTP se realizan manualmente.

## Arranque inicial
Desde ~/compose en la VM:

    sudo docker compose -f compose.yml up -d --no-build --pull never

Compose mostró web Healthy antes de client Started.
La consulta desde client a http://web:80/ devolvió la página esperada.

## Fallo posterior al arranque
Se movió temporalmente el directorio del contenido:

    sudo docker compose -f compose.yml exec web mv /usr/share/nginx/html /usr/share/nginx/html.day25-backup

Resultados:
- web continuó Up, pero pasó a unhealthy.
- client siguió ejecutándose.
- La petición desde client recibió HTTP 404.

La dependencia no detuvo al cliente que ya estaba ejecutándose.

## Bloqueo de un nuevo arranque
Se detuvo client y se intentó levantarlo:

    sudo docker compose -f compose.yml stop client
    sudo docker compose -f compose.yml up -d --no-build --pull never client

Compose informó:
dependency failed to start: container olympus-web-1 is unhealthy

client permaneció detenido.
web seguía ejecutándose, pero no cumplía la condición de salud.

## Recuperación
Se restauró el contenido:

    sudo docker compose -f compose.yml exec web mv /usr/share/nginx/html.day25-backup /usr/share/nginx/html

Después de recuperar healthy, se volvió a ejecutar:

    sudo docker compose -f compose.yml up -d --no-build --pull never client

El cliente arrancó correctamente.

## Validación final
    sudo docker compose -f compose.yml ps -a
    sudo docker compose -f compose.yml exec client curl -fsS --connect-timeout 3 --max-time 5 http://web:80/

Resultados:
- web Up y healthy.
- client Up.
- HTML esperado de Olympus.

## Aprendizajes
- healthcheck evalúa la salud según una prueba configurada.
- depends_on con service_healthy condiciona el arranque.
- No proporciona recuperación automática ante fallos posteriores.
- Una aplicación real necesita manejar errores de sus dependencias.
- Nuestra prueba HTTP no valida el contenido exacto del HTML.
