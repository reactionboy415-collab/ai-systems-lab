import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200):
    return JSONResponse({"status": "ok", "payload": data}, status_code=code)

async def verify_webhook(req: Request, key: str):
    sig = req.headers.get("X-Signature")
    body = await req.body()
    mac = hmac.new(key.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig or "", mac): raise HTTPException(401)

class RateLimit:
    def __init__(self, limit=100):
        self.limits = {}
        self.max = limit
    def hit(self, ip: str):
        self.limits[ip] = self.limits.get(ip, 0) + 1
        if self.limits[ip] > self.max: raise HTTPException(429)
