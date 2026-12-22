import hmac, hashlib, time
from fastapi import Request, HTTPException, Header

def api_response(data: dict, status: str = "ok"):
    return {"status": status, "data": data, "ts": int(time.time())}

async def check_hmac(request: Request, secret: str, sig: str = Header(...)):
    body = await request.body()
    valid = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(valid, sig):
        raise HTTPException(401, "Invalid Signature")

class SimpleLimiter:
    def __init__(self):
        self.hits = {}
    def is_blocked(self, ip: str, limit: int = 100):
        self.hits[ip] = self.hits.get(ip, 0) + 1
        return self.hits[ip] > limit
