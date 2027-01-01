import hmac, hashlib
from fastapi import Request, HTTPException

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Signature")
    if not signature:
        raise HTTPException(status_code=401, detail="Missing signature")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def wrap_response(data: any, code: int = 200, meta: dict = None):
    status = "success" if code < 400 else "error"
    return {"status": status, "payload": data, "meta": meta or {}}
