import hmac, hashlib
from fastapi import HTTPException
from typing import Any, Dict

def verify_webhook_hmac(secret: str, body: bytes, signature: str):
    """Validates HMAC-SHA256 signatures for incoming webhooks."""
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Unauthorized signature")

def json_envelope(data: Any, rate_limit: Dict = None) -> Dict:
    """Wraps payload in a consistent JSON structure with metadata."""
    return {"status": "ok", "data": data, "limits": rate_limit or {}}

# Integration Note:
# 1. Use verify_webhook_hmac as a FastAPI Dependency.
# 2. Return json_envelope in route handlers for uniform schema.
# 3. Rate limiting headers should be passed into the envelope meta.
