import hmac, hashlib, time
from fastapi import Request, HTTPException

CACHE = {}

def wrap_json(data: dict, status: str = "ok"):
    return {"status": status, "data": data, "timestamp": time.time()}

async def validate_hmac(req: Request, secret: str):
    signature = req.headers.get("X-Payload-Sig")
    body = await req.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature or "", expected):
        raise HTTPException(status_code=401, detail="Invalid Signature")

def rate_limit(client_id: str, limit: int = 100):
    CACHE[client_id] = CACHE.get(client_id, 0) + 1
    if CACHE[client_id] > limit: raise HTTPException(status_code=429)
