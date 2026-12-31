import hmac, hashlib
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200):
    return JSONResponse({"ok": code < 400, "payload": data}, status_code=code)

async def verify_hmac(req: Request, secret: str):
    sig = req.headers.get("X-Signature")
    body = await req.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, mac):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Invalid HMAC")

class RateLimit:
    def __init__(self, limit: int):
        self.counts, self.limit = {}, limit
    def check(self, key: str):
        self.counts[key] = self.counts.get(key, 0) + 1
        if self.counts[key] > self.limit: raise HTTPException(429)
