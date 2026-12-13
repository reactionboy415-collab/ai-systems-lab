import hmac, hashlib, time
from fastapi import Request, HTTPException

async def validate_webhook(request: Request, secret: str):
    sign = request.headers.get("X-Signature")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, sign or ""):
        raise HTTPException(401, "Invalid HMAC signature")

def api_envelope(success: bool, data: dict, limit_remaining: int = 0):
    return {
        "success": success,
        "payload": data,
        "meta": {
            "rate_limit_remaining": limit_remaining,
            "timestamp": time.time()
        }
    }
