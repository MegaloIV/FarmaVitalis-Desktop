from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def obtener_password_hash(password: str) -> str:
    """
    Toma una contraseña en texto plano y devuelve su versión encriptada (hash).
    Se usará al crear nuevos usuarios.
    """
    return pwd_context.hash(password)

def verificar_password(password_plana: str, password_hasheada: str) -> bool:
    """
    Compara una contraseña ingresada por el usuario con el hash guardado en la DB.
    Passlib se encarga de manejar el 'salt' y la validación de forma segura.
    """
    return pwd_context.verify(password_plana, password_hasheada)