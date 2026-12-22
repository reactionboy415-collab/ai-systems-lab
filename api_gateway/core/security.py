import hmac, hashlib
from fastapi import Request, HTTPException

def api_response(data: any, message: str = "OK"):
    return {"success": True, "payload": data, "message": message}

async def verify_webhook(request: Request, secret: bytes):
    signature = request.headers.get("X-Signature")
    body = await request.body()
    mac = hmac.new(secret, body, hashlib.sha256).hexdigest()
    if not signature or not hmac.compare_digest(signature, mac):
        raise HTTPException(status_code=401, detail="Invalid signature")

def rate_limit_key(request: Request):
    return f"ratelimit:{request.client.host}:{request.url.path}"
