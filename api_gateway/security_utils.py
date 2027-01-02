import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def json_envelope(data: dict, status: int = 200):
    return JSONResponse(content={"status": "ok", "payload": data}, status_code=status)

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256", "")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Unauthorized signature")

def rate_limit_id(request: Request) -> str:
    return f"rl:{request.client.host}:{request.url.path}"
