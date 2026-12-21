import hmac, hashlib
from fastapi import Request
from fastapi.responses import JSONResponse

class ApiResponse(JSONResponse):
    def __init__(self, data: any, status_code: int = 200):
        body = {"success": True, "data": data}
        super().__init__(content=body, status_code=status_code)

def verify_hmac(payload: bytes, signature: str, secret: str) -> bool:
    """Validate incoming webhook signatures using constant-time comparison."""
    if not signature: return False
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f"sha256={mac}", signature)

def get_limit_key(request: Request) -> str:
    """Generate a unique key for redis-based rate limiting."""
    return f"limit:{request.client.host}:{request.scope['path']}"
