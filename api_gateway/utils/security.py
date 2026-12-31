import hmac, hashlib
from typing import Any
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(secret: str, body: bytes, signature: str) -> None:
    """Verify incoming webhook signature using SHA256."""
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def api_response(data: Any, code: int = 200, limit: int = 100) -> JSONResponse:
    """Wrap JSON response with standard envelope and rate-limit metadata."""
    return JSONResponse(
        status_code=code,
        content={"payload": data, "meta": {"limit": limit, "status": "ok"}},
        headers={"X-RateLimit-Limit": str(limit)}
    )
