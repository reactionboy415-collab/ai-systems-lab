import hmac, hashlib, time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(secret: str, signature: str, payload: bytes) -> bool:
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f"sha256={mac}", signature)

def api_json(data: any, code: int = 200) -> JSONResponse:
    return JSONResponse(status_code=code, content={"ok": code < 400, "result": data})

_limits = {}
def check_rate(key: str, limit: int = 5):
    now = time.time()
    _limits[key] = [t for t in _limits.get(key, []) if t > now - 60]
    if len(_limits[key]) >= limit: raise HTTPException(429, "Rate limit exceeded")
    _limits[key].append(now)

# Usage: verify_hmac(key, sig, body); check_rate(ip); return api_json(payload)
