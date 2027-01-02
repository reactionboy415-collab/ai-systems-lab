import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def verify_hmac(body: bytes, signature: str, secret: str) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)

def api_response(data: dict, status: int = 200) -> JSONResponse:
    payload = {"status": "success" if status < 400 else "error", "data": data}
    return JSONResponse(status_code=status, content=payload)

async def hmac_validator(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256")
    if not signature or not verify_hmac(await request.body(), signature, secret):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")
