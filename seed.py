import sqlite3
import os
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_admin():
    app_dir = os.path.join(os.environ.get('APPDATA', os.path.expanduser('~')), 'FarmaVitalis')
    conn = sqlite3.connect(os.path.join(app_dir, 'farmavitalis.db'))
    cursor = conn.cursor()

    # 1. Crear Rol Admin si no existe
    cursor.execute("""
        INSERT OR IGNORE INTO roles (nombre, permiso_compras, permiso_configuracion) 
        VALUES ('Administrador', 1, 1)
    """)
    
    # 2. Obtener el ID del rol
    rol_id = cursor.execute("SELECT id FROM roles WHERE nombre = 'Administrador'").fetchone()[0]

    # 3. Crear Usuario Admin
    username = "admin"
    password_plana = "admin123" # Recomienda al usuario cambiarla luego
    password_encriptada = pwd_context.hash(password_plana)

    try:
        cursor.execute("""
            INSERT INTO usuarios (username, password_hash, rol_id) 
            VALUES (?, ?, ?)
        """, (username, password_encriptada, rol_id))
        conn.commit()
        print(f"✅ Usuario '{username}' creado exitosamente.")
    except sqlite3.IntegrityError:
        print("⚠️ El usuario administrador ya existe.")
    
    conn.close()

if __name__ == "__main__":
    seed_admin()