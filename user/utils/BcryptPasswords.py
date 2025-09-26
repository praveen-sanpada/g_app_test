# === admin/utils/BcryptPasswords.py ===
import bcrypt
from config.Settings import ADMIN_BCRYPT_ROUNDS

def hash_password(plain: str) -> str:
    if not isinstance(plain, str) or not plain:
        raise ValueError("Password must be a non-empty string")
    pw_bytes = plain.encode("utf-8")
    salt = bcrypt.gensalt(rounds=ADMIN_BCRYPT_ROUNDS)
    return bcrypt.hashpw(pw_bytes, salt).decode("utf-8")

def verify_password(plain: str, hashed: str) -> bool:
    if not plain or not hashed:
        return False
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))
