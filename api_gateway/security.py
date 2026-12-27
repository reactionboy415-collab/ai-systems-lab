import hmac, hashlib, time
from fastapi import Request, HTTPException

def verify_hmac_signature(body: bytes, signature: str, secret: str) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f'sha256={expected}', signature)

class RateLimiter:
    def __init__(self, limit: int, window: int):
        self.history = {}
        self.limit, self.window = limit, window

    def is_allowed(self, client_id: str) -> bool:
        now = time.time()
        self.history[client_id] = [t for t in self.history.get(client_id, []) if now - t < self.window]
        if len(self.history[client_id]) >= self.limit: return False
        self.history[client_id].append(now)
        return True

def wrap_res(data: any, code: int = 200):
    return {'ok': code < 400, 'data': data, 'timestamp': int(time.time())}
