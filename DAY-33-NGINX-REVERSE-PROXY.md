# Day 33 — Nginx Reverse Proxy

## Objetivo

Implementar un punto de entrada HTTP centralizado para los
servicios Web y API de Project Olympus mediante Nginx y
Docker Compose.

## Arquitectura

- Host: olympus-node01
- Docker network: olympus_app
- Reverse proxy: nginx:stable
- Puerto publicado: 127.0.0.1:8090
- Puerto interno: 80

## Servicios

| Servicio | Responsabilidad |
|----------|----------------|
| proxy | Enrutamiento HTTP |
| web | Contenido HTML |
| api | Aplicación Flask y Gunicorn |
| client | Diagnóstico interno |
| smoke | Validación de la web |
| smoke-api | Validación de la API |

## Configuración de Nginx

Archivo: docker/proxy/default.conf

```nginx
server {
    listen 80;

    server_name _;

    location / {
        proxy_pass http://web:80;
    }

    location /api/ {
        proxy_pass http://api:5000/;
    }
}
```

La barra final de proxy_pass permite reemplazar el prefijo
/api/ por / antes de enviar la solicitud al backend.

## Enrutamiento

| Ruta solicitada | Destino interno |
|-----------------|----------------|
| / | web:80/ |
| /api/ | api:5000/ |
| /api/health | api:5000/health |

## Despliegue

```bash
sudo docker compose -f compose.yml --profile test config -q
sudo docker compose -f compose.yml up -d --no-build --pull never proxy
```

## Validación de configuración

```bash
sudo docker compose -f compose.yml exec proxy nginx -t
```

Resultado: configuración válida.

## Pruebas HTTP

```bash
curl -i http://127.0.0.1:8090/
curl -i http://127.0.0.1:8090/api/
curl -i http://127.0.0.1:8090/api/health
```

Las tres solicitudes devolvieron HTTP 200.

## Troubleshooting: indisponibilidad parcial

Se detuvo exclusivamente el servicio API.

```bash
sudo docker compose -f compose.yml stop api
```

### Evidencias

- API detenida.
- Reverse Proxy operativo.
- Web saludable.
- Página principal accesible mediante HTTP 200.
- Servicio API ausente de los endpoints activos de la red.
- Resolución DNS de web satisfactoria.
- Resolución DNS de api no disponible.

### Error observado

```text
curl: (28) Operation timed out after 10000 milliseconds
```

Registro de Nginx:

```text
GET /api/health HTTP/1.1 499
```

El cliente agotó su tiempo de espera y cerró la conexión
antes de recibir una respuesta completa.

Nginx registró internamente el código 499.

No se observaron respuestas HTTP 502 ni 504 durante
este incidente.

## Recuperación

```bash
sudo docker compose -f compose.yml start api
```

Se recuperó exclusivamente el componente afectado.

Resultados:

- API healthy.
- Resolución DNS recuperada.
- /api/health devolvió HTTP 200.
- /api/ devolvió HTTP 200.
- No fue necesario reiniciar el proxy.
- La web permaneció disponible.

## Pruebas de regresión

```bash
sudo docker compose -f compose.yml run --rm -T --pull never smoke
sudo docker compose -f compose.yml run --rm -T --pull never smoke-api
```

Ambas pruebas finalizaron con código de salida 0.

## Conceptos aprendidos

- Forward Proxy y Reverse Proxy.
- Path-Based Routing.
- Enrutamiento HTTP de capa 7.
- Directivas location y proxy_pass.
- Dependencias de arranque.
- Disponibilidad parcial.
- Resolución DNS dinámica y estática.
- Interpretación de códigos 404, 499, 502 y 504.
- Diagnóstico mediante logs.
- Recuperación selectiva de servicios.

## Limitaciones identificadas

- Las pruebas internas no validan el recorrido completo
  mediante el reverse proxy.
- El punto de entrada solamente está publicado en el
  localhost de la VM.
- La configuración actual puede conservar direcciones IP
  previamente resueltas hasta recargar Nginx.

## Próxima mejora

Implementar pruebas automatizadas que validen el acceso
a la web y a la API mediante el reverse proxy.
