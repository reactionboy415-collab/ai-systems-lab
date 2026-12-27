import hmac, hashlib, time
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def validate_hmac(secret: str, signature: str, body: bytes):
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

class APIResponse:
    @staticmethod
    def wrap(data: dict, limit: int = 60, remaining: int = 59):
        headers = {"X-RateLimit-Limit": str(limit), "X-RateLimit-Remaining": str(remaining)}
        return JSONResponse(content={"status": "ok", "result": data}, headers=headers)
