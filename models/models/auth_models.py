import hashlib
import hmac
from models.database import Database

ITERACIONES = 200_000


class AuthService:
    def __init__(self):
        self.db = Database()

    def verify_password(self, plain_password: str, stored_hash_hex: str, salt_hex: str) -> bool:
        if not plain_password or not stored_hash_hex or not salt_hex:
            return False
        salt_bytes = bytes.fromhex(salt_hex)
        calculated = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt_bytes,
            ITERACIONES,
        ).hex()
        return hmac.compare_digest(calculated, stored_hash_hex)

    def authenticate(self, username: str, password: str) -> dict:
        user_clean = (username or "").strip()
        if not user_clean:
            raise ValueError("Ingresa el nombre de usuario.")
        if not password:
            raise ValueError("Ingresa la contraseña.")

        res = self.db.execute_proc("sp_ObtenerUsuarioPorUsername", (user_clean,))
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al consultar el usuario."))

        rows = res.get("data", [])
        if not rows:
            raise PermissionError("Usuario o contraseña incorrectos.")

        user = rows[0]
        if not user.get("activo"):
            raise PermissionError("El usuario se encuentra inactivo.")

        if not self.verify_password(password, user["password_hash"], user["salt"]):
            raise PermissionError("Usuario o contraseña incorrectos.")

        return {
            "id_usuario": user["id_usuario"],
            "username": user["username"],
            "nombre_completo": user["nombre_completo"],
            "rol": user["rol"],
        }