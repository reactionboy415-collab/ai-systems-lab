import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_payload(data: dict, status: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=status)

async def verify_hmac_signature(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256")
    payload = await request.body()
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not signature or not hmac.compare_digest(f"sha256={expected}", signature):
        raise HTTPException(status_code=401, detail="Unauthorized signature")

def resolve_rate_limit_key(request: Request) -> str:
    return f"rl:{request.client.host}:{request.scope['path']}"
