import hmac, hashlib
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(payload: bytes, secret: str, sig: str):
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, sig): raise HTTPException(401, "Invalid Signature")

def api_response(code: int, data: dict = None, error: str = None):
    return JSONResponse(status_code=code, content={"ok": code < 400, "data": data, "error": error})

class SimpleLimiter:
    def __init__(self):
        self.cache = {}
    def limit(self, key: str, max_reqs: int):
        self.cache[key] = self.cache.get(key, 0) + 1
        if self.cache[key] > max_reqs: raise HTTPException(429, "Rate limit exceeded")
