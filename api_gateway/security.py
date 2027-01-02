import hmac, hashlib, time
from fastapi import Request, HTTPException

def envelope(data: any, ok: bool = True):
    return {"status": "ok" if ok else "error", "payload": data, "ts": int(time.time())}

async def verify_webhook(request: Request, secret: str):
    sig = request.headers.get("X-Signature", "")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, mac):
        raise HTTPException(401, "Invalid Signature")

_hits = {}
def rate_limit(uid: str, limit: int = 60):
    key = f"{uid}:{int(time.time() / 60)}"
    _hits[key] = _hits.get(key, 0) + 1
    if _hits[key] > limit: raise HTTPException(429)
