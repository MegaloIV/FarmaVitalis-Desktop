from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from backend.database import get_db_connection
from backend.auth.auth_handler import verificar_password

router = APIRouter(prefix="/auth", tags=["Autenticación"])

# Definimos qué datos esperamos del Frontend (Lovable)
class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(creds: LoginRequest):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Buscamos al usuario y obtenemos su rol y permisos en una sola consulta
    query = """
        SELECT u.password_hash, r.nombre as rol, r.permiso_compras, 
               r.permiso_ventas, r.permiso_inventario, r.permiso_configuracion
        FROM usuarios u 
        JOIN roles r ON u.rol_id = r.id 
        WHERE u.username = ?
    """
    user = cursor.execute(query, (creds.username,)).fetchone()
    conn.close()

    # 1. Validamos si el usuario existe
    if not user:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    # 2. Validamos si la contraseña coincide usando el handler
    if not verificar_password(creds.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    # 3. Si todo está ok, devolvemos el perfil completo
    # Esto servirá para que Lovable oculte o muestre botones según el rol
    return {
        "success": True,
        "user": creds.username,
        "rol": user["rol"],
        "permissions": {
            "compras": bool(user["permiso_compras"]),
            "ventas": bool(user["permiso_ventas"]),
            "inventario": bool(user["permiso_inventario"]),
            "configuracion": bool(user["permiso_configuracion"])
        }
    }