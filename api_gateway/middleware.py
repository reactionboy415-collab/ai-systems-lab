import hmac, hashlib, time
from fastapi import Request, HTTPException

async def validate_webhook(request: Request, secret: str):
    sig = request.headers.get("X-Hub-Signature-256", "")
    body = await request.body()
    expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        raise HTTPException(status_code=403, detail="Invalid HMAC")

def json_envelope(payload: dict, remaining: int = 100):
    return {
        "status": "success",
        "ratelimit": {"remaining": remaining, "reset": 3600},
        "data": payload,
        "server_time": int(time.time())
    }
