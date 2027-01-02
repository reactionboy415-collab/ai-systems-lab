import hmac, hashlib
from fastapi import Request, HTTPException

def verify_signature(body: bytes, sig: str, secret: str):
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, sig):
        raise HTTPException(status_code=401, detail="Signature mismatch")

def wrap_json(data: dict, msg: str = "ok"):
    return {"status": msg, "payload": data}

async def resolve_rate_key(request: Request):
    # Extract IP or Auth token to identify request source for limiting
    return request.headers.get("x-forwarded-for") or request.client.host
