"""Registra le dipendenze disponibili senza confondere assenza e import fallito."""
import contextlib
import importlib
import importlib.util
import io
import json
import platform
import sys


def probe_package(name):
    result = {"state": "missing", "available": False}
    try:
        spec = importlib.util.find_spec(name)
    except ModuleNotFoundError as error:
        if error.name == name:
            return result
        return {"state": "broken", "available": False,
                "error": f"{type(error).__name__}: {error}"}
    except Exception as error:
        return {"state": "broken", "available": False,
                "error": f"{type(error).__name__}: {error}"}
    if spec is None:
        return result
    output = io.StringIO()
    try:
        # Mantiene stdout un singolo JSON anche con warning dei pacchetti.
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            module = importlib.import_module(name)
        result.update(state="available", available=True,
                      version=getattr(module, "__version__", None),
                      origin=getattr(module, "__file__", None))
    except Exception as error:
        result.update(state="broken", error=f"{type(error).__name__}: {error}")
    if output.getvalue():
        result["diagnostics"] = output.getvalue()
    return result


def main():
    packages = {name: probe_package(name) for name in ("numpy", "scipy")}
    profile = {"python": platform.python_version(), "executable": sys.executable,
               "implementation": platform.python_implementation(),
               "architecture": platform.machine(), "packages": packages,
               "scientific_ready": all(p["available"] for p in packages.values())}
    print(json.dumps(profile, indent=2))
    # Un pacchetto installato ma guasto non diventa una prova saltata.
    return 2 if any(p["state"] == "broken" for p in packages.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
