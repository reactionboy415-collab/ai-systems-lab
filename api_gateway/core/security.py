import hmac, hashlib
from fastapi import Request, HTTPException, status

def wrap_response(data: dict, success: bool = True):
    return {"status": "ok" if success else "fail", "result": data}

async def verify_signature(request: Request, secret: str, header_name: str):
    body = await request.body()
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, request.headers.get(header_name, "")):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

def simple_limiter(key: str, cache: dict, threshold: int):
    cache[key] = cache.get(key, 0) + 1
    if cache[key] > threshold:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
