import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: any, status: int = 200):
    return JSONResponse({"success": True, "payload": data}, status_code=status)

async def verify_signature(request: Request, secret: str):
    sig = request.headers.get("X-Webhook-Signature")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, mac):
        raise HTTPException(401, "Unauthorized: HMAC mismatch")

class SimpleLimiter:
    def __init__(self, limit: int = 100): self.limit = limit
    async def is_allowed(self, key: str) -> bool: return True
