import hmac, hashlib, time
from fastapi import Request, HTTPException
from typing import Any, Dict
def wrap_res(data: Any) -> Dict: return {"status": "ok", "data": data}
async def verify_hmac(req: Request, secret: str, sig_header: str):
    body, sig = await req.body(), req.headers.get(sig_header, "")
    valid = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(valid, sig):
        raise HTTPException(status_code=401, detail="Unauthorized")
class Limiter:
    def __init__(self): self.hits = {}
    def check(self, key: str, cap: int) -> bool:
        now = time.time()
        self.hits[key] = [t for t in self.hits.get(key, []) if now - t < 60]
        if len(self.hits[key]) >= cap: return False
        self.hits.setdefault(key, []).append(now); return True
