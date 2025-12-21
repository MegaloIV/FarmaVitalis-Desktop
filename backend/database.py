import sqlite3
import os

def obtener_ruta_db():
    # Buscamos la carpeta AppData de Windows (o Home en otros SO)
    app_dir = os.path.join(os.environ.get('APPDATA', os.path.expanduser('~')), 'FarmaVitalis')
    
    # Si la carpeta no existe, la crea
    if not os.path.exists(app_dir):
        os.makedirs(app_dir)
        
    return os.path.join(app_dir, 'farmavitalis.db')

def get_db_connection():
    """Establece conexión con la base de datos y la configura para devolver diccionarios."""
    ruta_db = obtener_ruta_db()
    conn = sqlite3.connect(ruta_db)
    # Importante: Esto permite acceder a los datos por nombre de columna: user['username']
    conn.row_factory = sqlite3.Row 
    return conn

def crear_base_de_datos():
    # Usamos la nueva función de conexión
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Tabla de Proveedores
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS proveedores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ruc TEXT UNIQUE NOT NULL,
            razon_social TEXT NOT NULL,
            telefono TEXT,
            email TEXT,
            direccion TEXT
        )
    ''')

    # 2. Tabla de Productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            forma_farmaceutica TEXT,
            precio_venta_sugerido REAL
        )
    ''')

    # 3. Tabla de Facturas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_factura TEXT NOT NULL,
            proveedor_id INTEGER,
            fecha_emision DATE,
            fecha_recepcion DATE,
            modalidad TEXT,
            total_factura REAL,
            FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
        )
    ''')

    # 4. Tabla de Lotes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            factura_id INTEGER,
            codigo_lote TEXT NOT NULL,
            registro_sanitario TEXT NOT NULL,
            fecha_vencimiento DATE NOT NULL,
            cantidad_cajas INTEGER,
            costo_unitario REAL,
            stock_actual_unidades INTEGER,
            FOREIGN KEY (producto_id) REFERENCES productos(id),
            FOREIGN KEY (factura_id) REFERENCES facturas(id)
        )
    ''')

    # 5. Tabla de Roles y Permisos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL,
            permiso_compras INTEGER DEFAULT 0,
            permiso_ventas INTEGER DEFAULT 1,
            permiso_inventario INTEGER DEFAULT 1,
            permiso_configuracion INTEGER DEFAULT 0
        )
    ''')

    # 6. Tabla de Usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            rol_id INTEGER,
            FOREIGN KEY (rol_id) REFERENCES roles(id)
        )
    ''')

    conn.commit()
    conn.close()
    print(f"✅ Base de datos inicializada en: {obtener_ruta_db()}")

if __name__ == "__main__":
    crear_base_de_datos()