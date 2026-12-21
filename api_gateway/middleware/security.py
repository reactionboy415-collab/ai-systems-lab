import hmac, hashlib, time
from fastapi import HTTPException

def validate_hmac(payload: bytes, secret: str, signature: str):
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def wrap_response(data: dict, meta: dict = None) -> dict:
    return {"status": "success", "timestamp": int(time.time()), "data": data, "meta": meta or {}}

class SimpleLimiter:
    def __init__(self, threshold: int = 100):
        self.counts = {}
        self.threshold = threshold

    def is_blocked(self, key: str) -> bool:
        self.counts[key] = self.counts.get(key, 0) + 1
        return self.counts[key] > self.threshold
