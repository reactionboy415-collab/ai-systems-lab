import hmac, hashlib, time
from fastapi import Request, HTTPException, responses

def wrap(data: any, status: int = 200):
    return responses.JSONResponse({"data": data}, status_code=status)

async def verify_hmac(request: Request, secret: str):
    sig = request.headers.get("X-Signature", "")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, sig): raise HTTPException(403)

def limit_req(key: str, store: dict, limit: int = 5):
    now = time.time()
    store[key] = [t for t in store.get(key, []) if t > now - 60]
    if len(store[key]) >= limit: raise HTTPException(429)
    store.setdefault(key, []).append(now)
