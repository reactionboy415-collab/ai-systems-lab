import hmac, hashlib
from fastapi import Request, HTTPException
from typing import Any

def wrap_response(data: Any, status: int = 200) -> dict:
    return {"status": "success", "code": status, "data": data}

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Gateway-Signature")
    if not signature:
        raise HTTPException(status_code=401, detail="Missing signature")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=403, detail="Invalid signature")
    return True
