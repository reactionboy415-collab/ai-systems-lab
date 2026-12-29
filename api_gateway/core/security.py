import hmac, hashlib, time
from fastapi import Request, HTTPException, responses
def wrap_res(data: any, status: int = 200):
    return responses.JSONResponse(status_code=status, content={"payload": data, "ts": time.time()})
async def verify_webhook(req: Request, secret: str):
    sig = req.headers.get("X-Signature")
    body = await req.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, mac):
        raise HTTPException(403, "Invalid Signature")
def check_limit(key: str, limit: int, store: dict = {}):
    now = time.time()
    store[key] = [t for t in store.get(key, []) if t > now - 60]
    if len(store[key]) >= limit: raise HTTPException(429, "Rate limit exceeded")
    store[key].append(now)
