import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_json(data: dict, status_code: int = 200) -> JSONResponse:
    return JSONResponse(content={"status": "success", "data": data}, status_code=status_code)

async def verify_hmac(request: Request, secret: str):
    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256", "")
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={expected}", signature):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")

def get_rate_limit_key(request: Request) -> str:
    return f"{request.client.host}:{request.scope['path']}"
