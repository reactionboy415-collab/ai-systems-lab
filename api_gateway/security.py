import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(body: bytes, signature: str, secret: str) -> bool:
    """Securely validates incoming webhook signatures using HMAC-SHA256."""
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)

def wrap_json(payload: dict, code: int = 200) -> JSONResponse:
    """Standardizes API response structure with success/fail envelopes."""
    envelope = {"status": "ok" if code < 400 else "fail", "payload": payload}
    return JSONResponse(status_code=code, content=envelope)

async def get_client_id(request: Request) -> str:
    """Extracts client host for distributed rate limiting keys."""
    return request.client.host if request.client else "127.0.0.1"
