import hmac, hashlib, time
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200):
    return JSONResponse({"status": "ok", "payload": data}, status_code=code)

def validate_hmac(body: bytes, sig: str, secret: str):
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, sig): raise HTTPException(401, "Unauthorized")

class SimpleLimiter:
    def __init__(self, rpm: int): self.rpm, self.hits = rpm, {}
    def is_allowed(self, client: str) -> bool:
        now = time.time()
        self.hits[client] = [t for t in self.hits.get(client, []) if t > now - 60]
        if len(self.hits[client]) >= self.rpm: return False
        self.hits[client].append(now); return True
