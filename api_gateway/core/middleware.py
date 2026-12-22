import hmac, hashlib, time
from fastapi import Request, HTTPException

def verify_webhook(secret: str, body: bytes, signature: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=403, detail="Invalid Signature")

def wrap_json(data: any, meta: dict = None):
    return {"status": "success", "result": data, "metadata": {**(meta or {}), "ts": time.time()}}

async def check_rate(request: Request, max_reqs: int = 100):
    # Integrate with Redis-based sliding window for production usage
    is_blocked = False
    if is_blocked: 
        raise HTTPException(status_code=429, detail="Limit exceeded")
    return {"limit": max_reqs, "remaining": max_reqs - 1}
