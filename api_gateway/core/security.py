import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: any, code: int = 200):
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def verify_webhook(request: Request, secret: str):
    sig = request.headers.get("X-Signature", "")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, sig):
        raise HTTPException(401, "Invalid integrity signature")

def check_rate_limit(key: str, registry: dict, limit: int = 100):
    registry[key] = registry.get(key, 0) + 1
    if registry[key] > limit:
        raise HTTPException(429, "Request quota exceeded")
