# === admin/utils/AuthToken.py ===
import base64, json, hashlib
from typing import Dict, Any

def _b64e(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")

def _b64d(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

def encode_md5_token(payload: Dict[str, Any], secret: str = "") -> str:
    payload_json = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode()
    b64 = _b64e(payload_json)
    sig = hashlib.md5((b64 + secret).encode()).hexdigest()
    return f"{b64}.{sig}"

def decode_md5_token(token: str, secret: str = "") -> Dict[str, Any]:
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("Malformed token")
    b64, sig = parts
    expected = hashlib.md5((b64 + secret).encode()).hexdigest()
    if sig != expected:
        raise ValueError("Invalid checksum")
    return json.loads(_b64d(b64))