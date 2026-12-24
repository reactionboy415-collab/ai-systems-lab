import hmac, hashlib, time
from fastapi import Request, HTTPException

def api_response(payload: dict, status: int = 200):
    return {"timestamp": int(time.time()), "data": payload, "code": status}

async def validate_hmac(request: Request, secret: str):
    received = request.headers.get("X-Signature-256")
    content = await request.body()
    expected = hmac.new(secret.encode(), content, hashlib.sha256).hexdigest()
    if not received or not hmac.compare_digest(received, expected):
        raise HTTPException(status_code=401, detail="Signature mismatch")

def get_limit_key(request: Request) -> str:
    return f"rl:{request.client.host}:{request.url.path}"
