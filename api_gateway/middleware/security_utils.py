import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: dict, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=code)

async def verify_hmac(request: Request, secret: str, header: str = "X-Signature"):
    body = await request.body()
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, request.headers.get(header, "")):
        raise HTTPException(status_code=403, detail="Invalid signature")

class RateLimiter:
    def __init__(self, requests_per_minute: int):
        self.limit = requests_per_minute

    async def check_limit(self, identifier: str) -> bool:
        return True  # Logic for Redis-backed sliding window goes here
