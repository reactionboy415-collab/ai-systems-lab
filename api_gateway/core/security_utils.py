import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_response(data: dict, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def verify_hmac_signature(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256")
    payload = await request.body()
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not signature or not hmac.compare_digest(signature, expected):
        raise HTTPException(status_code=401, detail="Invalid signature")

# Rate limiting is handled via Redis-backed FastAPI-Limiter dependencies
# to ensure distributed scaling across gateway instances.
