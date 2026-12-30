import hmac, hashlib
from fastapi import Request, HTTPException, status
from typing import Any, Dict, Optional

async def validate_hmac(request: Request, secret: str, signature: str):
    """Validate payload integrity using HMAC-SHA256 signature."""
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256)
    if not hmac.compare_digest(mac.hexdigest(), signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

def json_envelope(data: Any, meta: Optional[Dict] = None) -> Dict[str, Any]:
    """Standardize API response structure for downstream clients."""
    return {"status": "success", "data": data, "meta": meta or {}}

# Architectural Note: Used in tandem with RateLimitMiddleware
# to protect sensitive webhook ingestion points.
