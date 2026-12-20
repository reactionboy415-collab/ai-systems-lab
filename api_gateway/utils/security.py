import hmac, hashlib, time
from fastapi import Request, HTTPException

def wrap_res(data: any, code: int = 200):
    return {"status": "ok" if code < 400 else "err", "payload": data}

async def check_hmac(req: Request, secret: str, sig_header: str):
    body = await req.body()
    sig = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, req.headers.get(sig_header, "")):
        raise HTTPException(401, "Invalid HMAC")

class SimpleLimiter:
    def __init__(self, limit: int): self.limit, self.history = limit, []
    def __call__(self):
        now = time.time()
        self.history = [t for t in self.history if now - t < 60]
        if len(self.history) >= self.limit: raise HTTPException(429, "Rate limit hit")
        self.history.append(now)
