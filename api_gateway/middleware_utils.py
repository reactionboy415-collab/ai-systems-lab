import hmac, hashlib
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_signature(body: bytes, secret: str, signature: str):
    """Validate incoming webhook HMAC signatures using constant-time comparison."""
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def api_response(data: dict, status_code: int = 200):
    """Standardized success response wrapper for all gateway endpoints."""
    return JSONResponse(
        status_code=status_code,
        content={"status": "success", "payload": data}
    )
