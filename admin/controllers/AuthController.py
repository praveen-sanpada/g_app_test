# === admin/controllers/AuthController.py ===
from admin.models.AuthModel import AuthModel
from admin.utils.Logger import get_logger
from admin.utils.AuthToken import encode_md5_token, decode_md5_token
from admin.utils.BcryptPasswords import hash_password, verify_password
from admin.utils.NumberGenerator import generate_num
from config.Settings import ADMIN_SECRET, ADMIN_TOKEN_EXPIRE_TIME, ADMIN_OTP_SECRET, ADMIN_OTP_EXPIRE_TIME, ADMIN_OTP_LENGTH
import time

class AuthController:

    def __init__(self):
        try:
            self.auth_model = AuthModel()
            self.logger = get_logger(__name__)
            self.logger.info("Success in AuthController initialization.")
        except Exception as e:
            get_logger(__name__).error(f"Error in AuthController initialization: {e}")
            raise

    def register(self, post_header: dict = {}, post_body: dict = {}):
        try:
            if not post_body or not (post_body.first_name and post_body.first_name.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin first name is required.",
                    "data": {}
                }

            if not post_body or not (post_body.last_name and post_body.last_name.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin last name is required.",
                    "data": {}
                }

            if not post_body or not (post_body.email and post_body.email.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin email is required.",
                    "data": {}
                }

            if not post_body or not (post_body.phone_code and post_body.phone_code.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin phone code is required.",
                    "data": {}
                }

            if not post_body or not (post_body.phone_num and post_body.phone_num.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin phone number is required.",
                    "data": {}
                }

            if not post_body or not (post_body.password and post_body.password.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin password is required.",
                    "data": {}
                }

            if not post_body or not (post_body.city and post_body.city.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin city is required.",
                    "data": {}
                }

            if not post_body or not (post_body.state and post_body.state.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin state is required.",
                    "data": {}
                }

            if not post_body or not (post_body.country and post_body.country.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin country is required.",
                    "data": {}
                }

            user_profile = self.auth_model.get_user_by_email(post_body.email)
            if user_profile:
                return {
                    "status_code": "400",
                    "message": "Email already exists.",
                    "data": {}
                }

            hashed_password = hash_password(post_body.password)
            admin_data = {
                "first_name": post_body.first_name,
                "last_name": post_body.last_name,
                "email": post_body.email,
                "phone_code": post_body.phone_code,
                "phone_num": post_body.phone_num,
                "password": hashed_password,
                "city": post_body.city,
                "state": post_body.state,
                "country": post_body.country,
                "role": 2,
                "status": 1
            }
            admin = self.auth_model.register(admin_data)

            if not admin:
                return {
                    "status_code": "400",
                    "message": "Failed to create admin.",
                    "data": {}
                }
            
            res_data = {
                "user_id": admin.get("user_id", ""),
                "first_name": post_body.first_name,
                "last_name": post_body.last_name,
                "email": post_body.email,
                "phone_code": post_body.phone_code,
                "phone_num": post_body.phone_num
            }
            return {
                "status_code": "200",
                "message": "Admin created successfully.",
                "data": res_data
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - register: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }
    
    def login(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_body or not (post_body.email and post_body.email.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin email is required.",
                    "data": {}
                }

            if not post_body or not (post_body.password and post_body.password.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin password is required.",
                    "data": {}
                }
            
            user_profile = self.auth_model.get_user_by_email(post_body.email)
            if not user_profile or not user_profile["email"]:
                return {
                    "status_code": 400,
                    "message": "Admin detail not found.",
                    "data": {}
                }

            if not verify_password(post_body.password, user_profile["password"]):
                return {
                    "status_code": 400,
                    "message": "Invalid password.",
                    "data": {}
                }

            encode_payload = {
                "user_id": user_profile.get("user_id", ""),
                "email": user_profile.get("email", ""),
                "expire_time": int(time.time()) + int(ADMIN_TOKEN_EXPIRE_TIME)
            }
            api_token = encode_md5_token(encode_payload, ADMIN_SECRET)

            token_data = {
                "user_id": user_profile.get("user_id", ""),
                "api_token": api_token,
                "status": 1
            }
            token_data = self.auth_model.add_token(token_data)

            if not token_data:
                return {
                    "status_code": "400",
                    "message": "Failed to login.",
                    "data": {}
                }
            
            res_data = {
                "first_name": user_profile.get("first_name", ""),
                "last_name": user_profile.get("last_name", ""),
                "email": user_profile.get("email", ""),
                "api_token": api_token
            }
            return {
                "status_code": "200",
                "message": "Admin logged in successfully.",
                "data": res_data
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - login: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }
        
    def logout(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_header or not (post_header.api_token and post_header.api_token.strip()):
                return {
                    "status_code": 400,
                    "message": "Api token is required.",
                    "data": {}
                }
            
            user_token = self.auth_model.delete_token_by_value(post_header.api_token.strip())
            if not user_token or not user_token["deleted"]:
                return {
                    "status_code": 400,
                    "message": "Api token not found.",
                    "data": {}
                }
            
            return {
                "status_code": "200",
                "message": "Admin logged out successfully.",
                "data": "logout"
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - logout: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }
        
    def send_otp(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_body or not (post_body.email and post_body.email.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin email is required.",
                    "data": {}
                }
            
            user_profile = self.auth_model.get_user_by_email(post_body.email)
            if not user_profile or not user_profile["email"]:
                return {
                    "status_code": 400,
                    "message": "Admin detail not found.",
                    "data": {}
                }
            otp = generate_num(length=ADMIN_OTP_LENGTH, as_str=True)
            encode_payload = {
                "user_id": user_profile.get("user_id", ""),
                "email": user_profile.get("email", ""),
                "otp": otp,
                "expire_time": int(time.time()) + int(ADMIN_OTP_EXPIRE_TIME)
            }
            otp_token = encode_md5_token(encode_payload, ADMIN_OTP_SECRET)

            otp_token_data = {
                "user_id": user_profile.get("user_id", ""),
                "otp_token": otp_token,
                "status": 1
            }
            
            token_data = self.auth_model.add_otp_token(otp_token_data)
            if not token_data:
                return {
                    "status_code": "400",
                    "message": "Failed to send OTP.",
                    "data": {}
                }
            
            res_data = {
                "email": user_profile.get("email", ""),
                "otp": otp,
                "otp_token": otp_token
            }
            return {
                "status_code": "200",
                "message": "OTP sent successfully.",
                "data": res_data
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - send_otp: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }

    def verify_otp(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_body or not (post_body.email and post_body.email.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin email is required.",
                    "data": {}
                }

            if not post_body or not (post_body.password and post_body.password.strip()):
                return {
                    "status_code": "400",
                    "message": "Admin password is required.",
                    "data": {}
                }

            if not post_body or not (post_body.otp and post_body.otp.strip()):
                return {
                    "status_code": "400",
                    "message": "SMS OTP is required.",
                    "data": {}
                }

            if not post_body or not (post_body.otp_token and post_body.otp_token.strip()):
                return {
                    "status_code": "400",
                    "message": "SMS otp_token is required.",
                    "data": {}
                }

            user_token = self.auth_model.get_otp_token(post_body.otp_token.strip())
            # return user_token
            if not user_token or not user_token["user_id"]:
                return {
                    "status_code": 400,
                    "message": "Token detail not found.",
                    "data": {}
                }
            token_detail = decode_md5_token(post_body.otp_token.strip(), ADMIN_OTP_SECRET)
            current_time = int(time.time())
            if current_time > token_detail["expire_time"]:
                return {
                    "status_code": 400,
                    "message": "Token is expired.",
                    "data": {}
                }

            user_profile = self.auth_model.get_user_by_id(token_detail["user_id"])
            if not user_profile or not user_profile["email"]:
                return {
                    "status_code": 400,
                    "message": "Admin detail not found.",
                    "data": {}
                }
            
            if post_body.otp.strip() != token_detail["otp"]:    
                return {
                    "status_code": 400,
                    "message": "Invalid OTP.",
                    "data": {}
                }
            
            if post_body.email.strip() != token_detail["email"]:    
                return {
                    "status_code": 400,
                    "message": "Invalid email.",
                    "data": {}
                }
            
            hashed_password = hash_password(post_body.password)
            user_update = self.auth_model.update_user_password_by_id(token_detail["user_id"], hashed_password)
            if not user_update or not user_update["updated"]:
                return {
                    "status_code": 400,
                    "message": "Failed to update admin password.",
                    "data": {}
                }


            user_otp_token = self.auth_model.delete_otp_token_by_value(post_body.otp_token.strip())
            if not user_otp_token or not user_otp_token["deleted"]:
                return {
                    "status_code": 400,
                    "message": "Otp token not found.",
                    "data": {}
                }
            
            return {
                "status_code": "200",
                "message": "OTP verified successfully.",
                "data": user_profile
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - verify_otp: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }

    def validate_token(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_header or not (post_header.api_token and post_header.api_token.strip()):
                return {
                    "status_code": 400,
                    "message": "Api token is required.",
                    "data": {}
                }

            user_token = self.auth_model.get_token(post_header.api_token.strip())
            if not user_token or not user_token["user_id"]:
                return {
                    "status_code": 400,
                    "message": "Token detail not found.",
                    "data": {}
                }

            token_detail = decode_md5_token(post_header.api_token.strip(), ADMIN_SECRET)
            current_time = int(time.time())
            if current_time > token_detail["expire_time"]:
                return {
                    "status_code": 400,
                    "message": "Token is expired.",
                    "data": {}
                }
            
            res_data = {
                "user_id": user_token.get("user_id", ""),
                "first_name": user_token.get("first_name", ""),
                "last_name": user_token.get("last_name", ""),
                "email": user_token.get("email", ""),
                "role": user_token.get("role", "")
            }
            return {
                "status_code": "200",
                "message": "Token validated successfully.",
                "data": res_data
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - validate_token: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }

    def validate_api_token(self, post_header: dict = {}, post_body: dict = {}):
        try:

            if not post_header or not (post_header.api_token and post_header.api_token.strip()):
                return {
                    "status_code": 400,
                    "message": "Api token is required.",
                    "data": {}
                }

            user_token = self.auth_model.get_token(post_header.api_token.strip())
            if not user_token or not user_token["user_id"]:
                return {
                    "status_code": 400,
                    "message": "Token detail not found.",
                    "data": {}
                }

            token_detail = decode_md5_token(post_header.api_token.strip(), ADMIN_SECRET)
            current_time = int(time.time())
            if current_time > token_detail["expire_time"]:
                return {
                    "status_code": 400,
                    "message": "Token is expired.",
                    "data": {}
                }
            
            res_data = {
                "user_id": user_token.get("user_id", ""),
                "first_name": user_token.get("first_name", ""),
                "last_name": user_token.get("last_name", ""),
                "email": user_token.get("email", ""),
                "role": user_token.get("role", "")
            }
            return res_data
        except Exception as e:
            self.logger.error(f"Error in AuthController - validate_api_token: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }
        
    def get_admin_profile(self, post_header: dict = {}, post_body: dict = {}, token_data: dict = {}):
        try:
            
            user_id = token_data.get("user_id", 0)
            admin_profile = self.auth_model.get_user_by_id(user_id)
            if not admin_profile:
                return {
                    "status_code": 400,
                    "message": "Admin detail not found.",
                    "data": {}
                }

            return {
                "status_code": "200",
                "message": "Admin detail retrieved successfully.",
                "data":  admin_profile
            }
        except Exception as e:
            self.logger.error(f"Error in AuthController - get_admin_profile: {e}")
            return {
                "status_code": "500",
                "message": "Internal server error.",
                "error": str(e),
                "data": {}
            }












