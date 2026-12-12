import hmac, hashlib
from fastapi import Request
from typing import Any

def verify_signature(secret: str, signature: str, body: bytes) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)

def json_envelope(data: Any = None, error: str = None) -> dict:
    return {"status": "success" if not error else "error", "data": data, "error": error}

async def get_rate_limit_key(request: Request) -> str:
    return f"rate_limit:{request.client.host}:{request.scope['path']}"
