import hmac, hashlib, typing
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: typing.Any, code: int = 200):
    return JSONResponse({"status": "ok", "payload": data}, status_code=code)

async def validate_webhook(request: Request, secret: str):
    sig = request.headers.get("X-Signature-SHA256")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not sig or not hmac.compare_digest(sig, mac):
        raise HTTPException(status_code=403, detail="Invalid HMAC")

def get_rate_limit_key(request: Request) -> str:
    return f"rl:{request.client.host}:{request.url.path}"
