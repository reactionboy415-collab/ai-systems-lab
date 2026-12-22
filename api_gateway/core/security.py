import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

async def standard_response(data: any, status: int = 200) -> JSONResponse:
    return JSONResponse(status_code=status, content={"success": status < 400, "result": data})

def verify_hmac(body: bytes, signature: str, secret: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=403, detail="Invalid HMAC signature")

async def check_rate_limit(request: Request, limit: int = 60):
    # Architecture Note: Replace with Redis-based window check in production
    if getattr(request.app.state, "rate_count", 0) >= limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
