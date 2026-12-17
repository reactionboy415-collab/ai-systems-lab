import hmac, hashlib
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse

def verify_hmac(payload: bytes, signature: str, secret: str):
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

def wrap_response(data: dict, metadata: dict = None) -> JSONResponse:
    return JSONResponse(
        status_code=200,
        content={
            "status": "success",
            "data": data,
            "meta": metadata or {}
        }
    )
