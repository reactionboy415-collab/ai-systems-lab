import hmac, hashlib, time
from fastapi import Header, HTTPException, Request
from pydantic import BaseModel

class APIResponse(BaseModel):
    status: str = "success"
    payload: dict | list

async def verify_webhook(req: Request, x_sig: str = Header(...), secret: str = "key"):
    body = await req.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_sig):
        raise HTTPException(401, "Invalid Signature")

def check_rate_limit(identity: str, bucket: dict = {}, limit: int = 10):
    now = time.time()
    bucket[identity] = [t for t in bucket.get(identity, []) if t > now - 60]
    if len(bucket[identity]) >= limit: raise HTTPException(429, "Rate Limit")
    bucket[identity].append(now)
