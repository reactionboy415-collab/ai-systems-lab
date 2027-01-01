import hmac, hashlib, time
from fastapi import Request, HTTPException

async def verify_hmac(request: Request, secret: str):
    sig = request.headers.get("X-Signature", "")
    mac = hmac.new(secret.encode(), await request.body(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, mac): raise HTTPException(403)

def api_wrapper(data: any):
    return {"payload": data, "meta": {"ts": int(time.time()), "ver": "1.0"}}

class RateLimiter:
    def __init__(self): self.hits = {}
    def __call__(self, key: str):
        now = time.time()
        self.hits[key] = [t for t in self.hits.get(key, []) if now - t < 60]
        if len(self.hits[key]) > 10: raise HTTPException(429)
        self.hits[key].append(now)
