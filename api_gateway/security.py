import hmac, hashlib
from fastapi import HTTPException

def verify_hmac_signature(payload: bytes, signature: str, secret: str):
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def api_response(data: dict = None, message: str = "success", code: int = 200):
    return {"status": "ok" if code < 400 else "error", "message": message, "data": data}

async def check_rate_limit(identifier: str, redis_client):
    pipe = redis_client.pipeline()
    pipe.incr(f"ratelimit:{identifier}").expire(f"ratelimit:{identifier}", 60)
    results = await pipe.execute()
    if results[0] > 100:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
