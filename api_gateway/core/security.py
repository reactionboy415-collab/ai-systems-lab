import hmac, hashlib
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(secret: str, signature: str, body: bytes):
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

def api_response(data: dict = None, error: str = None, status: int = 200):
    payload = {"success": status < 400, "result": data, "error": error}
    return JSONResponse(status_code=status, content=payload)

# Rate limiting note: Integrate with Redis-backed Fixed Window or Token Bucket
# logic at the dependency level to guard these validated endpoints.
