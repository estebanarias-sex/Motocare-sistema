import os
import hashlib
from models.database import Database

ITERACIONES = 200_000


def hash_password(password: str, salt_bytes: bytes | None = None) -> tuple[str, str]:
    if salt_bytes is None:
        salt_bytes = os.urandom(16)
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_bytes,
        ITERACIONES,
    )
    return dk.hex(), salt_bytes.hex()


def main():
    db = Database()
    usuarios = [
        ("admin", "Administrador MotoCare", "Admin123*", "admin"),
        ("operador", "Operador Taller", "Oper123*", "operador"),
    ]
    for username, nombre, clave, rol in usuarios:
        pwd_hash, salt_hex = hash_password(clave)
        sql = """
            INSERT INTO usuarios (username, nombre_completo, password_hash, salt, rol, activo)
            VALUES (%s, %s, %s, %s, %s, TRUE)
            ON DUPLICATE KEY UPDATE
                nombre_completo = VALUES(nombre_completo),
                password_hash = VALUES(password_hash),
                salt = VALUES(salt),
                rol = VALUES(rol),
                activo = TRUE
        """
        conn = None
        cur = None
        try:
            import mysql.connector
            conn = mysql.connector.connect(**db.config)
            cur = conn.cursor()
            cur.execute(sql, (username, nombre, pwd_hash, salt_hex, rol))
            conn.commit()
            print(f"Usuario '{username}' (rol={rol}) listo.")
        finally:
            if cur:
                cur.close()
            if conn and conn.is_connected():
                conn.close()


if __name__ == "__main__":
    main()