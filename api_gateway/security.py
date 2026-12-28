import hmac, hashlib
from fastapi import HTTPException, Request

def verify_hmac(body: bytes, signature: str, secret: str):
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={mac}", signature):
        raise HTTPException(status_code=403, detail="Invalid signature")

def json_response(data: dict, status: str = "success"):
    return {"status": status, "payload": data, "version": "1.0.0"}

async def rate_limiter(request: Request):
    # logic for sliding window counter via Redis
    client_ip = request.client.host
    if not client_ip:
        raise HTTPException(status_code=429, detail="Too many requests")
