from fastapi import FastAPI
from backend.auth.auth_routes import router as auth_router # Verifica que la ruta de importación sea correcta

# ESTA ES LA LÍNEA QUE LE FALTA A UVICORN:
app = FastAPI(title="FarmaVitalis API")

# Registrar los módulos
app.include_router(auth_router)

@app.get("/")
def home():
    return {"status": "Servidor de FarmaVitalis corriendo localmente"}