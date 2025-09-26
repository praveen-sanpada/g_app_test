# === admin/schemas/RequestBody.py ===
from typing import Optional
from pydantic import BaseModel, Field

class ProfileBody(BaseModel):
    
    user_id: Optional[str] = Field(None, description="User ID (from JSON body)")
    first_name: Optional[str] = Field(None, description="First Name (from JSON body)")
    last_name: Optional[str] = Field(None, description="Last Name (from JSON body)")
    email: Optional[str] = Field(None, description="Email ID (from JSON body)")
    phone_code: Optional[str] = Field(None, description="Phone Code (from JSON body)")
    phone_num: Optional[str] = Field(None, description="Phone Number (from JSON body)")
    password: Optional[str] = Field(None, description="Password (from JSON body)")
    city: Optional[str] = Field(None, description="City (from JSON body)")
    state: Optional[str] = Field(None, description="State (from JSON body)")
    country: Optional[str] = Field(None, description="Country (from JSON body)")
    role: Optional[str] = Field(None, description="Role (from JSON body)")
    status: Optional[str] = Field(None, description="Status (from JSON body)")
    created_date: Optional[str] = Field(None, description="Created Date (from JSON body)")
    updated_date: Optional[str] = Field(None, description="Updated Date (from JSON body)")

    token_id: Optional[str] = Field(None, description="Token ID (from JSON body)")

    otp: Optional[str] = Field(None, description="OTP (from JSON body)")
    otp_token: Optional[str] = Field(None, description="OTP Token (from JSON body)")