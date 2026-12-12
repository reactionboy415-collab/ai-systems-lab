import hmac, hashlib, time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_json(data: any, code: int = 200):
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def hmac_auth(req: Request, secret: str):
    sig = req.headers.get("X-Signature", "")
    body = await req.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected): raise HTTPException(401)

_hits = {}
def rate_limit(key: str, cap: int = 10):
    now = time.time()
    _hits[key] = [t for t in _hits.get(key, []) if now - t < 60]
    if len(_hits[key]) >= cap: raise HTTPException(429)
    _hits[key].append(now)
