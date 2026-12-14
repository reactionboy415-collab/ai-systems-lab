import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def json_envelope(data: dict, status: int = 200):
    return JSONResponse(content={"meta": {"status": status}, "data": data}, status_code=status)

async def hmac_validator(request: Request, secret: str):
    header_sig = request.headers.get("X-Hub-Signature", "")
    payload = await request.body()
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(header_sig, expected):
        raise HTTPException(status_code=403, detail="Signature invalid")

def rate_limit_key(request: Request):
    return f"limit:{request.client.host}:{request.url.path}"
