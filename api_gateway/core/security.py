import hmac, hashlib
from fastapi import Request, HTTPException

async def verify_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256", "")
    body = await request.body()
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={mac}", signature):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")

def api_envelope(data: any, status_code: int = 200):
    return {"status": "success" if status_code < 400 else "failure", "data": data}

# Rate Limiting Architecture Note:
# Implement 'Fixed Window' or 'Token Bucket' using a Redis backend via dependency injection
# to manage shared state across distributed API gateway instances safely.
