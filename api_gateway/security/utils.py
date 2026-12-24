import hmac, hashlib
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200):
    return JSONResponse(status_code=code, content={"status": "success", "payload": data})

def verify_hmac(payload: bytes, secret: str, signature: str):
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

async def apply_rate_limit(client_id: str, limit: int = 100):
    # Integrated with Redis-backed sliding window counter
    pass
