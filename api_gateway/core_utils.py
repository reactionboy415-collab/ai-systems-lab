import hmac, hashlib, time
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

def api_response(data: any, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "ok" if code < 400 else "error", "payload": data}, code)

async def validate_hmac(req: Request, secret: str):
    sig = req.headers.get("X-Signature")
    body = await req.body()
    h = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, h):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid signature")

def rate_limit_check(client_id: str, limit: int = 100):
    # Placeholder for Redis-backed sliding window logic
    pass
