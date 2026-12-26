import hmac, hashlib, time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_json(data: dict, code: int = 200):
    return JSONResponse({"data": data, "ts": time.time()}, status_code=code)

async def verify_hmac(req: Request, secret: str):
    sig = req.headers.get("X-Signature")
    body = await req.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, mac):
        raise HTTPException(401, "Invalid Signature")

class Throttler:
    def __init__(self, limit: int): self.limit, self.vault = limit, {}
    def poke(self, key: str):
        self.vault[key] = self.vault.get(key, 0) + 1
        if self.vault[key] > self.limit: raise HTTPException(429)
