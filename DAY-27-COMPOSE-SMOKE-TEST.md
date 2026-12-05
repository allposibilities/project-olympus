# Día 27 — Prueba de humo integrada con Compose

## Objetivo
Ejecutar la prueba HTTP en un contenedor temporal, sin copiar
manualmente el script dentro del contenedor.

## Servicio smoke
Se agregó un servicio a compose.yml con:
- Imagen local olympus-web:0.3.
- Perfil test.
- Entrypoint: /bin/sh /tests/smoke-test.sh.
- Dependencia de web con condition: service_healthy.
- Conexión a la red app.

## Bind mount
Se declaró el montaje:
- Origen: ./scripts/smoke-test.sh.
- Destino: /tests/smoke-test.sh.
- Solo lectura: read_only: true.
- create_host_path: false.

En la VM, el origen es:
 /home/olympus/compose/scripts/smoke-test.sh

El archivo pertenece al sistema de archivos de la VM.
El montaje lo hace accesible dentro del contenedor.
No se incorpora a la imagen.

## Validación de configuración
Desde ~/compose en la VM:

    sudo docker compose -f compose.yml --profile test config -q

Resultado: código 0.

## Ejecución exitosa
    sudo docker compose -f compose.yml run --rm -T --pull never smoke
    echo $?

Compose esperó a que web estuviera saludable.
La prueba encontró el encabezado esperado y devolvió código 0.

## Fallo controlado
    sudo docker compose -f compose.yml run --rm -T --pull never smoke http://web:80/olympus-ruta-inexistente
    echo $?

La petición recibió HTTP 404.
El script informó el error y Compose devolvió código 1.

## Limpieza automática
    sudo docker ps -a --filter label=com.docker.compose.service=smoke

El listado quedó vacío después del fallo.
--rm elimina el contenedor temporal al terminar.

## Repetición y estado final
Se ejecutó nuevamente la prueba sobre la página principal:
- Se creó un contenedor nuevo.
- La prueba mostró el mensaje de éxito.
- web permaneció Up y healthy.
- El script siguió presente en la VM.
- client permaneció detenido y no fue necesario para la prueba.

## Aprendizajes y límites
- run crea un contenedor para una tarea puntual.
- Al seleccionar smoke explícitamente, no es necesario activar
  manualmente su perfil.
- La URL proporcionada se pasa como argumento al script.
- El bind mount evita copiar el script dentro de cada contenedor.
- Todavía debemos transferir el archivo desde WSL a la VM.
- La imagen 0.3 debe existir localmente.
- El código de salida permite integrar la prueba en automatizaciones.
