# === admin/routes/AuthRoutes.py ===
from typing import Optional
from fastapi import APIRouter, Body, Depends
from admin.controllers.AuthController import AuthController
from admin.schemas.RequestHeader import ProfileHeader, read_profile_headers
from admin.schemas.RequestBody import ProfileBody

class AuthRoutes:
    def __init__(self):
        self.router = APIRouter()
        self.auth_controller = AuthController()
        self.register_routes()

    def register_routes(self):

        self.router.add_api_route(
            "/register",
            self.register_post,
            methods=["POST"],
        )

        self.router.add_api_route(
            "/login",
            self.login_post,
            methods=["POST"],
        )

        self.router.add_api_route(
            "/logout",
            self.logout_post,
            methods=["POST"],
        )

        self.router.add_api_route(
            "/send_otp",
            self.send_otp_post,
            methods=["POST"],
        )
        self.router.add_api_route(
            "/verify_otp",
            self.verify_otp_post,
            methods=["POST"],
        )
        self.router.add_api_route(
            "/validate_token",
            self.validate_token_post,
            methods=["POST"],
        )
        self.router.add_api_route(
            "/get_admin_profile",
            self.get_admin_profile_post,
            methods=["POST"],
        )

    def register_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.register(post_header, post_body)

    def login_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.login(post_header, post_body)

    def logout_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.logout(post_header, post_body)

    def send_otp_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.send_otp(post_header, post_body)

    def verify_otp_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.verify_otp(post_header, post_body)
    
    def validate_token_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        return self.auth_controller.validate_token(post_header, post_body)
    
    def get_admin_profile_post(self, post_header: ProfileHeader = Depends(read_profile_headers), post_body: Optional[ProfileBody] = Body(default=None)):
        token_data = self.auth_controller.validate_api_token(post_header, post_body)
        return self.auth_controller.get_admin_profile(post_header, post_body, token_data)