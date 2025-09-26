# === admin/schemas/RequestHeader.py ===
from typing import Optional
from fastapi import Header
from pydantic import BaseModel, Field

class ProfileHeader(BaseModel):
    api_token: Optional[str] = Field(None, description="API token (from header)")

def read_profile_headers(api_token: Optional[str] = Header(default=None, convert_underscores=False)) -> ProfileHeader:
    return ProfileHeader(
        api_token=api_token
    )