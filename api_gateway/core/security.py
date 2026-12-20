import hmac, hashlib
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(body: bytes, signature: str, secret: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")

def wrap_response(payload: dict, status_code: int = 200):
    return JSONResponse(content={"success": True, "data": payload}, status_code=status_code)

def rate_limit_key(request):
    # Strategy: generate unique key for Redis based on IP or API Key
    return f"rate_limit:{request.client.host}"
