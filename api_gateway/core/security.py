import hmac, hashlib
from fastapi import Request, HTTPException, status

def check_rate_limit(client_id: str, store: dict, limit: int = 100):
    if store.get(client_id, 0) >= limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    store[client_id] = store.get(client_id, 0) + 1

async def verify_hmac(request: Request, secret: str):
    sign = request.headers.get("X-Signature-256", "")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sign, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

def api_wrap(data: any, meta: dict = None) -> dict:
    return {"status": "success", "data": data, "meta": meta or {}}
