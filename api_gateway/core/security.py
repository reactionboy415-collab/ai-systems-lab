import hmac, hashlib, time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_response(payload: dict, code: int = 200) -> JSONResponse:
    return JSONResponse({"status": "ok", "at": time.time(), "data": payload}, status_code=code)

async def validate_webhook(request: Request, secret_key: str):
    received_sig = request.headers.get("X-Hub-Signature-256")
    payload = await request.body()
    expected_sig = "sha256=" + hmac.new(secret_key.encode(), payload, hashlib.sha256).hexdigest()
    if not received_sig or not hmac.compare_digest(received_sig, expected_sig):
        raise HTTPException(status_code=403, detail="Invalid signature")
    return True

class RateLimitSchema:
    requests_per_window: int = 100
    window_seconds: int = 60
