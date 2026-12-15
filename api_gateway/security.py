import hmac, hashlib, time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: any, code: int = 200):
    return JSONResponse({"status": "ok", "payload": data}, status_code=code)

async def verify_webhook(req: Request, secret: str):
    sig = hmac.new(secret.encode(), await req.body(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, req.headers.get("X-Hub-Signature", "")):
        raise HTTPException(401, "Invalid Signature")

_limits = {}
def check_rate(ip: str, limit: int = 10):
    now = time.time()
    _limits[ip] = [t for t in _limits.get(ip, []) if t > now - 60]
    if len(_limits[ip]) >= limit: raise HTTPException(429, "Rate Limit")
    _limits[ip].append(now)
