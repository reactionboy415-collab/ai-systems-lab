import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: any, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "success", "data": data}, status_code=code)

def verify_hmac(body: bytes, secret: str, signature: str):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=403, detail="Invalid HMAC signature")

async def simple_rate_limiter(request: Request, store: dict):
    client_ip = request.client.host
    store[client_ip] = store.get(client_ip, 0) + 1
    if store[client_ip] > 60:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
