import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_res(data: dict, code: int = 200):
    return JSONResponse({"ok": code < 400, "data": data}, status_code=code)

async def verify_hmac(request: Request, secret: str):
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, request.headers.get("X-Signature", "")):
        raise HTTPException(401, "Invalid Signature")

def get_limit_key(request: Request) -> str:
    return f"ratelimit:{request.client.host}:{request.url.path}"
