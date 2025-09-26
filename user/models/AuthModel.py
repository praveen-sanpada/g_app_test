# === admin/models/AuthModel.py ===
from sqlalchemy import create_engine, text
from config.Settings import MYSQL_URI
from admin.utils.Logger import get_logger
from datetime import datetime

class AuthModel:
    def __init__(self):
        try:
            self.logger = get_logger(__name__)
            self.logger.info("Success in AuthModel initialization.")

            self.db_mysql_engine = create_engine(MYSQL_URI, pool_pre_ping=True, pool_recycle=3600)
            self.logger.info("Connected to MySQL database (db_mysql_engine).")
        except Exception as e:
            get_logger(__name__).error(f"Error in AuthModel initialization: {e}")
            raise

    def get_user_by_email(self, email: str):
        try:
            query = text("""
                SELECT 
                    U.user_id,
                    U.first_name,
                    U.last_name,
                    U.email,
                    U.password,
                    U.role
                FROM g_app_users AS U
                WHERE U.email = :email
                AND U.role = 2
                LIMIT 1
            """)

            with self.db_mysql_engine.connect() as conn:
                row = conn.execute(query, {"email": email}).mappings().first()
                return dict(row) if row else {}

        except Exception as e:
            self.logger.error(f"Error in AuthModel - get_user_by_email: {e}")
            return {}
        
    def register(self, admin_data: dict = {}):
            try:

                query = text(f"""
                    INSERT INTO g_app_users
                        (first_name, last_name, email, phone_code, phone_num, password, city, state, country, role, status, created_date, updated_date)
                    VALUES
                        (:first_name, :last_name, :email, :phone_code, :phone_num, :password, :city, :state, :country, :role, :status, :created_date, :updated_date)
                """)

                params = {
                    "first_name": admin_data["first_name"],
                    "last_name": admin_data["last_name"],
                    "email": admin_data["email"],
                    "phone_code": admin_data["phone_code"],
                    "phone_num": admin_data["phone_num"],
                    "password": admin_data["password"],
                    "city": admin_data["city"],
                    "state": admin_data["state"],
                    "country": admin_data["country"],
                    "role": admin_data["role"],
                    "status": admin_data["status"],
                    "created_date": datetime.utcnow(),
                    "updated_date": datetime.utcnow()
                }

                with self.db_mysql_engine.begin() as conn: 
                    result = conn.execute(query, params)
                    user_id = result.lastrowid
                    return {"user_id": user_id}

            except Exception as e:
                self.logger.error(f"Error in AuthModel - register: {e}")
                return {}

    def add_token(self, token_data: dict = {}):
            try:

                query = text(f"""
                    INSERT INTO g_app_user_tokens
                        (user_id, api_token, status, created_date, updated_date)
                    VALUES
                        (:user_id, :api_token, :status, :created_date, :updated_date)
                """)

                params = {
                    "user_id": token_data["user_id"],
                    "api_token": token_data["api_token"],
                    "status": token_data["status"],
                    "created_date": datetime.utcnow(),
                    "updated_date": datetime.utcnow()
                }

                with self.db_mysql_engine.begin() as conn: 
                    result = conn.execute(query, params)
                    token_id = result.lastrowid  
                    return {"token_id": token_id}
                
            except Exception as e:
                self.logger.error(f"Error in AuthModel - add_token: {e}")
                return {}

    def add_otp_token(self, token_data: dict = {}):
            try:

                query = text(f"""
                    INSERT INTO g_app_otp_tokens
                        (user_id, otp_token, status, created_date, updated_date)
                    VALUES
                        (:user_id, :otp_token, :status, :created_date, :updated_date)
                """)

                params = {
                    "user_id": token_data["user_id"],
                    "otp_token": token_data["otp_token"],
                    "status": token_data["status"],
                    "created_date": datetime.utcnow(),
                    "updated_date": datetime.utcnow()
                }

                with self.db_mysql_engine.begin() as conn: 
                    result = conn.execute(query, params)
                    token_id = result.lastrowid  
                    return {"token_id": token_id}
                
            except Exception as e:
                self.logger.error(f"Error in AuthModel - add_otp_token: {e}")
                return {}
            
    def get_token(self, api_token: str = ""):
            try:

                query = text(f"""
                    SELECT 
                        U.user_id,
                        U.first_name,
                        U.last_name,
                        U.email,
                        U.role,
                        U.status,
                        T.token_id,
                        T.api_token,
                        T.status AS token_status,
                        T.created_date AS token_created_date,
                        T.updated_date AS token_updated_date
                    FROM g_app_user_tokens AS T
                    JOIN g_app_users  AS U ON U.user_id = T.user_id
                    WHERE T.api_token = :api_token
                    AND T.status = 1
                    AND U.status = 1
                    AND U.role = 2
                    LIMIT 1
                """)

                with self.db_mysql_engine.connect() as conn:
                    row = conn.execute(query, {"api_token": api_token}).mappings().first()
                    return dict(row) if row else {}
                
            except Exception as e:
                self.logger.error(f"Error in AuthModel - get_token: {e}")
                return {}

    def get_otp_token(self, otp_token: str = ""):
            try:

                query = text(f"""
                    SELECT 
                        U.user_id,
                        U.first_name,
                        U.last_name,
                        U.email,
                        U.role,
                        U.status,
                        T.token_id,
                        T.otp_token,
                        T.status AS token_status,
                        T.created_date AS token_created_date,
                        T.updated_date AS token_updated_date
                    FROM g_app_otp_tokens AS T
                    JOIN g_app_users  AS U ON U.user_id = T.user_id
                    WHERE T.otp_token = :otp_token
                    AND T.status = 1
                    AND U.status = 1
                    AND U.role = 2
                    LIMIT 1
                """)

                with self.db_mysql_engine.connect() as conn:
                    row = conn.execute(query, {"otp_token": otp_token}).mappings().first()
                    return dict(row) if row else {}
                
            except Exception as e:
                self.logger.error(f"Error in AuthModel - get_otp_token: {e}")
                return {}
            
    def get_user_by_id(self, user_id: int):
        try:

            query = text("""
                SELECT 
                    U.user_id,
                    U.first_name,
                    U.last_name,
                    U.email,
                    U.phone_code,
                    U.phone_num,
                    U.city,
                    U.state,
                    U.country,
                    U.role,
                    U.status,
                    DATE_FORMAT(U.created_date, '%Y-%m-%d %H:%i:%s') AS created_date,
                    DATE_FORMAT(U.updated_date, '%Y-%m-%d %H:%i:%s') AS updated_date
                FROM g_app_users AS U
                WHERE U.user_id = :user_id
                LIMIT 1
            """)

            with self.db_mysql_engine.connect() as conn:
                row = conn.execute(query, {"user_id": user_id}).mappings().first()
                return dict(row) if row else {}

        except Exception as e:
            self.logger.error(f"Error in AuthModel - get_user_by_id: {e}")
            return {}
        
    def delete_token_by_value(self, api_token: str) -> dict:
        try:

            query = text("""
                DELETE FROM g_app_user_tokens
                WHERE api_token = :api_token
                ORDER BY token_id DESC
                LIMIT 1
            """) 
                    
            with self.db_mysql_engine.begin() as conn:
                res = conn.execute(query, {"api_token": api_token})
                return {"deleted": res.rowcount or 0}
            
        except Exception as e:
            self.logger.error(f"Error in AuthModel - delete_token_by_value: {e}")
            return {"deleted": 0, "error": str(e)}
        
    def update_user_password_by_id(self, user_id: int, password_hash: str) -> dict:
        try:

            query = text("""
                UPDATE g_app_users
                SET password = :password_hash,
                    updated_date = NOW()
                WHERE user_id = :user_id
                LIMIT 1
            """)

            with self.db_mysql_engine.begin() as conn:
                res = conn.execute(query, {"password_hash": password_hash, "user_id": user_id})
                return {"updated": res.rowcount or 0}
            
        except Exception as e:
            self.logger.error(f"Error in AuthModel - update_user_password_by_id: {e}")
            return {"updated": 0, "error": str(e)}
        
    def delete_otp_token_by_value(self, otp_token: str) -> dict:
        try:

            query = text("""
                DELETE FROM g_app_otp_tokens
                WHERE otp_token = :otp_token
                ORDER BY token_id DESC
                LIMIT 1
            """) 
                    
            with self.db_mysql_engine.begin() as conn:
                res = conn.execute(query, {"otp_token": otp_token})
                return {"deleted": res.rowcount or 0}
            
        except Exception as e:
            self.logger.error(f"Error in AuthModel - delete_otp_token_by_value: {e}")
            return {"deleted": 0, "error": str(e)}