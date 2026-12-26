import hmac, hashlib
from fastapi import HTTPException
from typing import Any

def verify_signature(body: bytes, secret: str, sig: str) -> bool:
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mac, sig)

def json_response(data: Any, code: int = 200) -> dict:
    return {"status": "success" if code < 400 else "error", "payload": data}

_rates = {}
async def check_rate(identity: str, limit: int = 100):
    _rates[identity] = _rates.get(identity, 0) + 1
    if _rates[identity] > limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return True
