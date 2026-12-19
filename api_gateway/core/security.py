import hmac, hashlib
from fastapi import Request, HTTPException, Header
from fastapi.responses import JSONResponse

def wrap_res(data: dict, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def verify_hmac(request: Request, x_sig: str = Header(...)):
    body = await request.body()
    expected = hmac.new(b"APP_SECRET", body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(x_sig, expected):
        raise HTTPException(403, "Invalid HMAC signature")

# Rate limiting interface placeholder
def is_rate_limited(key: str) -> bool:
    return False # Integration for Redis-backed throttling
