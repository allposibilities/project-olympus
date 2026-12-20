import json
import os
import sys
import time
import urllib.request

BASE_URL = os.getenv("OLYMPUS_BASE_URL","http://127.0.0.1:8090")
TIMEOUT = 5
MAX_RESPONSE_TIME = 3.0


def request(path):
    url = BASE_URL.rstrip("/") + path

    print(f"Comprobando {url}")

    start = time.perf_counter()

    with urllib.request.urlopen(url, timeout=TIMEOUT) as response:
        body = response.read().decode("utf-8")
        status = response.status
        content_type = response.headers.get_content_type()

    elapsed = time.perf_counter() - start

    return {
        "status": status,
        "content_type": content_type,
        "body": body,
        "elapsed": elapsed
    }


def validate_response(result, expected_type):
    if result["status"] != 200:
        raise ValueError(f"HTTP inesperado: {result['status']}")

    if result["content_type"] != expected_type:
        raise ValueError(
            f"Content-Type incorrecto: {result['content_type']}"
        )

    if result["elapsed"] > MAX_RESPONSE_TIME:
        raise ValueError(
            f"Tiempo de respuesta excesivo: {result['elapsed']:.3f}s"
        )

    print(
        f"OK: HTTP {result['status']} | "
        f"{result['content_type']} | "
        f"{result['elapsed']:.3f}s"
    )


def main():
    try:
        web = request("/")
        validate_response(web, "text/html")

        if "<h1>Olympus - Compose</h1>" not in web["body"]:
            raise ValueError("Contenido HTML incorrecto")

        health = request("/api/health")
        validate_response(health, "application/json")

        health_data = json.loads(health["body"])

        if not isinstance(health_data, dict) or health_data.get("status") != "ok":
            raise ValueError("API no saludable")

        api = request("/api/")
        validate_response(api, "application/json")

        data = json.loads(api["body"])

        if not isinstance(data, dict):
            raise ValueError("Respuesta JSON inesperada")

        if data.get("application") != "Olympus-api":
            raise ValueError("Aplicación incorrecta")

        if data.get("environment") != "laboratorio":
            raise ValueError("Ambiente incorrecto")

        if data.get("version") != "0.1":
            raise ValueError("Versión incorrecta")

        print("OK: todas las pruebas E2E han pasado.")
        return 0

    except (OSError, ValueError) as error:
        print(f"ERROR E2E: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

