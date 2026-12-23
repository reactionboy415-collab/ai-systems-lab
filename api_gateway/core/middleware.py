import hmac, hashlib
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

def json_envelope(data: any, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Signature", "")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

async def check_rate_limit(client_id: str):
    # Placeholder for Redis-backed sliding window rate limiting logic
    return True
