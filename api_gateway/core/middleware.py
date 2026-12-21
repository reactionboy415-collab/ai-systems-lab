import hmac, hashlib
from fastapi import Request, HTTPException

def wrap_res(data: dict) -> dict:
    return {"status": "success", "data": data}

async def verify_hmac(request: Request, key: str):
    body = await request.body()
    mac = hmac.new(key.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, request.headers.get("X-HMAC", "")):
        raise HTTPException(403, "Invalid Signature")

_buckets = {}
def rate_limit(identity: str, limit: int = 100):
    _buckets[identity] = _buckets.get(identity, 0) + 1
    if _buckets[identity] > limit: 
        raise HTTPException(429, "Too Many Requests")
