import hmac, hashlib
from fastapi import Request
from fastapi.responses import JSONResponse

def verify_hmac(body: bytes, secret: str, signature: str) -> bool:
    mac = hmac.new(secret.encode(), body, hashlib.sha256)
    return hmac.compare_digest(mac.hexdigest(), signature)

def api_response(payload: dict, status: int = 200) -> JSONResponse:
    return JSONResponse(
        status_code=status,
        content={"success": status < 400, "data": payload}
    )

def get_rate_limit_key(request: Request) -> str:
    return f"limit:{request.client.host}:{request.url.path}"
