from fastapi import FastAPI
import subprocess
import sys
import os

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API activa. Usa /run para ejecutar la automatización."}

@app.get("/run")
def run_automation():
    """
    Ejecuta el script de Playwright y devuelve su resultado.
    """
    try:
        # Ruta absoluta del script core.py
        script_path = os.path.join(os.path.dirname(__file__), "core.py")

        # Ejecutar el script con el mismo intérprete de Python
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True
        )

        return {
            "status": "ok" if result.returncode == 0 else "error",
            "output": result.stdout.strip() or result.stderr.strip()
        }
    except Exception as e:
        return {"status": "failed", "error": str(e)}