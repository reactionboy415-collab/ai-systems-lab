import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def wrap_response(data: dict, code: int = 200):
    return JSONResponse(content={"status": "success", "data": data}, status_code=code)

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Payload-Signature")
    if not signature:
        raise HTTPException(status_code=401, detail="Missing signature")
    payload = await request.body()
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(str(signature), expected):
        raise HTTPException(status_code=403, detail="Signature mismatch")
    return True
