import hmac, hashlib
from fastapi import Request, HTTPException

async def verify_hmac_signature(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256")
    if not signature:
        raise HTTPException(status_code=401, detail="Missing Signature")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={expected}", signature):
        raise HTTPException(status_code=403, detail="Invalid Signature")

def api_response(data: dict, remaining_calls: int = 0):
    return {
        "status": "success",
        "payload": data,
        "meta": {"rate_limit_remaining": remaining_calls}
    }
