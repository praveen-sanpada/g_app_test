# === config/settings.py ===
import os
from dotenv import load_dotenv

load_dotenv()

PORT = int(os.getenv("PORT", 5005))

MYSQL_URI = (
    f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}"
    f"@{os.getenv('MYSQL_HOST')}:{os.getenv('MYSQL_PORT')}/{os.getenv('MYSQL_DB')}"
)

ADMIN_SECRET = os.getenv("ADMIN_SECRET", "admin_g_app")
ADMIN_TOKEN_EXPIRE_TIME = os.getenv("ADMIN_TOKEN_EXPIRE_TIME", 86400)
ADMIN_BCRYPT_ROUNDS = int(os.getenv("ADMIN_BCRYPT_ROUNDS", 12))

USER_SECRET = os.getenv("USER_SECRET", "user_g_app")
USER_TOKEN_EXPIRE_TIME = os.getenv("USER_TOKEN_EXPIRE_TIME", 86400)
USER_BCRYPT_ROUNDS = int(os.getenv("USER_BCRYPT_ROUNDS", 12))

ADMIN_OTP_SECRET = os.getenv("ADMIN_OTP_SECRET", "admin_g_app")
ADMIN_OTP_EXPIRE_TIME = os.getenv("ADMIN_OTP_EXPIRE_TIME", 86400)
ADMIN_OTP_LENGTH = int(os.getenv("ADMIN_OTP_LENGTH", 6))

USER_OTP_SECRET = os.getenv("USER_OTP_SECRET", "user_g_app")
USER_OTP_EXPIRE_TIME = os.getenv("USER_OTP_EXPIRE_TIME", 86400)
USER_OTP_LENGTH = int(os.getenv("USER_OTP_LENGTH", 6))