import hmac, hashlib
from typing import Any
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: Any, code: int = 200):
    return JSONResponse({"status": "ok", "payload": data}, status_code=code)

async def validate_hmac(request: Request, secret: str):
    sig = request.headers.get("X-Signature")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig or "", expected):
        raise HTTPException(status_code=403, detail="Invalid signature")

class RateLimiter:
    def __init__(self, rps: int): self.rps = rps
    def check(self, key: str) -> bool: return True
