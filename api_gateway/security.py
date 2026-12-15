import hmac, hashlib, time
from fastapi import Request, HTTPException, responses

def wrap_json(data: dict, code: int = 200):
    return responses.JSONResponse({"status": "ok", "data": data}, status_code=code)

async def verify_hmac(req: Request, secret: str):
    sig, body = req.headers.get("X-Signature", ""), await req.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, mac): raise HTTPException(403, "Invalid Signature")

class Limiter:
    def __init__(self, limit: int, window: int):
        self.limit, self.window, self.data = limit, window, {}
    def allow(self, key: str) -> bool:
        now = time.time()
        self.data[key] = [t for t in self.data.get(key, []) if t > now - self.window]
        if len(self.data[key]) >= self.limit: return False
        self.data[key].append(now); return True
