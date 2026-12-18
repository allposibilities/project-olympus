import json
import sys
import urllib.request

BASE_URL = "http://api:5000"


def get_json(path):
    url = BASE_URL + path

    print(f"Comprobando {url}")

    with urllib.request.urlopen(url, timeout=5) as response:
        return json.load(response)


def main():
    try:
        health = get_json("/health")

        if health.get("status") != "ok":
            print("ERROR: API no saludable.", file=sys.stderr)
            return 1

        data = get_json("/")

        if data.get("application") != "Olympus-api":
            print("ERROR: aplicación incorrecta.", file=sys.stderr)
            return 1

        if data.get("environment") != "laboratorio":
            print("ERROR: ambiente incorrecto.", file=sys.stderr)
            return 1

        if data.get("version") != "0.1":
            print("ERROR: versión incorrecta.", file=sys.stderr)
            return 1

        print("OK: API de Olympus validada correctamente.")
        return 0

    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
