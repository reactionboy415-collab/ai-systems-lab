import hmac, hashlib
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200):
    return JSONResponse(content={"status": "success", "data": data}, status_code=code)

def verify_hmac(body: bytes, signature: str, secret: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

async def rate_limit(request: Request, limit: int = 100):
    request.state.remaining = limit - 1
    if request.state.remaining < 0:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
