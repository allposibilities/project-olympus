# Día 28 — Scripts para operar Olympus

## Objetivo
Simplificar el arranque, las pruebas y el diagnóstico mediante
scripts que localizan compose.yml desde su propia ubicación.

## Scripts creados
- scripts/start.sh: arranca únicamente web con imágenes locales.
- scripts/test.sh: ejecuta el servicio temporal smoke y acepta argumentos.
- scripts/diagnose.sh: consulta el estado y los últimos 20 logs de web.

scripts/smoke-test.sh conserva la lógica de validación HTTP
y del encabezado esperado.

## Resolución de rutas
Los scripts calculan:
- script_dir: directorio absoluto que contiene el script.
- project_dir: directorio padre, donde está compose.yml.

Esto permite ejecutarlos desde fuera del directorio del proyecto,
manteniendo la estructura compose.yml y scripts/.

## Ejecución en la VM
Desde /home/olympus:

    sudo sh /home/olympus/compose/scripts/start.sh
    sudo sh /home/olympus/compose/scripts/test.sh
    sudo sh /home/olympus/compose/scripts/diagnose.sh

sudo proporciona los permisos necesarios para Docker en este laboratorio.
sh interpreta las instrucciones del archivo.
El comando docker compose del script realiza la operación solicitada.

## Resultados comprobados
- start.sh arrancó web desde fuera de ~/compose y devolvió 0.
- La consulta posterior mostró web saludable.
- test.sh con la URL predeterminada devolvió 0.
- test.sh con una ruta inexistente detectó HTTP 404 y devolvió 1.
- diagnose.sh mostró el estado y los logs, y devolvió 0.

Prueba negativa:

    sudo sh /home/olympus/compose/scripts/test.sh http://web:80/olympus-ruta-inexistente
    echo $?

## Argumentos y códigos de salida
"$@" transmite los argumentos conservando su separación.

start.sh y test.sh utilizan exec para reemplazar el proceso
del script por Docker y conservar su resultado.

diagnose.sh ejecuta dos consultas consecutivas.
No utiliza exec en la primera porque impediría ejecutar la segunda.

## Interpretación
- Éxito de start.sh: Compose completó la operación de arranque.
  No demuestra por sí solo que la prueba de humo pasó.
- Éxito de test.sh: pasó la prueba HTTP y de contenido configurada.
- Éxito de diagnose.sh: las consultas se ejecutaron correctamente.
  No significa necesariamente que la aplicación esté saludable.

## Aprendizajes y límites
- sh -n revisa sintaxis, pero no detecta todos los errores de ejecución.
- Se corrigió un espacio ausente entre -- y el argumento de dirname.
- Los scripts operativos se ejecutan en la VM.
- smoke-test.sh se ejecuta dentro del contenedor temporal smoke.
- Las imágenes y archivos requeridos deben estar disponibles en la VM.
- La transferencia desde WSL sigue siendo manual.
- Jenkins todavía no está integrado.
