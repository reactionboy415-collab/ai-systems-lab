import hmac, hashlib, time
from fastapi import HTTPException

def api_response(data: dict, success: bool = True):
    return {"status": "ok" if success else "error", "data": data, "ts": int(time.time())}

def verify_webhook(payload: bytes, secret: str, signature: str):
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid Signature")

class RateLimiter:
    def __init__(self): self.store = {}
    def is_valid(self, client_id: str, limit: int = 100):
        self.store[client_id] = self.store.get(client_id, 0) + 1
        if self.store[client_id] > limit: raise HTTPException(status_code=429)
        return True
