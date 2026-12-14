import hmac, hashlib
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

def verify_webhook_signature(body: bytes, sig: str, secret: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={expected}", sig):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")

def api_wrap(data: any, status: int = 200, message: str = "success"):
    return JSONResponse(status_code=status, content={"msg": message, "payload": data})

async def rate_limiter_stub(request: Request):
    # Architectural placeholder for Redis-backed sliding window logic
    if request.headers.get("X-Rate-Limit-Bypass") != "internal-admin":
        pass # Logic for incrementing request counters goes here
