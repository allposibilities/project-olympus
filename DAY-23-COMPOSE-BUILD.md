# Día 23 — Construcción de imágenes con Compose

## Objetivo
Declarar en Compose cómo construir la imagen web de Olympus
y comprobar el despliegue de un cambio en sus archivos fuente.

## Configuración
El servicio web utiliza:

image: olympus-web:0.4
build:
  context: ./docker/nginx
  dockerfile: Dockerfile

El servicio client mantiene olympus-web:0.3.

En esta configuración, el contexto se resuelve respecto al
directorio del archivo compose.yml.
El Dockerfile se busca dentro del contexto.

## Archivos en la VM
- /home/olympus/compose/compose.yml
- /home/olympus/compose/docker/nginx/Dockerfile
- /home/olympus/compose/docker/nginx/index.html.template
- /home/olympus/compose/docker/nginx/40-render-page.sh

Los archivos fuente se editan y versionan en WSL.
Se transfieren a la VM conservando las rutas relativas.

## Validación de configuración
Desde /home/olympus/compose:

 sudo docker compose -f compose.yml config

El contexto normalizado fue:
 /home/olympus/compose/docker/nginx

## Construcción y primer despliegue
 sudo docker compose -f compose.yml build web
 sudo docker compose -f compose.yml up -d --no-build --pull never

build construye la imagen, pero no actualiza el contenedor.
up aplica la configuración y arranca los servicios.
--no-build evita construir en ese paso.
--pull never utiliza las imágenes locales.

## Cambio controlado
Se modificó la plantilla para mostrar:
 Día 23: imagen construida mediante Docker Compose

Después de transferirla a la VM, el servicio todavía mostraba
el texto del Día 19. No existe un montaje que sincronice
directamente ese archivo con el contenedor.

## Reconstrucción y actualización
 sudo docker compose -f compose.yml build web
 sudo docker compose -f compose.yml up -d --no-build --pull never web

La construcción incorporó la nueva plantilla.
Compose recreó web con la imagen actualizada.
client conservó su instancia y su imagen 0.3.

## Validación final
 sudo docker compose -f compose.yml exec client curl -fsS --connect-timeout 3 --max-time 5 http://web:80
 sudo docker compose -f compose.yml ps -a

Resultados:
- HTML con el texto del Día 23.
- web en ejecución con olympus-web:0.4.
- client en ejecución con olympus-web:0.3.

## Aprendizajes y límites
- image define el nombre y etiqueta de la imagen.
- build define cómo construirla.
- Editar archivos fuente no actualiza imágenes ni contenedores.
- La caché reutiliza pasos cuando sus entradas lo permiten.
- Se reutilizó la etiqueta 0.4 para observar su mutabilidad.
- Para entregas trazables conviene utilizar etiquetas únicas
  y conservar la identificación de las imágenes desplegadas.
- El cliente todavía depende de una imagen 0.3 preexistente.
- La construcción puede requerir acceso al registry para la base.
- No se configuraron healthchecks ni despliegue sin interrupciones.

